"""v2.1 runs, amendment 1 revised (spec: reports/V2_1_SPEC.md).

Usage: python run_v21.py WORKERS [LIMIT] [TARGET] [U_MULT]  -> v2_1/results/v21_runs*.csv
Per setting and variant (Y, O):
  1. v2 baseline run (YANG off) gives P(uni | HS track) -> value of each track, V_track (section 4);
  2. p0 calibrated under bm so pre-zhongkao participation = TARGET (default 0.20, section 2);
  3. noban, fullban and the 8 Shapley coalitions under bm, all with that p0 (paired).
"""
import itertools
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'battery'))
from final_common import V, kept_ids  # noqa: E402  (v2 shim)
import gz_v61  # noqa: E402
import yang_choice as yc  # noqa: E402

TARGET = float(sys.argv[3]) if len(sys.argv) > 3 else 0.20
U_MULT = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
N_CAL = 10_000
import os  # noqa: E402
GPU = os.environ.get('V21_GPU', '1') == '1'
MAX_ITER = 40
MECH = {'home': {'HOME': 0.0}, 'zone': {'TEACH_ZONE': 0.0}, 'tut': {'_ban': True, 'POST_EFF': 0.0}}
COAL = [c for k in range(4) for c in itertools.combinations(MECH, k)]


def v_track(seed, kw):
    """Value of (non-academic, academic, elite) tracks from our own model's college outcomes (v2 baseline)."""
    d = gz_v61.run(n=V.N_PUPILS, seed=seed, **kw)
    acad, elite, uni = d['acad'], d['elite'], d['uni']
    reg = acad & ~elite
    pu_reg = float(uni[reg].mean()) if reg.any() else 0.0
    pu_el = float(uni[elite].mean()) if elite.any() else 0.0
    dj = yc.delta_j
    v = [1.0 + dj[0], (1 - pu_reg) * (1 + dj[1]) + pu_reg * (1 + dj[2]), (1 - pu_el) * (1 + dj[1]) + pu_el * (1 + dj[2])]
    return v, pu_reg, pu_el


def go(seed, kw, tech, regime, mods, p0, vt, n=None):
    mods = dict(mods)
    if mods.pop('_ban', False):
        regime = 'ban'
    Y = {'tech': tech, 'regime': regime, 'phi': 3.5, 'p0': p0, 'v_track': vt, 'u_mult': U_MULT, 'max_iter': MAX_ITER, 'gpu': GPU}
    return gz_v61.run(n=n or V.N_PUPILS, seed=seed, **{**kw, **mods, 'YANG': Y})


def calibrate(seed, kw, tech, vt):
    """p0 so that bm participation = TARGET. Search on x = log(1 + p0) with Illinois regula falsi on a N_CAL-pupil
    run (same seed); the result is then checked on the full population (part_at_p0, reported)."""
    pts = []
    def f(x):
        v = float(go(seed, kw, tech, 'bm', {}, float(np.expm1(x)), vt, n=N_CAL)['pre'].mean()) - TARGET
        pts.append((x, v)); return v
    f0 = f(0.0)
    if f0 <= 0:
        return 0.0, pts, 'target at or above participation at p0 = 0'
    xa, fa = 0.0, f0
    xb = np.log1p(4.0); fb = f(xb)
    while fb > 0:
        xa, fa = xb, fb; xb += 1.4; fb = f(xb)
        if xb > 10:
            return float(np.expm1(xb)), pts, 'target unreachable'
    side = 0
    for _ in range(8):
        xc = (xa * fb - xb * fa) / (fb - fa); fc = f(xc)
        if abs(fc) < 0.004:
            xa = xb = xc; break
        if fc > 0:
            xa, fa = xc, fc
            if side == 1: fb /= 2
            side = 1
        else:
            xb, fb = xc, fc
            if side == -1: fa /= 2
            side = -1
    return float(np.expm1(0.5 * (xa + xb))), pts, 'ok'


