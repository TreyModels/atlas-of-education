"""v1.2 runs (spec: SPEC.md). Version 1's settings, families choose pre-exam tutoring (Yang's rule), v1's screen.

Usage: python run_v12.py WORKERS [LIMIT] [TECH]   (TECH O = v1's own tutoring effect, default; Y = Yang's CES effect)
Writes results/v12_{TECH}_{runs|subN}.csv. Per setting:
  0. gate: family choice off reproduces v1's archived metrics exactly; this run also gives the track values;
  1. taste spread drawn (stream 41, U(0, 2)); price markup calibrated so post-ban pre-exam tutoring = 0.20;
  2. black-market ban (base), no ban, full ban, and the 8 Shapley coalitions over home, teachers, tutoring.
"""
import itertools
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
R = HERE.parent
sys.path.insert(0, str(R / 'guangzhou-final'))
sys.path.insert(0, str(R / 'guangzhou-v2' / 'v2_1'))
import final_common as F  # noqa: E402  (v1 frozen design)
from rev26_common import quartile_ratios  # noqa: E402
import gz_v61  # noqa: E402
import yang_choice as yc  # noqa: E402

TECH = sys.argv[3] if len(sys.argv) > 3 else 'O'
EFF = float(sys.argv[4]) if len(sys.argv) > 4 else None   # effect sweep: per-taker effect at Yang's mean spend (PRE_EFF override)
TARGET = 0.20
N_CAL = 10_000
MAX_ITER = 40
GPU = os.environ.get('V12_GPU', '1') == '1'
TASTE_RANGE = (0.0, 4.0)   # widened from (0, 2) after the 2-setting smoke test (spread 1.8 gave ratio 6.2)
WINDOWS = {'pre_share': (0.15, 0.30), 'post_share': (0.20, 0.40), 'R2zk': (0.08, 0.17), 'pre_ratio': (2.5, 6.0)}
GATE_KEYS = ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk')
MECH = {'home': {'HOME': 0.0}, 'teach': {'TEACH_ZONE': 0.0}, 'tut': {'_ban': True, 'POST_EFF': 0.0}}
COAL = [c for k in range(4) for c in itertools.combinations(MECH, k)]
REF = {int(r['draw']): r for r in F.kept_rows()}


def taste_sd(i):
    return float(np.random.default_rng(np.random.SeedSequence([F.v4.SEED, int(i), 41])).uniform(*TASTE_RANGE))


def go(seed, kw, regime, mods, p0, vt, sd_t, n=None):
    mods = dict(mods)
    if mods.pop('_ban', False):
        regime = 'ban'
    Y = {'tech': TECH, 'regime': regime, 'phi': 3.5, 'p0': p0, 'v_track': vt, 'u_mult': 1.0, 'max_iter': MAX_ITER,
         'gpu': GPU, 'taste_sd': sd_t}
    return gz_v61.run(n=n or F.N_PUPILS, seed=seed, **{**kw, **mods, 'YANG': Y})


def calibrate(seed, kw, vt, sd_t):
    """p0 so that black-market-ban participation = TARGET; Illinois regula falsi on x = log(1 + p0), N_CAL pupils."""
    pts = []

    def f(x):
        v = float(go(seed, kw, 'bm', {}, float(np.expm1(x)), vt, sd_t, n=N_CAL)['pre'].mean()) - TARGET
        pts.append((x, v))
        return v
    xa, fa = 0.0, f(0.0)
    if fa <= 0:
        return 0.0, pts, 'target at or above participation at p0 = 0'
    xb = np.log1p(4.0); fb = f(xb)
    while fb > 0:
        xa, fa = xb, fb; xb += 1.4; fb = f(xb)
        if xb > 12:
            return float(np.expm1(xb)), pts, 'target unreachable'
    side = 0
    for _ in range(10):
        xc = (xa * fb - xb * fa) / (fb - fa); fc = f(xc)
        if abs(fc) < 0.004:
            xa = xb = xc
            break
        if fc > 0:
            xa, fa = xc, fc
            if side == 1:
                fb /= 2
            side = 1
        else:
            xb, fb = xc, fc
            if side == -1:
                fa /= 2
            side = -1
    return float(np.expm1(0.5 * (xa + xb))), pts, 'ok'


