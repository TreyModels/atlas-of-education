/* Demonstration only. All numeric inputs are illustrative, not fitted. */
(function (root) {
  'use strict';

  const defaults = {
    n: 5000,
    seed: 6971,
    upstream: true,
    firstLoss: 0.6,
    // Zero planned fish budget; ~$50 (~350 CNY) upper ceiling for an impulse low-maintenance pet (Publix checkout analogy).
    initialBudget: 350,
    bettaPrice: 10,
    tankPrice: 95,
    budgetAfterLoss: 120,
    stayMonths: 12,
    shrimpAffinity: 1,
    shrimpLocal: 0,
    onlineAware: 0,
    shrimpSetup: 180,
    departureConcern: 0.8,
    sellerAssurance: 1,
    sellerTrust: 0.7,
    compatRisk: 0.65,
    researchFirst: 0,
    algaeNeed: 8,
    liquidation: 0.5,
    liquidationOfferBoost: 0.3,
    lightHours: 12,
    experience: 0.85,
    mobility: 0.85,
    space: 0.7,
    travel: 0.75,
    display: 0.85,
    replace: 0.85,
    upgrade: 0.85,
    // Predictable algae bloom within 2-3 weeks of tank setup.
    algae: 0.9,
    onlineSearchFailure: 0.65,
    localPurchase: 0.85,
    suckerOffer: 0.7,
    // ~5 months of rumination after learning about slime-coat aggression before removal.
    ruminationMonths: 5,
    conflict: 0.85,
    removal: 0.9,
    // Retail structure: lack of store clustering & online hollowing raise shop closure risk.
    storeCluster: 0.25,
    onlineHollowing: 0.7,
    closure: 0.25,
    effort: 10,
    riverKnown: 1,
    care: 2.5,
    ecorisk: 0.2,
    // Invasion ecology: "Chinese algae eater" misnomer leads buyer to assume species is native (1) vs. Mekong/Chao Phraya tropical (0).
    nativeAssumption: 1,
    invasionPenalty: 0.9,
    observed: false,
    days: 85,
    // Climate / ENSO: synthetic seasonal air anomaly (°C); late-2026 strong El Niño motivates +1.5°C default.
    warming: 1.5,
    waterBuffer: 1,
    thermalInertia: 0.27,
    baseline: 17,
    night: 0.8,
    coverBias: 2,
    // Uexküll Umwelt: sensory radius in grid cells (1 = 3x3 local neighborhood; 12 = Borges 1:1 global map).
    sensoryRadius: 1,
    pale: 1,
    attack: 0.012,
    warning: 150,
    // Neuroethology (PNAS 2008): Mauthner-cell C-start mean trigger latency (ms).
    neuralLatency: 13.5,
    speed: 1.2,
    detect: 0.75,
    // Aerial stocking literature (Utah DWR): 1-3 in. fish dropped 50-150 ft into open water have >95% survival; 0.03 captures residual thermal/osmotic shock.
    trauma: 0.03,
    coldThreshold: 16,
    coldRate: 0.015,
    // Neuroethology (PMC 2019): cooling degrades feedforward inhibition, causing occasional wrong-way C-start misfires.
    coldConfusion: 0.15,
    other: 0.002,
  };

  // 12x7 hypothetical river patch grid:
  // S = Rock shelter, F = Biofilm, O = Open water, C = Fast current, D = Deep pool
  const grid = [
    'SSFOOOOFSOSS',
    'SFOOCCOOFFSS',
    'FOOCCCOOOFOS',
    'OOCCCDDDOOFO',
    'FOOODDDDSOFO',
    'SFFODDDSSFFS',
    'SSSFFOOSSSFS',
  ];

  const habitats = {
    S: { cover: 0.95, food: 0.35, flow: 0.1, exposure: 0.1 },
    F: { cover: 0.35, food: 1, flow: 0.25, exposure: 0.5 },
    O: { cover: 0, food: 0.06, flow: 0.35, exposure: 1 },
    C: { cover: 0.05, food: 0.15, flow: 1, exposure: 0.7 },
    D: { cover: 0.4, food: 0.12, flow: 0.2, exposure: 0.25 },
  };

  function rng(seed) {
    let s = seed >>> 0;
    return () => {
      s = (Math.imul(s, 1664525) + 1013904223) >>> 0;
      return s / 4294967296;
    };
  }

  function sample(items, r) {
    let u = r() * items.reduce((s, x) => s + x.w, 0);
    for (const x of items) {
      u -= x.w;
      if (u <= 0) return x;
    }
    return items[items.length - 1];
  }

  function normal(r) {
    return Math.sqrt(-2 * Math.log(Math.max(1e-12, r()))) * Math.cos(2 * Math.PI * r());
  }

  // Burst-escape kinematics: Mauthner-cell latency (ms) + acceleration lag (tau = 0.05 s) + cold directional misfire.
  function escape(p, r, water) {
    const coldGap = Math.max(0, p.coldThreshold - water);
    if (p.coldConfusion > 0 && coldGap > 0 && r() < p.coldConfusion * Math.min(1, coldGap / 6)) {
      return false;
    }
    const warning = r() < p.detect ? Math.max(0, p.warning + (r() - 0.5) * 100) : r() * 20;
    const latency = Math.max(1, p.neuralLatency + (r() - 0.5) * 13);
    const t = Math.max(0, (warning - latency) / 1000);
    const d = 100 * p.speed * (0.6 + 0.8 * r()) * (t - 0.05 * (1 - Math.exp(-t / 0.05)));
    return d >= 2 + 4 * r();
  }

  const stages = [
    ['betta', 'Impulse buys betta'],
    ['loss', 'Unnamed first betta dies (~3 mo)'],
    ['replacement', 'Buys replacement (Hongbao)'],
    ['upgrade', 'Installs ¥95 tank (filter + light)'],
    ['algae', 'Predictable algae bloom (2–3 wk)'],
    ['local', 'Visits unclustered local shop'],
    ['sucker', 'Buys algae eater'],
    ['conflict', 'Slime-coat risk / rumination (~5 mo)'],
    ['remove', 'Removes algae eater'],
  ];

  function biography(p, r) {
    // Conditional on prior biography and an impulse street-vendor encounter (zero planned fish search).
    const affordability = (cost, budget) => 1.4 * Math.log(1 + cost / Math.max(1, budget));
    const short = 12 / Math.max(1, p.stayMonths);
    const choices = [
      {
        a: 'betta',
        w: Math.exp(
          -1 +
            2 * p.experience +
            1.2 * p.mobility +
            0.8 * p.space +
            0.8 * p.travel +
            1.4 * p.display -
            affordability(p.bettaPrice, p.initialBudget)
        ),
      },
      {
        a: 'shrimp',
        w:
          p.shrimpLocal || p.onlineAware
            ? Math.exp(
                3 * p.shrimpAffinity +
                  1.2 * p.experience -
                  affordability(p.shrimpSetup, p.initialBudget) -
                  short * (1 + 2 * p.departureConcern)
              )
            : 0,
      },
      { a: 'catDog', w: Math.exp(1.3 - 2 * p.mobility - 1.2 * p.space - 1.2 * p.travel - short) },
      { a: 'otherPet', w: Math.exp(0.5 - 0.7 * p.mobility - 0.4 * p.space - 0.5 * p.travel) },
      { a: 'none', w: Math.exp(0.9 + 0.5 * p.mobility + 0.5 * p.travel) },
    ];
    const reached = [];
    if (sample(choices, r).a !== 'betta') return reached;
    reached.push('betta');

    // Research can precede or follow purchase (ChatGPT check at home flagged slime-coat eating).
    const perceived = p.researchFirst ? 0.9 : p.compatRisk * (1 - p.sellerAssurance * p.sellerTrust * 0.85);
    const accept = 1 / (1 + Math.exp(-(p.algaeNeed * 0.4 - perceived * 100 * 0.055 - 1)));
    const upgrade = p.upgrade * Math.min(1, p.budgetAfterLoss / Math.max(1, p.tankPrice));
    const algae = Math.min(1, (p.algae * p.lightHours) / 12);
    const offer = Math.min(1, p.suckerOffer + p.liquidation * p.liquidationOfferBoost);
    const ruminationFactor = Math.min(1, 0.5 + 0.1 * p.ruminationMonths);
    const probs = [
      p.firstLoss,
      p.replace,
      upgrade,
      algae,
      p.onlineSearchFailure * p.localPurchase,
      offer * accept,
      p.conflict * ruminationFactor,
      p.removal,
    ];
    for (let k = 0; k < probs.length; k++) {
      if (r() >= probs[k]) break;
      reached.push(stages[k + 1][0]);
    }
    return reached;
  }

  function simulate(input = {}) {
    const p = { ...defaults, ...input };
    const count = {
      noChain: 0,
      return: 0,
      hold: 0,
      dispose: 0,
      river: 0,
      alive: 0,
      trauma: 0,
      cold: 0,
      predation: 0,
      other: 0,
      bridgeAlive: 0,
    };
    const curve = Array(p.days + 1).fill(0);
    const occ = Array(84).fill(0);
    let example = null;
    const funnel = Object.fromEntries(stages.map(([k]) => [k, 0]));
    const radius = Math.max(1, Math.round(p.sensoryRadius));
    const effectiveEcorisk = p.ecorisk + (p.nativeAssumption ? 0 : p.invasionPenalty);
    // Retail closure probability shaped by lack of neighborhood clustering and online hollowing.
    const effectiveClosure = Math.min(1, Math.max(0, p.closure + 0.25 * p.onlineHollowing * (1 - p.storeCluster)));

    for (let i = 0; i < p.n; i++) {
      const decision = rng(p.seed + Math.imul(i + 1, 2654435761));
      const r = rng((p.seed ^ 0x9e3779b9) + Math.imul(i + 1, 1597334677));

      if (p.upstream) {
        const reached = biography(p, rng((p.seed ^ 0x1234abcd) + Math.imul(i + 1, 1013904223)));
        for (const k of reached) funnel[k]++;
        if (reached.length !== stages.length) {
          count.noChain++;
          continue;
        }
      } else {
        for (const [k] of stages) funnel[k]++;
      }

      let closed = decision() < effectiveClosure;
      if (p.observed) closed = true;

      const actions = [
        { a: 'hold', w: Math.exp(0.35 * p.care - 0.6) },
        { a: 'dispose', w: Math.exp(-p.care) },
      ];
      if (!closed) actions.push({ a: 'return', w: Math.exp(p.care + 1.3) });
      if (p.riverKnown) actions.push({ a: 'river', w: Math.exp(p.care - 0.08 * p.effort - effectiveEcorisk) });

      const a = sample(actions, decision).a;
      count[a]++;
      if (a !== 'river') continue;

      curve[0]++;
      let x = 2;
      let y = 1;
      let hunger = 0.7;
      let water = p.baseline + p.warming + 3;
      let weather = 0;
      let reason = 'alive';
      const path = [[x, y]];
      const temps =
        example === null
          ? [{ day: 0, air: p.baseline + p.warming + 3 * Math.cos((2 * Math.PI * 45) / 180), water }]
          : null;

      const severe = r() < 1 - Math.exp(-14 / 65);
      const start = Math.floor(r() * Math.max(1, p.days - 8));

      if (r() < p.trauma) reason = 'trauma';
      if (reason === 'alive') count.bridgeAlive++;

      for (let day = 1; day <= p.days && reason === 'alive'; day++) {
        weather = 0.8 * weather + normal(r) * 1.1;
        const air =
          p.baseline +
          p.warming +
          3 * Math.cos((2 * Math.PI * (day + 45)) / 180) +
          weather -
          (severe && day >= start && day < start + 8 ? 5 : 0);
        water += p.thermalInertia * (air + p.waterBuffer - water);
        if (temps) temps.push({ day, air, water });

        for (let period = 0; period < 4 && reason === 'alive'; period++) {
          const dark = period >= 2;
          const active = r() < (dark ? p.night : 1 - p.night);
          if (active) {
            const opts = [];
            for (let dy = -radius; dy <= radius; dy++) {
              for (let dx = -radius; dx <= radius; dx++) {
                const nx = x + dx;
                const ny = y + dy;
                if (nx < 0 || nx >= 12 || ny < 0 || ny >= 7) continue;
                const k = habitats[grid[ny][nx]];
                opts.push({
                  nx,
                  ny,
                  w: Math.exp(
                    1.7 * hunger * k.food +
                      p.coverBias * k.cover -
                      0.65 * k.flow -
                      0.5 * k.exposure +
                      (dx === 0 && dy === 0 ? 0.2 : 0)
                  ),
                });
              }
            }
            const v = sample(opts, r);
            x = v.nx;
            y = v.ny;
          }
          const k = habitats[grid[y][x]];
          hunger = Math.max(0.05, Math.min(1, hunger + 0.035 - (active ? 0.13 * k.food : 0)));
          occ[y * 12 + x]++;
          if (example === null) path.push([x, y]);

          const encounter = Math.min(
            1,
            (p.attack / 4) * (dark ? 0.35 : 1.65) * k.exposure * (1 - 0.7 * k.cover) * (p.pale ? 1.8 : 1)
          );
          if (
            r() < encounter &&
            !escape({ ...p, speed: p.speed * Math.max(0.35, Math.min(1, (water - 8) / 10)) }, r, water)
          ) {
            reason = 'predation';
          }
        }

        if (reason === 'alive' && r() < 1 - Math.exp(-p.coldRate * Math.max(0, p.coldThreshold - water))) {
          reason = 'cold';
        }
        if (reason === 'alive' && r() < p.other) {
          reason = 'other';
        }
        if (reason === 'alive') curve[day]++;
      }

      count[reason]++;
      if (example === null) example = { path, reason, temps };
    }

    return { count, curve, occ, example, funnel, stages, params: p };
  }

  const api = { defaults, simulate, grid, habitats, stages };
  if (typeof module !== 'undefined') module.exports = api;
  else root.FishModel = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