def summ(d):
    m = V.metrics(d, 'b'); mo = V.C.moments(d); y = d['yang']; wr = d['wr']
    top, bot = wr >= 0.6, wr < 0.4
    ps = y['p_star']; pre = d['pre']
    return {'gap': 100 * (m['b_rich40'] - m['b_poor40']), 'T': m['b_T'], 'S': m['b_S'],
            'any_stage': mo['any_stage'], 'gap40_any': mo['gap40_any'],
            'pre_part': float(pre.mean()), 'pre_gap40': float(pre[top].mean() - pre[bot].mean()),
            'mean_p': float(ps.mean()), 'mean_p_takers': float(ps[pre].mean()) if pre.any() else 0.0,
            'mean_carry_takers': float(y['carry'][pre].mean()) if pre.any() else np.nan,
            'median_y': float(np.median(y['y'])),
            'out_of_support': y['share_hexp_outside_support'], 'infeasible_at_0': y['share_infeasible_at_0'],
            'iters': y['iters'], 'converged': y['converged'], 'dist': y['dist'], 'changed_last': y['changed_last']}


def paperc(d):
    y = d['yang']; pre = d['pre'].astype(float); sd = d['sd_zk0']
    if pre.sum() < 10 or pre.mean() > 0.99:
        return {}
    X = np.column_stack([np.ones_like(pre), pre, d['logw'], d['tal']])
    beta = np.linalg.lstsq(X, d['zk'] / sd, rcond=None)[0][1]
    em = y['effect']
    return {'pc_beta': float(beta), 'pc_true': float(em[pre > 0].mean() / sd),
            'pc_corr_p_tal': float(np.corrcoef(y['p_star'], d['tal'])[0, 1]),
            'pc_corr_p_wealth': float(np.corrcoef(y['p_star'], d['logw'])[0, 1])}


def one(task):
    i, tech = task
    _, _, _, _, seed, kw = V.setting(i)
    t0 = time.time()
    vt, pu_reg, pu_el = v_track(seed, kw)
    p0, pts, status = calibrate(seed, kw, tech, vt)
    xs = sorted(pts); mono = bool(all(b[1] <= a[1] + 0.01 for a, b in zip(xs, xs[1:])))
    meta = {'draw': i, 'tech': tech, 'target': TARGET, 'u_mult': U_MULT, 'p0': p0, 'n_calib_evals': len(pts),
            'monotone': mono, 'calib_status': status, 'V_acad': vt[1], 'V_elite': vt[2],
            'P_uni_acad_regular': pu_reg, 'P_uni_elite': pu_el, 'PRE_EFF': kw.get('PRE_EFF', np.nan)}
    rows = []
    for name, regime, mods in ([('noban', 'noban', {}), ('fullban', 'ban', {'TERM_SHARE': 0, 'HOL_SHARE': 0})]
                               + [('off:' + '+'.join(c) if c else 'base', 'bm', {k: v for m in c for k, v in MECH[m].items()})
                                  for c in COAL]):
        d = go(seed, kw, tech, regime, mods, p0, vt)
        r = {**meta, 'run': name, **summ(d)}
        if name == 'base':
            meta['part_at_p0_full_n'] = r['pre_part']
        if name == 'base':
            r.update(paperc(d))
        rows.append(r)
    for r in rows:
        r['secs'] = time.time() - t0
        r['part_at_p0_full_n'] = meta.get('part_at_p0_full_n')
    return rows


if __name__ == '__main__':
    ids = sorted(kept_ids())
    if len(sys.argv) > 2 and int(sys.argv[2]) > 0:
        ids = ids[:int(sys.argv[2])]
    tasks = [(i, t) for i in ids for t in ('Y', 'O')]
    out = HERE / 'results'; out.mkdir(exist_ok=True)
    tag = f'sub{sys.argv[2]}' if len(sys.argv) > 2 and int(sys.argv[2]) > 0 else 'runs'
    fn = out / f'v21a1_{tag}_t{TARGET:g}_u{U_MULT:g}.csv'
    rows = []; t0 = time.time()
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        for k, rr in enumerate(pool.map(one, tasks, chunksize=1)):
            rows += rr
            if k % 20 == 0:
                print(k, len(tasks), round(time.time() - t0), flush=True)
                pd.DataFrame(rows).to_csv(fn, index=False)
    pd.DataFrame(rows).to_csv(fn, index=False)
    print('DONE', fn.name, round(time.time() - t0), flush=True)