def outcomes(d):
    m = F.metrics(d, 'm'); q = quartile_ratios(d); wr = d['wr']; pre = d['pre']
    top, bot = wr >= 0.6, wr < 0.4
    r = {k: m['m_' + k] for k in GATE_KEYS}
    r['gap'] = 100.0 * (r['rich40'] - r['poor40'])
    r['pre_ratio'] = q['pre_ratio']; r['pre_q1'] = q['pre_q1']; r['pre_q4'] = q['pre_q4']
    r['pre_gap40'] = float(pre[top].mean() - pre[bot].mean())
    y = d.get('yang')
    if y is not None:
        r.update({'mean_p_takers': float(y['p_star'][pre].mean()) if pre.any() else 0.0,
                  'carry_takers': float(y['carry'][pre].mean()) if pre.any() else np.nan,
                  'iters': y['iters'], 'converged': y['converged'],
                  'out_of_support': y['share_hexp_outside_support'], 'infeasible_at_0': y['share_infeasible_at_0'],
                  'corr_p_tal': float(np.corrcoef(y['p_star'], d['tal'])[0, 1]),
                  'corr_p_wealth': float(np.corrcoef(y['p_star'], d['logw'])[0, 1])})
        if 10 <= pre.sum() < len(pre) - 10:
            sd = d['sd_zk0']; X = np.column_stack([np.ones(len(pre)), pre.astype(float), d['logw']])
            r['pc_beta_wealth_ctrl'] = float(np.linalg.lstsq(X, d['zk'] / sd, rcond=None)[0][1])
            r['pc_true'] = float(y['effect'][pre].mean() / sd)
    return r


def one(i):
    seed, kw = F.main_setting(i)
    kw_v1 = kw
    t0 = time.time()
    d0 = gz_v61.run(n=F.N_PUPILS, seed=seed, **kw_v1)                      # family choice off = v1
    m0 = F.metrics(d0, 'g'); ref = REF[int(i)]
    gate = int(all(abs(m0['g_' + k] - float(ref['rev26_' + k])) <= 1e-12 for k in GATE_KEYS))
    acad, elite, uni = d0['acad'], d0['elite'], d0['uni']
    reg = acad & ~elite
    pu_r = float(uni[reg].mean()); pu_e = float(uni[elite].mean()); dj = yc.delta_j
    vt = [1.0 + dj[0], (1 - pu_r) * (1 + dj[1]) + pu_r * (1 + dj[2]), (1 - pu_e) * (1 + dj[1]) + pu_e * (1 + dj[2])]
    sd_t = taste_sd(i)
    if EFF is not None:
        kw = {**kw, 'PRE_EFF': EFF}
    p0, pts, status = calibrate(seed, kw, vt, sd_t)
    xs = sorted(pts)
    meta = {'draw': i, 'tech': TECH, 'eff_override': EFF, 'gate_v1_reproduced': gate, 'taste_sd': sd_t, 'p0': p0, 'calib_status': status,
            'n_calib_evals': len(pts), 'monotone': int(all(b[1] <= a[1] + 0.01 for a, b in zip(xs, xs[1:]))),
            'V_acad': vt[1], 'V_elite': vt[2], 'PRE_EFF': kw['PRE_EFF'], 'v1_gap': 100 * (float(ref['rev26_rich40']) - float(ref['rev26_poor40']))}
    rows = [{**meta, 'run': 'v1_frozen', **{k: m0['g_' + k] for k in GATE_KEYS},
             'gap': 100 * (m0['g_rich40'] - m0['g_poor40']), 'pre_ratio': quartile_ratios(d0)['pre_ratio']}]
    for name, regime, mods in ([('noban', 'noban', {}), ('fullban', 'ban', {'TERM_SHARE': 0, 'HOL_SHARE': 0})]
                               + [('off:' + '+'.join(c) if c else 'base', 'bm', {k: v for m in c for k, v in MECH[m].items()})
                                  for c in COAL]):
        rows.append({**meta, 'run': name, **outcomes(go(seed, kw, regime, mods, p0, vt, sd_t))})
    base = next(r for r in rows if r['run'] == 'base')
    acc = int(all(lo <= base[k] <= hi for k, (lo, hi) in WINDOWS.items()))
    for r in rows:
        r['accepted_v1_screen'] = acc; r['secs'] = time.time() - t0
    return rows


if __name__ == '__main__':
    ids = sorted(REF)
    lim = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    if lim > 0:
        ids = ids[:lim]
    out = HERE / 'results'; out.mkdir(exist_ok=True)
    fn = out / f"v12_{TECH}_{'sub%d' % lim if lim else 'runs'}{'' if EFF is None else '_eff%g' % EFF}.csv"
    rows = []; t0 = time.time()
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        for k, rr in enumerate(pool.map(one, ids, chunksize=1)):
            rows += rr
            if k % 20 == 0:
                print(k, len(ids), round(time.time() - t0), flush=True)
                pd.DataFrame(rows).to_csv(fn, index=False)
    pd.DataFrame(rows).to_csv(fn, index=False)
    print('DONE', fn.name, round(time.time() - t0), flush=True)
