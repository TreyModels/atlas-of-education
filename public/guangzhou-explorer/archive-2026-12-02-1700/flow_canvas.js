'use strict';

/* Opening animation: imaginary talented pupils flow through the two gates
   (zhongkao -> banded high school -> gaokao -> selective university place).
   Dot colour is family background. The paths and timing are an illustration; only the end
   counts come from saved results (62 and 83 in 100 talented pupils reach a selective place).
   Plain canvas, no dependencies. Pauses off-screen, caps dot count on small screens,
   and draws the finished picture straight away under prefers-reduced-motion. */
(function () {
  const M = window.GZ_MOTION;
  const COLORS = { poor: '#4fd6c2', rich: '#ffab66' };
  const HOLD = 0.2; // spare time at the end, seconds

  let canvas, ctx, cfg, labels;
  let W = 0, H = 0, dpr = 1;
  let dots = [], layout = null, sprites = null, bg = null;
  let t = 0, total = 10, rafId = 0, last = 0, paused = false, visible = true, finished = false;
  let gateGlow = [0, 0];
  let n = 100;
  let stop = () => {};

  function rng(seed) {
    let a = seed >>> 0;
    return () => {
      a = (a + 0x6d2b79f5) >>> 0;
      let x = a;
      x = Math.imul(x ^ (x >>> 15), x | 1);
      x ^= x + Math.imul(x ^ (x >>> 7), x | 61);
      return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
    };
  }
  const lerp = (a, b, u) => a + (b - a) * u;
  const smooth = (u) => u * u * (3 - 2 * u);

  function buildDots() {
    const rand = rng(20261201);
    const kPoor = Math.round((cfg.poor / 100) * n);
    const kRich = Math.round((cfg.rich / 100) * n);
    dots = [];
    ['poor', 'rich'].forEach((g, gi) => {
      const k = gi === 0 ? kPoor : kRich;
      // which dots clear the second gate: a fixed shuffle, so exactly k of n do
      const order = Array.from({ length: n }, (_, i) => i);
      for (let i = n - 1; i > 0; i--) { const j = Math.floor(rand() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
      const passSet = new Set(order.slice(0, k));
      for (let i = 0; i < n; i++) {
        dots.push({
          g: gi, key: g, pass: passSet.has(i),
          start: rand() * 5.2,
          dur: 5.2 + rand() * 0.8,
          jy: rand() - 0.5, jy2: rand() - 0.5, lane: rand(),
          wob: rand() * Math.PI * 2,
          slot: 0
        });
      }
    });
    // arrival order inside each (group, outcome) pile
    for (const g of [0, 1]) for (const pass of [true, false]) {
      dots.filter((d) => d.g === g && d.pass === pass).sort((a, b) => a.start + a.dur - (b.start + b.dur)).forEach((d, i) => { d.slot = i; });
    }
    total = Math.max(...dots.map((d) => d.start + d.dur)) + HOLD;
  }

  function computeLayout() {
    const small = W < 460;
    const top = small ? 34 : 38;
    const bottom = H - (small ? 14 : 18);
    const xs = W * 0.07;
    const g1 = W * (small ? 0.22 : 0.2);
    const g2 = W * (small ? 0.58 : 0.56);
    const binX = W * (small ? 0.68 : 0.67);
    const binW = W - binX - 8;
    const subW = binW / 2;
    const mid = top + (bottom - top) * 0.52;
    // largest dot size whose tallest pile still fits under the running totals
    const header = small ? 40 : 48;
    const room = mid - 8 - (top + 14 + header);
    const biggest = Math.ceil((Math.max(cfg.poor, cfg.rich) / 100) * n);
    let r = small ? 2.5 : 3.7, sp, cols;
    for (; r > 1.6; r -= 0.1) {
      sp = r * 2 + 1.5;
      cols = Math.max(2, Math.floor((subW - 4) / sp));
      if (Math.ceil(biggest / cols) * sp <= room) break;
    }
    layout = { small, r, sp, top, bottom, xs, g1, g2, binX, binW, subW, cols, mid, midY: (top + bottom) / 2 };
  }

  function slotXY(d) {
    const L = layout;
    const col = d.slot % L.cols;
    const row = Math.floor(d.slot / L.cols);
    const x = L.binX + d.g * L.subW + 2 + col * L.sp + L.sp / 2;
    const base = d.pass ? L.mid - 8 : L.bottom - 4;
    return [x, base - row * L.sp - L.sp / 2];
  }

  function makeSprites() {
    const mk = (hex) => {
      const s = document.createElement('canvas');
      const R = Math.ceil(layout.r * 2.9 * dpr);
      s.width = s.height = R * 2;
      const c = s.getContext('2d');
      const g = c.createRadialGradient(R, R, 0, R, R, R);
      g.addColorStop(0, hex + 'ff');
      g.addColorStop(0.28, hex + 'dd');
      g.addColorStop(0.42, hex + '55');
      g.addColorStop(1, hex + '00');
      c.fillStyle = g;
      c.fillRect(0, 0, R * 2, R * 2);
      return { img: s, R: R / dpr };
    };
    sprites = [mk(COLORS.poor), mk(COLORS.rich)];
  }

  function drawBackground() {
    const L = layout;
    bg = document.createElement('canvas');
    bg.width = W * dpr; bg.height = H * dpr;
    const c = bg.getContext('2d');
    c.setTransform(dpr, 0, 0, dpr, 0, 0);
    const grad = c.createLinearGradient(0, 0, W, H);
    grad.addColorStop(0, '#0b2530');
    grad.addColorStop(1, '#14304b');
    c.fillStyle = grad;
    c.fillRect(0, 0, W, H);
    // band lanes
    c.strokeStyle = 'rgba(160,210,220,.10)';
    c.lineWidth = 1;
    for (let i = 0; i < 5; i++) {
      const y = lerp(L.top + 14, L.bottom - 14, i / 4);
      c.beginPath(); c.moveTo(L.g1 + 14, y); c.lineTo(L.g2 - 14, y); c.stroke();
    }
    // bins
    const bin = (y0, y1, label, accent) => {
      c.fillStyle = accent ? 'rgba(120,220,200,.10)' : 'rgba(255,255,255,.04)';
      c.strokeStyle = accent ? 'rgba(120,220,200,.45)' : 'rgba(200,220,230,.22)';
      c.lineWidth = 1;
      c.beginPath();
      if (c.roundRect) c.roundRect(L.binX, y0, L.binW, y1 - y0, 6); else c.rect(L.binX, y0, L.binW, y1 - y0);
      c.fill(); c.stroke();
      c.fillStyle = accent ? '#bff3e8' : '#c8d8de';
      c.font = '600 ' + (L.small ? 10 : 11.5) + 'px system-ui, sans-serif';
      c.textAlign = 'left';
      c.fillText(label, L.binX + 4, y0 - 5, L.binW);
    };
    bin(L.top + 14, L.mid, labels.binUni, true);
    bin(L.mid + 22, L.bottom, labels.binOther, false);
    // gates (static frame; the glow is drawn per frame)
    c.font = '700 ' + (L.small ? 10 : 11.5) + 'px system-ui, sans-serif';
    c.textAlign = 'center';
    c.fillStyle = '#e8f4f6';
    c.fillText(labels.gate1, L.g1, 15, W * 0.26);
    c.fillText(labels.gate2, L.g2, 15, W * 0.26);
    c.font = '500 ' + (L.small ? 9.5 : 10.5) + 'px system-ui, sans-serif';
    c.fillStyle = '#a9c4cc';
    c.fillText(labels.gate1sub, L.g1, 28, W * 0.26);
    c.fillText(labels.gate2sub, L.g2, 28, W * 0.26);
    c.fillStyle = '#a9c4cc';
    c.fillText(labels.band, (L.g1 + L.g2) / 2, L.bottom + 12, L.g2 - L.g1);
    c.fillText(labels.spawn, L.xs + 6, L.bottom + 12, L.g1 - L.xs);
  }

  function drawGates(frameT) {
    const L = layout;
    [L.g1, L.g2].forEach((x, i) => {
      const glow = gateGlow[i];
      const gapY0 = L.midY - (L.bottom - L.top) * 0.16;
      const gapY1 = L.midY + (L.bottom - L.top) * 0.16;
      ctx.lineCap = 'round';
      ctx.lineWidth = 4;
      ctx.strokeStyle = `rgba(190,230,235,${0.5 + 0.4 * glow})`;
      ctx.beginPath(); ctx.moveTo(x, L.top + 16); ctx.lineTo(x, gapY0); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(x, gapY1); ctx.lineTo(x, L.bottom); ctx.stroke();
      if (glow > 0.02) {
        ctx.strokeStyle = `rgba(150,240,225,${0.45 * glow})`;
        ctx.lineWidth = 9;
        ctx.beginPath(); ctx.moveTo(x, gapY0); ctx.lineTo(x, gapY1); ctx.stroke();
      }
    });
    void frameT;
  }

  function pos(d, frameT) {
    const L = layout;
    const u = (frameT - d.start) / d.dur;
    if (u <= 0) return null;
    const gy = L.midY;
    const spawnY = lerp(L.top + 24, L.bottom - 24, 0.2 + 0.6 * d.jy + 0.2);
    const sx = L.xs;
    const laneY = lerp(L.top + 20, L.bottom - 20, d.lane);
    const p1 = [L.g1, gy + d.jy * (L.bottom - L.top) * 0.22];
    const p2 = [lerp(L.g1, L.g2, 0.55), laneY];
    const p3 = [L.g2, gy + d.jy2 * (L.bottom - L.top) * 0.22];
    const fin = slotXY(d);
    const kf = [[sx, spawnY], p1, p2, p3, fin];
    const ts = [0, 0.2, 0.52, 0.74, 1];
    if (u >= 1) return fin;
    let k = 0;
    while (k < 3 && u > ts[k + 1]) k++;
    const a = kf[k], b = kf[k + 1];
    const s = smooth((u - ts[k]) / (ts[k + 1] - ts[k]));
    const x = lerp(a[0], b[0], s);
    let y = lerp(a[1], b[1], s);
    if (k === 1) y += Math.sin(d.wob + u * 18) * 1.6;
    return [x, y];
  }

  function draw(frameT, clean) {
    if (!ctx) return;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.globalAlpha = clean ? 1 : 0.34;
    ctx.drawImage(bg, 0, 0, W, H);
    ctx.globalAlpha = 1;
    // keep the running totals crisp: restore a clean patch behind them
    {
      const L0 = layout;
      const ry = L0.top + 14 + 2, rh = L0.small ? 34 : 40;
      ctx.drawImage(bg, L0.binX * dpr, ry * dpr, L0.binW * dpr, rh * dpr, L0.binX, ry, L0.binW, rh);
    }
    // gate glow: a dot crossing the gate x within the last moments
    gateGlow = [0, 0];
    const counts = [[0, 0], [0, 0]]; // [group][uni, other]
    const L = layout;
    for (const d of dots) {
      const u = (frameT - d.start) / d.dur;
      if (u > 0.2 - 0.04 && u < 0.2 + 0.1) gateGlow[0] = Math.min(1, gateGlow[0] + 0.12);
      if (u > 0.74 - 0.04 && u < 0.74 + 0.1) gateGlow[1] = Math.min(1, gateGlow[1] + 0.12);
      if (u >= 1) counts[d.g][d.pass ? 0 : 1]++;
    }
    drawGates(frameT);
    const sorted = dots; // order is fine: halos add, final slots never overlap
    for (const d of sorted) {
      const p = pos(d, frameT);
      if (!p) continue;
      const sp = sprites[d.g];
      ctx.drawImage(sp.img, p[0] - sp.R, p[1] - sp.R, sp.R * 2, sp.R * 2);
    }
    // running totals above each column: scaled to the saved result so the last number is the saved one
    const kPass = [dots.filter((d) => d.g === 0 && d.pass).length, dots.filter((d) => d.g === 1 && d.pass).length];
    const saved = [cfg.poor, cfg.rich];
    ctx.textAlign = 'center';
    for (const g of [0, 1]) {
      const shown = kPass[g] ? Math.round((counts[g][0] / kPass[g]) * saved[g]) : 0;
      const cx = L.binX + g * L.subW + L.subW / 2;
      ctx.font = '700 ' + (L.small ? 14 : 18) + 'px Georgia, serif';
      ctx.fillStyle = g === 0 ? COLORS.poor : COLORS.rich;
      const ty = L.top + 14 + (L.small ? 17 : 21);
      ctx.fillText(String(shown), cx, ty);
      ctx.font = '500 ' + (L.small ? 8.5 : 9.5) + 'px system-ui, sans-serif';
      ctx.fillStyle = '#c8d8de';
      ctx.fillText(labels.per100, cx, ty + (L.small ? 10 : 12), L.subW);
    }
    cfg.onProgress && cfg.onProgress(Math.min(1, frameT / total));
  }

  function resize() {
    if (!canvas) return false;
    const w = Math.round(canvas.getBoundingClientRect().width);
    if (!w) return false;
    const h = w < 460 ? 270 : w < 700 ? 300 : 330;
    dpr = Math.min(2, window.devicePixelRatio || 1);
    if (w === W && h === H && bg) return true;
    W = w; H = h;
    canvas.style.height = h + 'px';
    canvas.width = Math.round(W * dpr);
    canvas.height = Math.round(H * dpr);
    ctx = canvas.getContext('2d');
    computeLayout();
    makeSprites();
    drawBackground();
    return true;
  }

  function frame(ts) {
    rafId = 0;
    if (paused || !visible) { last = 0; return; }
    if (!last) last = ts;
    const dt = Math.min(0.05, (ts - last) / 1000);
    last = ts;
    t = Math.min(total, t + dt);
    draw(t, false);
    if (t < total) rafId = requestAnimationFrame(frame);
    else { finished = true; draw(t, true); cfg.onState && cfg.onState('done'); }
  }

  function kick() {
    if (!rafId && !paused && visible && !finished) rafId = requestAnimationFrame(frame);
  }

  function showFinal() {
    t = total; finished = true; draw(t, true);
    cfg.onState && cfg.onState('done');
  }

  const api = {
    mount(el, config) {
      canvas = el; cfg = config; labels = config.labels;
      n = M.isSmall() ? 48 : 100;
      stop();
      if (!resize()) {
        // not laid out yet (hidden tab): try again shortly
        requestAnimationFrame(() => api.mount(el, config));
        return;
      }
      buildDots();
      t = 0; finished = false; paused = false; last = 0;
      canvas.setAttribute('aria-label', labels.aria);
      if (M.reduced()) { showFinal(); } else { draw(0, true); kick(); cfg.onState && cfg.onState('playing'); }
      const ro = new ResizeObserver(() => {
        const was = W;
        if (resize() && W !== was) { draw(t, true); }
      });
      ro.observe(canvas);
      const unwatch = M.watchVisible(canvas, (v) => { visible = v; if (v) kick(); });
      const onVis = () => { if (!document.hidden) kick(); };
      document.addEventListener('visibilitychange', onVis);
      stop = () => { ro.disconnect(); unwatch(); document.removeEventListener('visibilitychange', onVis); if (rafId) cancelAnimationFrame(rafId); rafId = 0; };
    },
    setLabels(next) {
      labels = next; cfg.labels = next;
      if (!canvas) return;
      canvas.setAttribute('aria-label', labels.aria);
      if (bg) { drawBackground(); draw(t, true); }
    },
    replay() {
      if (!canvas || M.reduced()) return;
      t = 0; finished = false; paused = false; last = 0;
      cfg.onState && cfg.onState('playing');
      kick();
    },
    togglePause() {
      if (finished) { api.replay(); return false; }
      paused = !paused;
      if (!paused) { last = 0; kick(); }
      cfg.onState && cfg.onState(paused ? 'paused' : 'playing');
      return paused;
    },
    get state() { return finished ? 'done' : paused ? 'paused' : 'playing'; },
    isMounted() { return !!canvas; }
  };

  window.GZ_FLOW = api;
})();
