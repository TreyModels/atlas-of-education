'use strict';

const $ = (id) => document.getElementById(id);
const make = (tag, text, className) => {
  const el = document.createElement(tag);
  if (text !== undefined) el.textContent = text;
  if (className) el.className = className;
  return el;
};

const colors = ['#07665e', '#aa4c28', '#3f5d96'];
const fmt = (x) => Intl.NumberFormat('en', { maximumFractionDigits: 2 }).format(x);
const fmtSigned = (x) => (x > 0 ? '+' : '') + fmt(x);

const TOPIC_GROUP_DEFS = [
  { id: 'all', topics: null },
  { id: 'core', topics: ['access', 'extremes', 'fitted', 'fairness', 'fade', 'hukou'] },
  { id: 'mech', topics: ['inputs', 'restriction', 'ranks'] },
  { id: 'choice', topics: ['grade', 'calendar', 'wealth', 'fulltime'] },
  { id: 'sens', topics: ['boarding-home', 'schools', 'skills'] }
];

const topicsFor = {
  HOME_HS: 'boarding-home', BOARD_HOME: 'boarding-home', BOARD_SHARE: 'boarding-home',
  SCHOOLS: 'schools', N_WEIGHT: 'skills', NONHUKOU: 'hukou', QUOTA: 'hukou',
  DECAY: 'fade', HOME: 'inputs', TEACH_ZONE: 'inputs', PRE_EFF: 'restriction',
  POST_EFF: 'restriction', REBAND: 'inputs', BAN_GRAD: 'restriction', BAN_RED: 'grade',
  TERM_SHARE: 'calendar', HOL_SHARE: 'calendar', FT_SHARE: 'fulltime'
};

const exactCasesFor = {
  HOME: ['inputs', 1], TEACH_ZONE: ['inputs', 2], REBAND: ['inputs', 6],
  BAN_RED: ['grade', 'no_restriction'], TERM_SHARE: ['calendar', 'term_high'], HOL_SHARE: ['calendar', 'hol_high'],
  FT_SHARE: ['fulltime', 3], BOARD_SHARE: ['boarding-home', 3]
};

let topics = null;
let assumptions = [];
let provenance = null;
let storyPaths = null;

const params = new URLSearchParams(location.search);
let savedLanguage;
try { savedLanguage = localStorage.getItem('gz_lang'); } catch {}
let lang = (params.get('lang') || savedLanguage || 'en') === 'zh' ? 'zh' : 'en';
const dialsInHash = /^#dials=/.test(location.hash);
let mode = (!dialsInHash && (params.get('mode') === 'explorer' || params.get('tab') || params.get('topic') || params.get('assumption'))) ? 'explorer' : 'storyboard';
let storyStep = Math.max(0, Math.min(20, Math.trunc(Number(params.get('step')) || 0)));

let beat2Compare = 'rich10_p60';

let tab = 'findings';
let current = 'access';
let index = 0;
let activeCategory = 'all';
let focusedAssumption = '';
const tinkerSelections = new Map();

const T = () => (window.GZ_I18N && window.GZ_I18N[lang]) || window.GZ_I18N.en;

/* Plain wording: no code or variable names reach the screen. Anything that still looks like a code name
   (CAPITAL_WORDS joined by underscores) is turned into ordinary words; standard-deviation units are spelled out. */
const CODE_WORDS = {
  HS_TEACH_SD: 'senior teacher variation', DECAY_HOME: 'home-advantage fade rate', HOME_FADE_RATIO: 'home-advantage fade ratio',
  TAL_WEALTH: 'link between starting ability and family wealth', NH_WEALTH: 'wealth shift for non-local families',
  TUT_TAL_SLOPE: 'tutoring help for stronger pupils', BAN_RED: 'reduction in early tutoring', BAN_GRAD: 'wealth tilt of the restriction',
  PRE_SHARE: 'pre-entrance tutoring scale', PRE_EFF: 'pre-entrance tutoring gain', POST_EFF: 'senior tutoring gain', HOME_HS: 'family input in senior high',
  BOARD_HOME: 'boarders’ family contact', N_WEIGHT: 'weight on the extra skill', TEACH_ZONE: 'neighbourhood teacher gap'
};
function plain(value) {
  if (typeof value !== 'string') return value;
  if (lang === 'zh') return value.replace(/\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b/g, (m) => CODE_WORDS_ZH[m] || '');
  return value
    .replace(/(\d+(?:\.\d+)?) SD\b/g, (m, n) => `${n} standard deviation${Number(n) === 1 ? '' : 's'}`)
    .replace(/\bSD of /g, 'Spread (standard deviation) of ')
    .replace(/score-standardized rich-to-poor ratio/g, 'richer ÷ poorer ratio at the same entrance score')
    .replace(/\bbudget(\d+)\b/g, 'budget $1%')
    .replace(/\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b/g, (m) => CODE_WORDS[m] || m.toLowerCase().replace(/_/g, ' '));
}
const CODE_WORDS_ZH = {};
/* Field in an assumption record for the current language: name_zh, description_zh, ... fall back to English. */
const af = (r, key) => (lang === 'zh' && r[key + '_zh']) || r[key];
const locTopic = (id) => {
  const raw = topics[id];
  const ov = T().topics[id] || {};
  const pick = (a, b) => plain(a || b);
  return {
    ...raw,
    label: pick(ov.label, raw.label),
    description: pick(ov.description, raw.description),
    metric: pick(ov.metric, raw.metric),
    series: (ov.series || raw.series).map(plain),
    interval: pick(ov.interval, raw.interval),
    cases: raw.cases.map((c, i) => ({
      ...c,
      label: plain(ov.cases?.[i]?.label || (lang === 'zh' && T().caseLabels?.[c.label]) || c.label),
      caption: plain(ov.cases?.[i]?.caption || (lang === 'zh' && T().caption?.(c.caption)) || c.caption)
    }))
  };
};
const reducedMotion = () => (window.GZ_MOTION ? window.GZ_MOTION.reduced() : false);
const locGroup = (g) => T().groups[g] || g;
const locModel = (m) => T().models[m] || m;
const option = (value, label) => { const el = make('option', label); el.value = value; return el; };

function updateURL() {
  const q = new URLSearchParams();
  if (lang !== 'en') q.set('lang', lang);
  if (mode === 'explorer') {
    q.set('mode', 'explorer');
    if (tab !== 'findings') q.set('tab', tab);
    q.set('topic', current);
    q.set('case', String(index));
    if (tab === 'assumptions' && focusedAssumption) q.set('assumption', focusedAssumption);
  } else if (storyStep > 0) {
    q.set('step', String(storyStep));
  }
  const qs = q.toString();
  const dialsHash = window.GZ_DIALS?.hash?.() || '';
  history.replaceState(null, '', (qs ? '?' + qs : location.pathname) + dialsHash);
}

