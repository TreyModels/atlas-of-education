"""v2.1 runs (spec: reports/V2_1_SPEC.md). Usage: python run_v21.py WORKERS [LIMIT] -> v2_1/results/v21_runs.csv"""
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

MECH = {'home': {'HOME': 0.0}, 'zone': {'TEACH_ZONE': 0.0}, 'tut': {'_ban': True, 'POST_EFF': 0.0}}
COAL = [c for k in range(4) for c in itertools.combinations(MECH, k)]


def go(seed, kw, tech, regime, mods):
    mods = dict(mods)
    if mods.pop('_ban', False):
        regime = 'ban'
    d = gz_v61.run(n=V.N_PUPILS, seed=seed, **{**kw, **mods, 'YANG': {'tech': tech, 'regime': regime, 'phi': 3.5}})
    return d


def summ(d):
    m = V.metrics(d, 'b'); mo = V.C.moments(d); y = d['yang']; wr = d['wr']
    top, bot = wr >= 0.6, wr < 0.4
    ps = y['p_star']; pre = d['pre']
    return {'gap': 100 * (m['b_rich40'] - m['b_poor40']), 'T': m['b_T'], 'S': m['b_S'],
            'any_stage': mo['any_stage'], 'gap40_any': mo['gap40_any'],
            'pre_part': float(pre.mean()), 'pre_gap40': float(pre[top].mean() - pre[bot].mean()),
            'mean_p': float(ps.mean()), 'mean_p_takers': float(ps[pre].mean()) if pre.any() else 0.0,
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
    rows = []; t0 = time.time()
    for name, regime, mods in ([('noban', 'noban', {}), ('fullban', 'ban', {'TERM_SHARE': 0, 'HOL_SHARE': 0})]
                               + [('off:' + '+'.join(c) if c else 'base', 'bm', {k: v for m in c for k, v in MECH[m].items()})
                                  for c in COAL]):
        d = go(seed, kw, tech, regime, mods)
        r = {'draw': i, 'tech': tech, 'run': name, **summ(d)}
        if name == 'base':
            r.update(paperc(d))
        rows.append(r)
    for r in rows:
        r['secs'] = time.time() - t0
    return rows


if __name__ == '__main__':
    ids = sorted(kept_ids())
    if len(sys.argv) > 2:
        ids = ids[:int(sys.argv[2])]
    tasks = [(i, t) for i in ids for t in ('Y', 'O')]
    out = HERE / 'results'; out.mkdir(exist_ok=True)
    rows = []; t0 = time.time()
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        for k, rr in enumerate(pool.map(one, tasks, chunksize=1)):
            rows += rr
            if k % 50 == 0:
                print(k, len(tasks), round(time.time() - t0), flush=True)
    pd.DataFrame(rows).to_csv(out / ('v21_runs.csv' if len(sys.argv) <= 2 else 'v21_smoke.csv'), index=False)
    print('DONE', round(time.time() - t0), flush=True)
