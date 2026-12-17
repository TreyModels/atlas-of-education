/* Independent mechanism demonstrations. No coefficients are estimated except Emerson (1975) NH3 equilibrium. */
(function (root) {
  'use strict';

  function rng(seed) {
    let s = seed >>> 0;
    return () => {
      s = (Math.imul(s, 1664525) + 1013904223) >>> 0;
      return s / 4294967296;
    };
  }

  function aquarium({ volume = 0.6, interval = 3, change = 0.8, removal = 0, light = 12, days = 90, feed = 1 } = {}) {
    let waste = 0;
    let algae = 0.05;
    return Array.from({ length: days + 1 }, (_, day) => {
      if (day) {
        waste = waste * (1 - removal) + feed / Math.max(0.05, volume);
        if (day % interval === 0) waste *= 1 - change;
        algae = Math.max(0, Math.min(1, algae + 0.12 * algae * (1 - algae) * (light / 8) * (waste / (1 + waste)) - 0.01 * algae));
      }
      return { day, waste, algae };
    });
  }

  // Emerson et al. (1975) unionized ammonia (NH3) + osmotic/acidic slime-coat hazard model for the 0.45 L Ganten jar.
  function jar({ volume = 0.45, interval = 3, change = 0.67, ph = 5.9, temp = 28, biofilter = 0, tanPerDay = 0.4, days = 120 } = {}) {
    const pKa = 0.09018 + 2729.92 / (temp + 273.15);
    const fNH3 = 1 / (1 + Math.pow(10, pKa - ph));
    let tan = 0;
    let damage = 0;
    let surv = 1;
    return Array.from({ length: days + 1 }, (_, day) => {
      if (day) {
        tan = tan * (1 - biofilter) + tanPerDay / Math.max(0.08, volume);
        let shock = 0;
        if (day % interval === 0) {
          tan *= 1 - change;
          shock = Math.max(0, change - 0.3) * (volume < 5 ? 0.028 : 0.005);
        }
        const nh3Now = tan * fNH3;
        const nh3Stress = Math.max(0, nh3Now - 0.02) * 1.4;
        const acidStress = Math.max(0, 6.4 - ph) * 0.008;
        const warmBacteria = temp >= 25 ? 1 + 0.08 * (temp - 25) : 0.7;
        damage = Math.min(1, damage * 0.985 + shock + nh3Stress + acidStress);
        const hazard = nh3Stress * 1.2 + Math.max(0, damage - 0.25) * 0.14 * warmBacteria;
        surv *= Math.exp(-hazard);
      }
      return { day, tan, nh3: tan * fNH3, damage, surv };
    });
  }

  // Sanitary sewer mortality model (0-120 min post-flush): mechanical drop, hypoxia (no labyrinth organ),
  // Emerson (1975) sewage NH3 (~30 mg/L TAN), and surfactant gill stripping.
  function toilet({ tan = 30, ph = 7.4, temp = 26, doLevel = 0.5, detergent = 0.6, pipeTrauma = 0.35, minutes = 120 } = {}) {
    const pKa = 0.09018 + 2729.92 / (temp + 273.15);
    const fNH3 = 1 / (1 + Math.pow(10, pKa - ph));
    const nh3 = tan * fNH3;
    let surv = Math.max(0, 1 - pipeTrauma);
    let gill = 1;
    return Array.from({ length: minutes + 1 }, (_, min) => {
      if (min) {
        // Surfactants + acute NH3 erode gill gas-exchange capacity; low DO (<2 mg/L) drives rapid asphyxiation.
        gill = Math.max(0.05, gill * (1 - 0.015 * detergent - 0.02 * Math.min(2, nh3)));
        const hypoxiaHazard = Math.max(0, 2.5 - doLevel * gill) * 0.035;
        const nh3Hazard = Math.max(0, nh3 - 0.05) * 0.06;
        const screenHazard = min > 60 ? 0.08 : 0; // mechanical bar screens / pumps at WWTP
        surv *= Math.exp(-(hypoxiaHazard + nh3Hazard + screenHazard));
      }
      return { min, nh3, gill, surv };
    });
  }

  function retail({ reserve = 3000, rent = 1800, maintenance = 500, traffic = 12, margin = 12, online = 0.4, cluster = 1, months = 12, seed = 6971 } = {}) {
    let cash = reserve;
    const r = rng(seed);
    let closed = false;
    return Array.from({ length: months }, (_, i) => {
      if (closed) return { month: i + 1, cash, inventory: 0, closed };
      const inventory = Math.min(1, Math.max(0.15, cash / 3000));
      const customers = 30 * traffic * cluster * (1 - online) * (0.7 + 0.3 * inventory) * (0.75 + 0.5 * r());
      cash += customers * margin - rent - maintenance;
      closed = cash <= 0;
      return { month: i + 1, cash, inventory, closed };
    });
  }

  function buyer({ budget = 50, months = 12, online = false, localShrimp = false, display = true, affinity = 1, concern = 0.8 } = {}) {
    const cost = v => 1.4 * Math.log(1 + v / Math.max(1, budget));
    const short = 12 / Math.max(1, months);
    const a = [
      ['Betta', 3.7 + (display ? 1.4 : 0) - cost(display ? 10 : 120)],
      ['Shrimp colony', online || localShrimp ? 4.2 * affinity - cost(180) - short * (1 + 2 * concern) : -Infinity],
      ['Cat or dog', -0.5 - short],
      ['Other pet', -0.1],
      ['No pet', 1.6],
    ];
    const total = a.reduce((s, [, u]) => s + Math.exp(u), 0);
    return a.map(([name, u]) => ({ name, p: Math.exp(u) / total }));
  }

  function assurance({ trust = 0.7, risk = 0.65, assures = true, research = false, need = 8 } = {}) {
    const perceived = research ? 0.9 : risk * (1 - (assures ? trust * 0.85 : 0));
    return { perceived, purchase: 1 / (1 + Math.exp(-(need * 0.4 - perceived * 100 * 0.055 - 1))) };
  }

  function escape({ warning = 150, speed = 1.2, detect = 0.75, cover = 15, seed = 6971, n = 2000 } = {}) {
    const r = rng(seed);
    const c = { shelter: 0, evades: 0, captured: 0 };
    for (let i = 0; i < n; i++) {
      const w = r() < detect ? Math.max(0, warning + (r() - 0.5) * 100) : r() * 20;
      const t = Math.max(0, (w - (7 + 13 * r())) / 1000);
      const d = 100 * speed * (0.6 + 0.8 * r()) * (t - 0.05 * (1 - Math.exp(-t / 0.05)));
      const radius = 2 + 4 * r();
      c[d >= cover ? 'shelter' : d >= radius ? 'evades' : 'captured']++;
    }
    return c;
  }

  const api = { aquarium, jar, toilet, retail, buyer, assurance, escape };
  if (typeof module !== 'undefined') module.exports = api;
  else root.ToyModels = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