function applyStaticLocalization() {
  const dict = T();
  document.documentElement.lang = dict.htmlLang;
  $('methods-link').href = lang === 'zh' ? 'methods.html#zh' : 'methods.html';
  document.title = dict.pageTitle;
  document.querySelectorAll('[data-i18n]').forEach((el) => {
    const key = el.dataset.i18n;
    if (typeof dict[key] === 'string') el.textContent = dict[key];
  });
  document.querySelectorAll('[data-i18n-path]').forEach((el) => {
    const value = el.dataset.i18nPath.split('.').reduce((o, k) => (o ? o[k] : undefined), dict);
    if (typeof value === 'string') el.textContent = value;
  });
  document.querySelectorAll('[data-i18n-aria]').forEach((el) => {
    const value = dict[el.dataset.i18nAria];
    if (typeof value === 'string') el.setAttribute('aria-label', value);
  });
  applyFlowText();
  $('search').placeholder = dict.phSearch;
  document.querySelectorAll('[data-lang]').forEach((btn) => {
    btn.setAttribute('aria-pressed', String(btn.dataset.lang === lang));
  });
}

function setMode(nextMode, targetTab = null, setURL = true) {
  mode = nextMode === 'explorer' ? 'explorer' : 'storyboard';
  $('storyboard-shell').hidden = mode !== 'storyboard';
  $('explorer-shell').hidden = mode !== 'explorer';
  $('dials').hidden = mode !== 'storyboard';
  document.querySelectorAll('[data-mode]').forEach((b) => {
    if (b.tagName === 'A') {
      if (b.dataset.mode === mode) b.setAttribute('aria-current', 'location');
      else b.removeAttribute('aria-current');
    } else b.setAttribute('aria-pressed', String(b.dataset.mode === mode));
  });
  if (mode === 'explorer') {
    if (window.GZ_MC_CANVAS) window.GZ_MC_CANVAS.stop();
    if (targetTab) goTab(targetTab, false);
    if (topics && tab === 'findings') plotTopicToCanvas('chart', current, index);
  } else if (topics) {
    renderStoryStep();
  }
  if (setURL) updateURL();
}

function goDials() {
  if (mode !== 'storyboard') setMode('storyboard');
  window.GZ_DIALS?.ensureLoaded();
  const section = $('dials');
  section.scrollIntoView({ block: 'start', behavior: reducedMotion() ? 'auto' : 'smooth' });
  $('dials-title').focus({ preventScroll: true });
  if (!/^#dials(=|$)/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search + (window.GZ_DIALS?.hash?.() || '#dials'));
}

function navigateMode(nextMode, targetTab = null) {
  setMode(nextMode, targetTab);
  const panel = $(mode === 'storyboard' ? 'storyboard-shell' : 'explorer-shell');
  const target = panel.querySelector('h2[tabindex="-1"]');
  target?.focus({ preventScroll: true });
  panel.scrollIntoView({ block: 'start' });
}

function setLanguage(nextLang) {
  lang = nextLang === 'zh' ? 'zh' : 'en';
  try { localStorage.setItem('gz_lang', lang); } catch {}
  applyStaticLocalization();
  window.GZ_DIALS?.setLang(lang);
  if (topics) {
    renderStoryStep();
    renderCategoryBar();
    populateTopicSelect();
    populateAssumptionFilters();
    display(false);
    showAssumptions();
    renderProvenanceTable();
  }
  updateURL();
}

/* ==================== OPENING ANIMATION AND HEADLINE NUMBERS ==================== */
let flowData = null;
function updateFlowCaption() {
  const f = T().flow;
  if (!f || !flowData) return;
  $('flow-caption').textContent = f.caption(Math.round(flowData.poor), Math.round(flowData.rich), Math.round(flowData.academic));
}
function updateFlowToggle(state) {
  const f = T().flow;
  const btn = $('flow-toggle');
  if (!f || !btn) return;
  const st = state || window.GZ_FLOW?.state || 'playing';
  btn.textContent = st === 'done' ? f.replay : st === 'paused' ? f.play : f.pause;
  btn.hidden = reducedMotion();
}
function applyFlowText() {
  const f = T().flow;
  if (!f || !$('flow-tag')) return;
  $('flow-tag').textContent = f.illustration;
  $('flow-lg-poor').textContent = f.legendPoor;
  $('flow-lg-rich').textContent = f.legendRich;
  updateFlowCaption();
  updateFlowToggle();
  if (window.GZ_FLOW?.isMounted()) window.GZ_FLOW.setLabels(f);
}
function mountFlow() {
  const fitted = topics?.fitted?.cases?.[1]?.values;
  if (!fitted || !window.GZ_FLOW) { $('flow-hero').hidden = true; return; }
  flowData = {
    poor: fitted[0][0], rich: fitted[1][0],
    academic: storyPaths?.example_cohort_profiles?.poor10_top10?.academic_pct ?? 100
  };
  updateFlowCaption();
  window.GZ_FLOW.mount($('flow-canvas'), {
    poor: flowData.poor, rich: flowData.rich, labels: T().flow,
    onState: (st) => updateFlowToggle(st)
  });
  $('flow-toggle').addEventListener('click', () => { window.GZ_FLOW.togglePause(); updateFlowToggle(); });
}
function countUpStats() {
  if (reducedMotion() || !window.GZ_MOTION) return;
  document.querySelectorAll('.stat strong[data-count]').forEach((el) => {
    const end = Number(el.dataset.count);
    const node = el.firstChild;
    if (!node || node.nodeType !== 3) return;
    window.GZ_MOTION.tween(1100, (e) => { node.nodeValue = (end * e).toFixed(1); }, () => { node.nodeValue = end.toFixed(1); });
  });
}

/* ==================== SHARED CHART PLOTTER ==================== */
const plotState = {};   // what each chart canvas last drew, so the next draw can glide from it
const plotCancel = {};
function plotTopicToCanvas(canvasId, topicId, caseIdx, overrideValues) {
  const c = $(canvasId);
  if (!c || !topics || !topics[topicId]) return;
  const w = Math.round(c.getBoundingClientRect().width);
  if (!w) return;
  const t = locTopic(topicId);
  const s = { ...t.cases[caseIdx], values: overrideValues || t.cases[caseIdx].values };
  const ref = t.cases[t.default];
  if (!overrideValues) plotState[canvasId] = { topic: topicId, values: s.values.map((v) => v.slice()) };
  const dpr = Math.min(2, window.devicePixelRatio || 1);
  const h = 104 + 54 * s.values.length;
  c.style.height = h + 'px';
  c.width = w * dpr;
  c.height = h * dpr;
  const cx = c.getContext('2d');
  cx.scale(dpr, dpr);

  cx.fillStyle = '#ffffff';
  cx.fillRect(0, 0, w, h);

  const [min, max] = t.domain;
  const left = 26, right = w - 26, top = 18, bottom = h - 46;
  const x = (v) => left + ((v - min) / (max - min)) * (right - left);

  const ticks = topicId === 'restriction'
    ? [0, 0.5, 1, 1.5, 2]
    : Array.from({ length: 5 }, (_, i) => min + ((max - min) * i) / 4);

  cx.font = '12px Inter, system-ui, sans-serif';
  cx.textAlign = 'center';
  for (const value of ticks) {
    const px = x(value);
    cx.beginPath();
    cx.moveTo(px, top);
    cx.lineTo(px, bottom);
    cx.strokeStyle = '#dde8e7';
    cx.lineWidth = 1;
    cx.stroke();
    cx.fillStyle = '#4b6064';
    cx.fillText(fmt(value), px, bottom + 19);
  }

  if (t.line !== null) {
    const lx = x(t.line);
    cx.beginPath();
    cx.moveTo(lx, top);
    cx.lineTo(lx, bottom);
    cx.setLineDash([4, 4]);
    cx.strokeStyle = '#5a7275';
    cx.lineWidth = 1.5;
    cx.stroke();
    cx.setLineDash([]);
  }

  s.values.forEach(([v, lo, hi], i) => {
    const y = top + 34 + i * 54;
    const px = x(v);
    const col = colors[i % colors.length];

    if (caseIdx !== t.default && ref && ref.values[i]) {
      const rx = x(ref.values[i][0]);
      cx.beginPath();
      cx.arc(rx, y, 5, 0, Math.PI * 2);
      cx.strokeStyle = '#9bb2b0';
      cx.lineWidth = 1.8;
      cx.stroke();
    }

    cx.strokeStyle = cx.fillStyle = col;
    if (lo !== null) {
      cx.lineWidth = 3.5;
      cx.beginPath();
      cx.moveTo(x(lo), y);
      cx.lineTo(x(hi), y);
      cx.stroke();
      [lo, hi].forEach((end) => {
        cx.beginPath();
        cx.moveTo(x(end), y - 6);
        cx.lineTo(x(end), y + 6);
        cx.stroke();
      });
    } else {
      const base = x(t.line ?? min);
      cx.globalAlpha = 0.25;
      cx.fillRect(Math.min(base, px), y - 7, Math.max(2, Math.abs(px - base)), 14);
      cx.globalAlpha = 1;
    }

    cx.beginPath();
    cx.arc(px, y, 6.5, 0, Math.PI * 2);
    cx.fill();
    cx.strokeStyle = '#fff';
    cx.lineWidth = 1.5;
    cx.stroke();

    cx.fillStyle = col;
    cx.font = 'bold 12.5px Inter, system-ui, sans-serif';
    cx.fillText(fmt(v), Math.max(left + 14, Math.min(right - 14, px)), y - 12);
  });
}

/* Same chart, new case: the dots and ranges glide to their new places instead of jumping. */
function animatePlot(canvasId, topicId, caseIdx) {
  if (plotCancel[canvasId]) plotCancel[canvasId]();
  const prev = plotState[canvasId];
  const next = locTopic(topicId).cases[caseIdx].values;
  if (!prev || prev.topic !== topicId || prev.values.length !== next.length || reducedMotion() || !window.GZ_MOTION) {
    plotTopicToCanvas(canvasId, topicId, caseIdx);
    return;
  }
  const from = prev.values;
  plotCancel[canvasId] = window.GZ_MOTION.tween(420, (e) => {
    const cur = next.map((n, i) => n.map((x, j) => (x === null || from[i][j] === null ? x : from[i][j] + (x - from[i][j]) * e)));
    plotTopicToCanvas(canvasId, topicId, caseIdx, cur);
    plotState[canvasId] = { topic: topicId, values: cur };
  }, () => { plotState[canvasId] = { topic: topicId, values: next.map((v) => v.slice()) }; });
}

function renderValueRows(containerId, topicId, caseIdx) {
  const t = locTopic(topicId);
  const s = t.cases[caseIdx];
  const rows = s.values.map(([value, low, high], i) => {
    const row = make('div', undefined, 'value-row');
    const name = make('span');
    const dot = make('i', undefined, 'dot');
    dot.setAttribute('aria-hidden', 'true');
    dot.style.background = colors[i % colors.length];
    name.append(dot, t.series[i]);
    const valStr = low === null ? fmt(value) : `${fmt(value)}  [${fmt(low)}–${fmt(high)}]`;
    row.append(name, make('b', valStr));
    return row;
  });
  $(containerId).replaceChildren(...rows);
}

/* ==================== GUIDED STORYBOARD ==================== */
/* Each beat in i18n.js has a `kind`: mc (animated pupil), gates (sorting steps),
   choice (pill buttons that pick a saved chart case), slider (slide through the cases
   of one saved topic) or text. Text, items and bars are shared by all kinds. */
const storyBeats = () => T().storyBeats;
const storyLast = () => storyBeats().length - 1;
const storyState = {}; // per-step selection: pill index or slider index

function renderStoryDataChart(topicId, caseIdxOrId, over = {}) {
  if (window.GZ_MC_CANVAS) window.GZ_MC_CANVAS.stop();
  const t = locTopic(topicId);
  let idx = t.default;
  if (typeof caseIdxOrId === 'string') {
    const found = t.cases.findIndex((c) => c.id === caseIdxOrId);
    if (found >= 0) idx = found;
  } else if (Number.isInteger(caseIdxOrId)) {
    idx = Math.max(0, Math.min(caseIdxOrId, t.cases.length - 1));
  }
  const s = t.cases[idx];
  $('story-metric').textContent = over.metric || t.metric;
  $('story-interval').textContent = over.interval || t.interval;
  $('story-pill').textContent = over.pill || s.label;
  $('story-caption').textContent = over.caption || s.caption;
  renderValueRows('story-values', topicId, idx);
  requestAnimationFrame(() => animatePlot('story-chart', topicId, idx));
}

function renderStoryMonteCarlo() {
  if (!storyPaths || !window.GZ_MC_CANVAS) return;
  const copy = T().opening;
  $('story-metric').textContent = copy.chart;
  $('story-interval').textContent = copy.axis;
  $('story-pill').textContent = copy.cohort;
  $('story-values').replaceChildren();
  $('story-caption').textContent = copy.caption;
  const scrub = make('input');
  scrub.type = 'range';
  scrub.min = '0';
  scrub.max = '100';
  scrub.value = '0';
  scrub.setAttribute('aria-label', copy.scrub);
  const panel = $('story-chart-slider');
  panel.hidden = false;
  panel.append(make('div', copy.scrub, 'fine'), scrub);
  const canvas = $('story-chart');
  GZ_MC_CANVAS.mount(canvas, {
    storyPaths,
    lang,
    onProgress: value => { scrub.value = String(Math.round(value * 100)); }
  });
  scrub.addEventListener('input', () => {
    GZ_MC_CANVAS.seek(Number(scrub.value) / 100);
    $('story-pause').textContent = T().btnResume;
  });
}

/* Bars start empty and grow to their value (a CSS transition; instant under reduced motion). */
function growBar(fill, width) {
  if (reducedMotion()) { fill.style.width = width; return; }
  fill.style.width = '0%';
  requestAnimationFrame(() => requestAnimationFrame(() => { fill.style.width = width; }));
}

function addGateBar(target, label, value, accent = false) {
  const row = make('div', undefined, accent ? 'gate-bar accent' : 'gate-bar');
  const labelRow = make('div');
  labelRow.append(make('span', label), make('strong', value + '%'));
  const track = make('div', undefined, 'gate-track');
  track.setAttribute('aria-hidden', 'true');
  const fill = make('span');
  growBar(fill, value + '%');
  track.append(fill);
  row.append(labelRow, track);
  target.append(row);
}

function renderStoryGates(beat) {
  if (!storyPaths) return;
  const copy = T().gates;
  const panel = $('story-extra');
  panel.hidden = false;
  const steps = make('ol', undefined, 'gate-sequence');
  for (const [title, body] of copy.steps) {
    const step = make('li');
    step.append(make('strong', title), make('span', body));
    steps.append(step);
  }
  const source = make('a', copy.source, 'fine');
  source.href = 'https://jyj.gz.gov.cn/yw/jyyw/content/post_10271257.html';
  const comparison = make('section', undefined, 'gate-chart');
  const result = make('div', undefined, 'gate-bars');
  result.setAttribute('aria-live', 'polite');
  const choices = make('div', undefined, 'pill-group');
  const buttons = T().beat2CompareOptions.map(({id, label}) => {
    const button = make('button', label, 'choice-pill');
    button.type = 'button';
    button.addEventListener('click', () => { beat2Compare = id; updateComparison(); });
    choices.append(button);
    return [id, button];
  });
  function updateComparison() {
    for (const [id, button] of buttons) {
      button.setAttribute('aria-pressed', String(beat2Compare === id));
    }
    result.replaceChildren();
    const profiles = storyPaths.example_cohort_profiles;
    for (const [key, label] of [['academic_pct', copy.academic], ['selective_uni_pct', copy.university]]) {
      result.append(make('h4', label));
      addGateBar(result, copy.poor, profiles.poor10_top10[key]);
      addGateBar(result, beat2Compare === 'rich10_p60' ? copy.midRich : copy.highRich, profiles[beat2Compare][key], true);
    }
  }
  comparison.append(make('h3', copy.compare), choices, result, make('p', copy.cohortNote, 'fine'));
  updateComparison();
  panel.replaceChildren(steps, source, comparison);
}

function renderStoryBars(spec) {
  const box = make('section', undefined, 'gate-chart story-bars');
  box.append(make('h3', spec.title));
  const rows = make('div', undefined, 'gate-bars');
  for (const row of spec.rows) {
    const line = make('div', undefined, 'gate-bar');
    const labelRow = make('div');
    labelRow.append(make('span', row.label), make('strong', row.text));
    const track = make('div', undefined, 'gate-track');
    track.setAttribute('aria-hidden', 'true');
    const fill = make('span');
    growBar(fill, Math.min(100, (row.value / spec.max) * 100) + '%');
    track.append(fill);
    if (spec.mark) {
      const mark = make('i', undefined, 'bar-mark');
      mark.style.left = (spec.mark / spec.max) * 100 + '%';
      track.append(mark);
    }
    line.append(labelRow, track);
    rows.append(line);
  }
  box.append(rows);
  if (spec.markLabel) box.append(make('p', spec.markLabel, 'fine'));
  if (spec.note) box.append(make('p', spec.note, 'fine'));
  return box;
}

function renderStoryBody(beat) {
  const body = $('story-body');
  body.replaceChildren();
  for (const text of beat.paras || []) body.append(make('p', text));
  if (beat.items) {
    const list = make('ol', undefined, 'gate-sequence plain-items');
    for (const [title, text] of beat.items) {
      const li = make('li');
      li.append(make('strong', title), make('span', text));
      list.append(li);
    }
    body.append(list);
  }
  if (beat.bars) body.append(renderStoryBars(beat.bars));
  const linkList = (links) => {
    const ul = make('ul', undefined, 'story-links');
    for (const l of links) {
      const li = make('li');
      const a = make('a', l.label);
      a.href = l.href;
      a.target = '_blank';
      a.rel = 'noopener';
      li.append(a);
      if (l.note) li.append(make('span', ' – ' + l.note, 'fine'));
      ul.append(li);
    }
    return ul;
  };
  if (beat.links) body.append(linkList(beat.links));
  for (const g of beat.linkGroups || []) {
    body.append(make('h3', g.title, 'story-links-title'), linkList(g.links));
  }
}

function runStoryAction(action) {
  if (action === 'explorer') navigateMode('explorer', 'findings');
  else if (action === 'assumptions') navigateMode('explorer', 'assumptions');
  else if (action === 'sources') navigateMode('explorer', 'sources');
  else if (action === 'dials') goDials();
  else if (action === 'methods') location.href = lang === 'zh' ? 'methods.html#zh' : 'methods.html';
  else if (action === 'github') window.open('https://github.com/TreyModels/atlas-of-education', '_blank', 'noopener');
}

function renderStoryStep() {
  if (!topics) return;
  const dict = T();
  const beats = dict.storyBeats;
  storyStep = Math.max(0, Math.min(storyStep, beats.length - 1));
  const beat = beats[storyStep];
  const kind = beat.kind;

  const dots = beats.map((_, i) => {
    const b = make('button', `${i + 1}`, 'story-dot');
    b.type = 'button';
    b.setAttribute('role', 'tab');
    b.setAttribute('aria-selected', String(i === storyStep));
    b.addEventListener('click', () => { storyStep = i; renderStoryStep(); updateURL(); $('story-title').focus(); });
    return b;
  });
  $('story-dots').replaceChildren(...dots);
  const stepStr = dict.storyStepOf(storyStep + 1, beats.length);
  $('story-step-counter').textContent = stepStr;
  $('story-nav-counter').textContent = stepStr;

  const stage0 = document.querySelector('.story-stage');
  stage0.classList.remove('enter');
  requestAnimationFrame(() => requestAnimationFrame(() => stage0.classList.add('enter')));
  $('story-tag').textContent = beat.tag;
  $('story-title').textContent = beat.title;
  $('story-lead').textContent = beat.lead;
  $('story-sub').textContent = beat.subNote || '';
  renderStoryBody(beat);

  $('story-prev').disabled = storyStep === 0;
  $('story-next').hidden = storyStep === beats.length - 1;

  const controls = $('story-controls');
  const callout = $('story-callout');
  const bullets = $('story-bullets');
  const ctas = $('story-ctas');
  const stage = document.querySelector('.story-stage');
  controls.replaceChildren();
  const chartSlider = $('story-chart-slider');
  window.GZ_MC_CANVAS?.stop();
  $('story-extra').hidden = true;
  $('story-extra').replaceChildren();
  $('story-figure').hidden = kind === 'gates' || kind === 'text';
  $('story-visual-wrap').hidden = kind === 'text';
  stage.classList.toggle('single-col', kind === 'text');
  chartSlider.replaceChildren();
  chartSlider.hidden = true;
  callout.replaceChildren();
  callout.hidden = true;
  bullets.hidden = true;
  $('story-bullets-lead').hidden = true;
  ctas.hidden = true;

  if (kind === 'mc') {
    const pg = make('div', undefined, 'pill-group');
    const replay = make('button', dict.btnReplay, 'ghost');
    replay.type = 'button';
    replay.addEventListener('click', () => {
      window.GZ_MC_CANVAS?.replay();
      $('story-pause').textContent = dict.btnPause;
    });
    const pause = make('button', dict.btnPause, 'ghost');
    pause.type = 'button';
    pause.id = 'story-pause';
    pause.addEventListener('click', () => {
      const isPaused = window.GZ_MC_CANVAS?.togglePause();
      pause.textContent = isPaused ? dict.btnResume : dict.btnPause;
    });
    pg.append(replay, pause);
    renderStoryMonteCarlo();
    chartSlider.append(pg);
  } else if (kind === 'gates') {
    renderStoryGates(beat);
  } else if (kind === 'choice') {
    const chosenIdx = storyState[storyStep] ?? 0;
    controls.append(make('label', beat.controlLabel));
    const pg = make('div', undefined, 'pill-group');
    beat.options.forEach((opt, i) => {
      const b = make('button', opt.label, 'choice-pill');
      b.type = 'button';
      b.setAttribute('aria-pressed', String(i === chosenIdx));
      b.addEventListener('click', () => { storyState[storyStep] = i; renderStoryStep(); });
      pg.append(b);
    });
    controls.append(pg);
    const chosen = beat.options[chosenIdx];
    renderStoryDataChart(chosen.topic, chosen.caseId, { pill: chosen.pill, caption: chosen.caption, metric: chosen.metric, interval: chosen.interval });
  } else if (kind === 'slider') {
    const topic = topics[beat.topic];
    const curVal = storyState[storyStep] ?? beat.startIdx ?? topic.default;
    controls.append(make('label', beat.controlLabel));
    const sliderRow = make('div', undefined, 'slider-controls');
    const slider = document.createElement('input');
    slider.type = 'range';
    slider.min = '0';
    slider.max = String(topic.cases.length - 1);
    slider.step = '1';
    slider.value = String(curVal);
    slider.setAttribute('aria-label', beat.controlLabel);
    const lbl = make('span', beat.labels[curVal], 'fine');
    slider.addEventListener('input', () => {
      storyState[storyStep] = Number(slider.value);
      lbl.textContent = beat.labels[Number(slider.value)];
      renderStoryDataChart(beat.topic, Number(slider.value), { pill: beat.labels[Number(slider.value)], caption: beat.chartCaption, metric: beat.metric, interval: beat.interval });
    });
    sliderRow.append(slider);
    chartSlider.hidden = false;
    chartSlider.append(sliderRow, lbl);
    renderStoryDataChart(beat.topic, curVal, { pill: beat.labels[curVal], caption: beat.chartCaption, metric: beat.metric, interval: beat.interval });
  }

  if (beat.callout) {
    callout.hidden = false;
    callout.append(make('span', beat.callout));
  }
  if (beat.source) {
    callout.hidden = false;
    const link = make('a', beat.source.label);
    link.href = beat.source.href;
    link.target = '_blank';
    link.rel = 'noopener';
    callout.append(make('br'), link);
  }
  if (beat.bullets) {
    if (beat.bulletsLead) { $('story-bullets-lead').hidden = false; $('story-bullets-lead').textContent = beat.bulletsLead; }
    bullets.hidden = false;
    bullets.replaceChildren(...beat.bullets.map((b) => make('li', b)));
  }
  if (beat.ctas) {
    ctas.hidden = false;
    ctas.replaceChildren(...beat.ctas.map(({ label, action }, i) => {
      const b = make('button', label, i === 0 ? 'secondary' : 'ghost');
      b.type = 'button';
      b.addEventListener('click', () => runStoryAction(action));
      return b;
    }));
  }
}

/* ==================== FULL EXPLORER ==================== */
function goTab(name, setURL = true) {
  tab = ['findings', 'assumptions', 'sources'].includes(name) ? name : 'findings';
  document.querySelectorAll('[data-tab]').forEach((button) => {
    const panel = button.dataset.tab;
    $(panel).hidden = panel !== tab;
    button.setAttribute('aria-pressed', String(panel === tab));
  });
  if (tab === 'findings' && topics && mode === 'explorer') plotTopicToCanvas('chart', current, index);
  if (setURL) updateURL();
}

function renderCategoryBar() {
  const labels = T().topicGroups;
  const buttons = TOPIC_GROUP_DEFS.map((g) => {
    const b = make('button', labels[g.id] || g.id, 'cat-pill' + (g.id === activeCategory ? ' active' : ''));
    b.type = 'button';
    b.setAttribute('aria-pressed', String(g.id === activeCategory));
    b.addEventListener('click', () => {
      activeCategory = g.id;
      renderCategoryBar();
      populateTopicSelect();
      const allowed = g.topics || Object.keys(topics);
      if (!allowed.includes(current)) pick(allowed[0]);
    });
    return b;
  });
  $('category-bar').replaceChildren(...buttons);
}

function populateTopicSelect() {
  const grp = TOPIC_GROUP_DEFS.find((g) => g.id === activeCategory);
  const allowed = grp && grp.topics ? grp.topics : Object.keys(topics);
  $('topic').replaceChildren(
    ...allowed.filter((id) => Object.hasOwn(topics, id)).map((id) => option(id, locTopic(id).label))
  );
  if (allowed.includes(current)) $('topic').value = current;
}

function populateAssumptionFilters() {
  const prevGroup = $('group').value;
  const prevModel = $('version').value;
  const groups = Array.from(new Set(assumptions.map((r) => r.group))).sort();
  const models = Array.from(new Set(assumptions.map((r) => r.model))).sort();
  $('group').replaceChildren(option('', T().optAllGroups), ...groups.map((x) => option(x, locGroup(x))));
  $('version').replaceChildren(option('', T().optAllModels), ...models.map((x) => option(x, locModel(x))));
  $('group').value = prevGroup;
  $('version').value = prevModel;
}

function pick(topicID, chosen, setURL = true) {
  current = Object.hasOwn(topics, topicID) ? topicID : 'access';
  const t = topics[current];
  if (typeof chosen === 'string') {
    const found = t.cases.findIndex((r) => r.id === chosen);
    chosen = found >= 0 ? found : t.default;
  }
  index = Number.isInteger(chosen) && chosen >= 0 ? Math.min(chosen, t.cases.length - 1) : t.default;

  const grp = TOPIC_GROUP_DEFS.find((g) => g.id === activeCategory);
  if (grp && grp.topics && !grp.topics.includes(current)) {
    activeCategory = 'all';
    renderCategoryBar();
    populateTopicSelect();
  }
  $('topic').value = current;
  $('case-slider').max = String(t.cases.length - 1);
  display(setURL);
}

function display(setURL = true) {
  const dict = T();
  const t = locTopic(current);
  const s = t.cases[index];
  const ref = t.cases[t.default];

  const selectKey = current + '|' + lang;
  if ($('case-select').dataset.key !== selectKey) {
    $('case-select').replaceChildren(...t.cases.map((r, i) => option(String(i), r.label)));
    $('case-select').dataset.key = selectKey;
  }
  $('case-select').value = String(index);
  $('case-slider').value = String(index);
  $('case-slider').setAttribute('aria-valuetext', s.label);
  $('prev').disabled = index === 0;
  $('next').disabled = index === t.cases.length - 1;
  $('reset-case').disabled = index === t.default;
  $('case-position').textContent = dict.casePos(index + 1, t.cases.length);
  $('explorer-title').textContent = t.label;
  $('explanation').textContent = t.description;
  $('metric').textContent = t.metric;
  $('interval').textContent = t.interval;
  $('active-case-pill').textContent = s.label;
  $('case-caption').textContent = s.caption;
  $('chart').setAttribute('aria-label', `${s.label}. ${t.metric}`);

  renderValueRows('result-values', current, index);

  const note = $('topic-note');
  if (current === 'fairness') {
    note.hidden = false;
    const toFitted = make('button', dict.fairnessJumpFitted, 'ghost small-btn');
    toFitted.type = 'button';
    toFitted.addEventListener('click', () => pick('fitted', 1));
    const toDials = make('button', dict.fairnessJumpDials, 'ghost small-btn');
    toDials.type = 'button';
    toDials.addEventListener('click', goDials);
    const actions = make('div', undefined, 'control-actions');
    actions.append(toFitted, toDials);
    note.replaceChildren(make('strong', dict.fairnessNote), actions);
  } else {
    note.hidden = true;
  }

  const deltaBox = $('delta-box');
  if (index !== t.default && ref) {
    deltaBox.hidden = false;
    const frag = document.createDocumentFragment();
    frag.append(make('strong', dict.deltaTitle(ref.label)), document.createElement('br'));
    s.values.forEach(([v], i) => {
      if (i > 0) frag.append(' · ');
      const diff = v - ref.values[i][0];
      const cls = diff > 0.005 ? 'delta-pos' : diff < -0.005 ? 'delta-neg' : '';
      const outer = make('span');
      outer.append(`${t.series[i]}: `, make('span', fmtSigned(diff), cls || undefined));
      frag.append(outer);
    });
    deltaBox.replaceChildren(frag);
  } else {
    deltaBox.hidden = true;
  }

  if (mode === 'explorer' && tab === 'findings') animatePlot('chart', current, index);
  renderSweepOverview();
  if (setURL) updateURL();
}

function renderSweepOverview() {
  const t = locTopic(current);
  const [min, max] = t.domain;
  const span = max - min || 1;
  $('sweep-subtitle').textContent = T().sweepSub(t.cases.length);

  const rows = t.cases.map((c, i) => {
    const btn = make('button', undefined, 'sweep-row' + (i === index ? ' active' : ''));
    btn.type = 'button';
    const primary = c.values[0][0];
    const pct = Math.max(2, Math.min(100, ((primary - min) / span) * 100));
    const name = make('span', c.label, 'sweep-name');
    name.title = c.label;
    const track = make('span', undefined, 'sweep-track');
    track.setAttribute('aria-hidden', 'true');
    const bar = make('span', undefined, 'sweep-bar');
    bar.style.left = '0%';
    bar.style.width = `${pct}%`;
    bar.style.background = i === index ? '#07665e' : '#7ba6a2';
    track.append(bar);
    const valText = c.values.length > 1 ? `${fmt(c.values[0][0])} / ${fmt(c.values[1][0])}` : fmt(c.values[0][0]);
    btn.append(name, track, make('span', valText, 'sweep-val'));
    btn.addEventListener('click', () => { index = i; display(); });
    return btn;
  });

  $('sweep-list').replaceChildren(...rows);
}

function buildInlineTinker(r) {
  const topicId = topicsFor[r.id];
  if (!topicId || !topics[topicId]) return null;
  const dict = T();
  const t = locTopic(topicId);
  let localIdx = t.default;
  if (exactCasesFor[r.id]) {
    const [, step] = exactCasesFor[r.id];
    if (typeof step === 'string') {
      const found = t.cases.findIndex((c) => c.id === step);
      if (found >= 0) localIdx = found;
    } else if (Number.isInteger(step)) {
      localIdx = Math.min(step, t.cases.length - 1);
    }
  }

  localIdx = tinkerSelections.get(r.id) ?? localIdx;
  const wrap = make('div', undefined, 'inline-tinker');
  const head = make('div', undefined, 'inline-tinker-head');
  const title = make('strong', dict.inlineTinkerTitle(t.label));
  const caseLbl = make('span', t.cases[localIdx].label, 'fine');
  head.append(title, caseLbl);

  const sliderRow = make('div', undefined, 'inline-tinker-slider');
  const slider = document.createElement('input');
  slider.type = 'range';
  slider.min = '0';
  slider.max = String(t.cases.length - 1);
  slider.step = '1';
  slider.value = String(localIdx);
  slider.setAttribute('aria-label', plain(af(r, 'name')));

  const readout = make('div', undefined, 'inline-tinker-readout');
  function updateReadout(idx) {
    const c = t.cases[idx];
    const ref = t.cases[t.default];
    caseLbl.textContent = `${c.label} (${idx + 1}/${t.cases.length})`;
    slider.setAttribute('aria-valuetext', c.label);
    const items = c.values.map(([v, lo, hi], i) => {
      const diff = v - ref.values[i][0];
      const diffTag = idx !== t.default ? ` (${fmtSigned(diff)} ${dict.vsBaseline})` : ` (${dict.baselineTag})`;
      const rangeTag = lo !== null ? ` [${fmt(lo)}–${fmt(hi)}]` : '';
      const span = make('span');
      span.append(make('strong', `${t.series[i]}:`), ` ${fmt(v)}${rangeTag}`, make('span', diffTag, 'fine'));
      return span;
    });
    readout.replaceChildren(...items);
  }
  slider.addEventListener('input', () => {
    const selected = Number(slider.value);
    tinkerSelections.set(r.id, selected);
    updateReadout(selected);
  });
  updateReadout(localIdx);

  sliderRow.append(make('span', dict.inlineSavedSetting, 'fine'), slider);
  wrap.append(head, sliderRow, readout);
  return wrap;
}

function showAssumptions() {
  const dict = T();
  const aliases = { '寄宿': 'boarding', '住宿': 'boarding', '住校': 'boarding' };
  const words = $('search').value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  const wantedGroup = $('group').value;
  const wantedModel = $('version').value;
  const onlyTinkerable = $('tinkerable-only').checked;

  const rows = assumptions.filter((r) => {
    if (onlyTinkerable && !topicsFor[r.id]) return false;
    return (!wantedGroup || r.group === wantedGroup) &&
      (!wantedModel || r.model === wantedModel) &&
      words.every((word) => [word, aliases[word]].filter(Boolean).some((w) =>
        Object.values(r).some((val) => String(val).toLowerCase().includes(w)) ||
        locGroup(r.group).toLowerCase().includes(w) ||
        locModel(r.model).toLowerCase().includes(w)
      ));
  });

  $('assumption-count').textContent = dict.assumpCount(rows.length, assumptions.length);
  $('register').replaceChildren(...rows.map((r) => {
    const box = make('details', undefined, 'entry');
    box.id = 'assumption-' + r.id;
    const title = make('summary');
    title.append(make('span', plain(af(r, 'name'))));
    if (topicsFor[r.id]) title.append(make('span', dict.pillTinker, 'pill-tinker'));

    const body = make('div', undefined, 'entry-body');
    const meta = make('dl', undefined, 'register-meta');
    [
      [dict.metaModelCat, `${locModel(r.model)} · ${locGroup(r.group)}`],
      [dict.metaDefault, plain(af(r, 'value'))],
      [dict.metaRange, plain(af(r, 'range'))]
    ].forEach(([label, value]) => {
      const item = make('div');
      item.append(make('dt', label), make('dd', value));
      meta.append(item);
    });
    body.append(meta, make('p', plain(af(r, 'description'))), make('p', dict.basisPrefix + plain(af(r, 'basis')), 'fine'));

    const tinkerEl = buildInlineTinker(r);
    if (tinkerEl) body.append(tinkerEl);

    const researcher = make('details', undefined, 'for-researchers');
    researcher.append(make('summary', dict.forResearchers), make('p', dict.forResearchersNote, 'fine'), make('code', r.id));
    body.append(researcher);

    const actions = make('div', undefined, 'entry-actions');
    if (topicsFor[r.id]) {
      const jumpBtn = make('button', dict.btnOpenChart, 'jump');
      jumpBtn.type = 'button';
      jumpBtn.addEventListener('click', () => {
        const [target, step] = exactCasesFor[r.id] ?? [topicsFor[r.id], undefined];
        setMode('explorer', 'findings', false);
        pick(target, tinkerSelections.get(r.id) ?? step);
        $('metric').focus({ preventScroll: true });
        $('metric').closest('figure').scrollIntoView({ block: 'start' });
      });
      actions.append(jumpBtn);
    }

    const challengeBtn = make('button', dict.btnChallenge, 'ghost');
    challengeBtn.type = 'button';
    const challengeBox = make('div', undefined, 'challenge-form');
    challengeBox.hidden = true;
    const propInput = document.createElement('input');
    propInput.type = 'text';
    propInput.placeholder = dict.phSuggested(af(r, 'value'));
    const noteArea = document.createElement('textarea');
    noteArea.placeholder = dict.phNote;
    const copyNoteBtn = make('button', dict.btnCopyNote, 'secondary');
    copyNoteBtn.type = 'button';
    const statusSpan = make('span', '', 'fine');

    copyNoteBtn.addEventListener('click', async () => {
      const text = [
        dict.noteTitle,
        `${plain(af(r, 'name'))} [${r.id}]`,
        `${locModel(r.model)} · ${locGroup(r.group)}`,
        `${dict.noteDefault}: ${af(r, 'value')} | ${dict.noteRange}: ${af(r, 'range')}`,
        `${dict.noteSuggested}: ${propInput.value.trim() || dict.noteUnspecified}`,
        `${dict.noteRationale}: ${noteArea.value.trim() || dict.noteUnspecified}`,
        `${dict.noteLink}: ${location.origin}${location.pathname}?lang=${lang}&mode=explorer&tab=assumptions&assumption=${encodeURIComponent(r.id)}`
      ].join('\n');
      try {
        await navigator.clipboard.writeText(text);
        statusSpan.textContent = dict.noteCopied;
      } catch { window.prompt(dict.promptCopy, text); }
    });

    challengeBox.append(
      make('strong', dict.challengeTitle(plain(af(r, 'name')))),
      propInput,
      noteArea,
      (() => { const row = make('div', undefined, 'cite-actions'); row.append(copyNoteBtn, statusSpan); return row; })()
    );
    challengeBtn.addEventListener('click', () => { challengeBox.hidden = !challengeBox.hidden; });

    const linkEl = make('a', dict.permalink);
    const q = new URLSearchParams();
    if (lang !== 'en') q.set('lang', lang);
    q.set('mode', 'explorer');
    q.set('tab', 'assumptions');
    q.set('assumption', r.id);
    linkEl.href = '?' + q.toString();

    actions.append(challengeBtn, linkEl);
    body.append(actions, challengeBox);
    box.append(title, body);
    if (r.id === focusedAssumption) box.open = true;
    return box;
  }));
}

function renderProvenanceTable() {
  if (!provenance) return;
  const dict = T();
  const rows = [
    ...Object.entries(provenance.served_hashes || {}).map(([k, v]) => [dict.layerServed, k, v]),
    ...Object.entries(provenance.source_hashes || {}).map(([k, v]) => [dict.layerSource, k, v])
  ];
  const table = make('table', undefined, 'prov-table');
  const thead = make('thead');
  const headTr = make('tr');
  headTr.append(make('th', dict.provColLayer), make('th', dict.provColFile), make('th', dict.provColHash));
  thead.append(headTr);
  table.append(thead);
  const tbody = make('tbody');
  rows.forEach(([layer, file, hash]) => {
    const tr = make('tr');
    tr.append(make('td', layer), make('td', file), (() => { const td = make('td'); td.append(make('code', hash)); return td; })());
    tbody.append(tr);
  });
  table.append(tbody);
  $('provenance-table-wrap').replaceChildren(table);
}

async function start() {
  applyStaticLocalization();
  document.querySelectorAll('[data-lang]').forEach((btn) => {
    btn.addEventListener('click', () => setLanguage(btn.dataset.lang));
  });
  document.querySelectorAll('[data-mode]').forEach((btn) => {
    btn.addEventListener('click', (event) => {
      if (btn.tagName === 'A' && (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)) return;
      event.preventDefault();
      if (btn.dataset.mode === 'storyboard') storyStep = 0;
      navigateMode(btn.dataset.mode);
    });
  });
  $('btn-skip-explorer').addEventListener('click', () => navigateMode('explorer', 'findings'));
  $('btn-back-story').addEventListener('click', () => navigateMode('storyboard'));
  $('btn-to-dials').addEventListener('click', goDials);
  $('dials-link').addEventListener('click', (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    goDials();
  });
  window.GZ_DIALS?.init({ lang, onChange: updateURL });
  $('story-prev').addEventListener('click', () => { if (storyStep > 0) { storyStep -= 1; renderStoryStep(); updateURL(); $('story-title').focus(); } });
  $('story-next').addEventListener('click', () => { if (storyStep < storyLast()) { storyStep += 1; renderStoryStep(); updateURL(); $('story-title').focus(); } });

  window.addEventListener('keydown', (e) => {
    if (mode !== 'storyboard' || ['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement?.tagName)) return;
    if (e.key === 'ArrowRight' && storyStep < storyLast()) { storyStep += 1; renderStoryStep(); updateURL(); $('story-title').focus(); }
    if (e.key === 'ArrowLeft' && storyStep > 0) { storyStep -= 1; renderStoryStep(); updateURL(); $('story-title').focus(); }
  });

  try {
    const [topicRes, assumpRes, provRes, storyRes] = await Promise.all([
      fetch('data.json'),
      fetch('assumptions.json'),
      fetch('provenance.json'),
      fetch('story_paths.json')
    ]);
    if (!topicRes.ok || !assumpRes.ok) throw new Error('Saved data request failed');
    topics = await topicRes.json();
    assumptions = await assumpRes.json();
    provenance = provRes.ok ? await provRes.json() : null;
    storyPaths = storyRes.ok ? await storyRes.json() : null;

    $('topic-count-badge').textContent = String(Object.keys(topics).length);
    $('assumption-count-badge').textContent = String(assumptions.length);

    renderCategoryBar();
    populateTopicSelect();
    populateAssumptionFilters();

    focusedAssumption = params.get('assumption') || '';
    showAssumptions();
    renderProvenanceTable();

    mountFlow();
    countUpStats();
    const rawCase = params.get('case');
    goTab(params.get('tab') || 'findings', false);
    pick(params.get('topic') || 'access', rawCase === null ? undefined : Number(rawCase), false);
    setMode(mode, null, false);

    if (/^#dials(=|$)/.test(location.hash) && mode === 'storyboard') setTimeout(goDials, 250);
    if (focusedAssumption && mode === 'explorer') {
      document.getElementById('assumption-' + focusedAssumption)?.scrollIntoView({ behavior: 'smooth' });
    }

    document.querySelectorAll('[data-tab]').forEach((button) => {
      button.addEventListener('click', () => goTab(button.dataset.tab));
    });
    $('topic').addEventListener('change', (e) => pick(e.target.value));
    for (const id of ['case-select', 'case-slider']) {
      $(id).addEventListener('input', (e) => { index = Number(e.target.value); display(); });
    }
    $('prev').addEventListener('click', () => { if (index > 0) { index -= 1; display(); } });
    $('next').addEventListener('click', () => { if (index < topics[current].cases.length - 1) { index += 1; display(); } });
    $('reset-case').addEventListener('click', () => { index = topics[current].default; display(); });
    for (const id of ['search', 'group', 'version', 'tinkerable-only']) {
      $(id).addEventListener('input', showAssumptions);
      $(id).addEventListener('change', showAssumptions);
    }

    $('copy').addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(location.href);
        $('copy').textContent = T().btnCopied;
        $('copy-status').textContent = T().btnCopied;
        setTimeout(() => { $('copy').textContent = T().btnCopyLink; }, 1600);
      } catch { window.prompt(T().promptCopy, location.href); }
    });

    $('copy-apa').addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText($('apa-cite').textContent.trim());
        $('cite-status').textContent = T().apaCopied;
      } catch { window.prompt(T().promptCopy, $('apa-cite').textContent.trim()); }
    });

    $('copy-bib').addEventListener('click', async () => {
      const bib = `@misc{menefee2026guangzhou,\n  author = {Menefee, James W., III},\n  title = {Does the Sorting Machine Find Talent? Shadow Education, Boarding and Family Background in Guangzhou},\n  year = {2026},\n  note = {Working paper, revised draft, 8 December 2026, Atlas of Education},\n  doi = {10.5281/zenodo.24369167},\n  comment = {DOI refers to the Atlas of Education collection}\n}`;
      try {
        await navigator.clipboard.writeText(bib);
        $('cite-status').textContent = T().bibCopied;
      } catch { window.prompt(T().promptCopy, bib); }
    });

    new ResizeObserver(() => {
      if (mode === 'explorer' && tab === 'findings') plotTopicToCanvas('chart', current, index);
    }).observe($('chart').parentElement);
    const frame = $('story-chart').parentElement;
    let frameWidth = frame.clientWidth;
    new ResizeObserver(() => {
      const width = frame.clientWidth;
      if (!width || width === frameWidth) return;
      frameWidth = width;
      if (mode !== 'storyboard') return;
      const kind = storyBeats()[storyStep]?.kind;
      if (kind === 'mc') window.GZ_MC_CANVAS?.redraw();
      else if (kind === 'choice' || kind === 'slider') renderStoryStep();
    }).observe(frame);
  } catch (error) {
    $('load-error').hidden = false;
    $('load-error').textContent = T().loadError;
    console.error(error);
  }
}

start();
