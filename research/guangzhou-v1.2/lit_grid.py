"""Literature grid on version 1 (Trey, 13 Dec 2026): plug in published tutoring prevalence and effect sizes, imposed
(not chosen), on v1's 342 kept settings. Everything else is v1 exactly (family choice off).

Worlds (pre-exam tutoring prevalence before and after the 2021 ban):
  lit   academic tutoring: 38.1% before (CIEFR 2017, Wei 2026) -> 20% after (Liu et al. 2024 Guangzhou school 19.75%;
        CIEFR 2025 national 20.1%)
  yang  any class incl. non-academic (CFPS, Yang 2026): 67.8% before (2020) -> 37.5% after (2022). Measures a broader
        thing than the model's academic tutoring; run as "Yang's world", not as the same quantity.
Effects: pre-exam gain per taker (v1 units, PRE_EFF) 0, 0.05, 0.10, 0.15 (v1's range top), 0.30 (Nickow et al. 2024
  experimental meta-analysis), 0.6, 1.0, 1.5 (Yang's implied effect at typical spending). Reported also in zhongkao SD.
Arms (paired, same cohort): ban (base), noban, nopre (pre-exam tutoring effect off), nohome.
Usage: python lit_grid.py WORKERS -> results/lit_grid.csv
"""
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
import final_common as F  # noqa: E402
from rev26_common import quartile_ratios  # noqa: E402
import gz_v61  # noqa: E402

WORLDS = {'lit': (0.381, 0.20), 'yang': (0.678, 0.375)}
EFFECTS = (0.0, 0.05, 0.10, 0.15, 0.30, 0.6, 1.0, 1.5)
WINDOWS = {'pre_share': (0.15, 0.30), 'post_share': (0.20, 0.40), 'R2zk': (0.08, 0.17), 'pre_ratio': (2.5, 6.0)}


def outc(d):
    m = F.metrics(d, 'm')
    r = {k: m['m_' + k] for k in ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk')}
    r['gap'] = 100.0 * (r['rich40'] - r['poor40'])
    r['pre_ratio'] = quartile_ratios(d)['pre_ratio']
    return r


def one(i):
    seed, kw = F.main_setting(i)
    rows = []
    t0 = time.time()
    for w, (before, after) in WORLDS.items():
        for e in EFFECTS:
            k = {**kw, 'PRE_SHARE': before, 'BAN_TARGET': 1.0 - after / before, 'PRE_EFF': e}   # BAN_TARGET = share REMOVED by the ban
            arms = {'ban': k, 'noban': {**k, 'BAN_TARGET': None, 'BAN_RED': 0.0},
                    'nopre': {**k, 'PRE_EFF': 0.0}, 'nohome': {**k, 'HOME': 0.0}}
            for a, kk in arms.items():
                d = gz_v61.run(n=F.N_PUPILS, seed=seed, **kk)
                r = {'draw': i, 'world': w, 'effect': e, 'arm': a, **outc(d)}
                r['eff_nominal_zkSD'] = (0.0 if a == 'nopre' else e) / d['sd_zk0']   # nominal gain per taker in zhongkao SD (before the wealth/ability slope)
                rows.append(r)
    for r in rows:
        r['secs'] = time.time() - t0
    return rows


if __name__ == '__main__':
    ids = sorted(F.kept_ids())
    lim = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    if lim:
        ids = ids[:lim]
    out = HERE / 'results'; out.mkdir(exist_ok=True)
    fn = out / ('lit_grid.csv' if not lim else f'lit_grid_sub{lim}.csv')
    rows = []; t0 = time.time()
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        for k, rr in enumerate(pool.map(one, ids, chunksize=1)):
            rows += rr
            if k % 25 == 0:
                print(k, len(ids), round(time.time() - t0), flush=True)
                pd.DataFrame(rows).to_csv(fn, index=False)
    pd.DataFrame(rows).to_csv(fn, index=False)
    print('DONE', fn.name, round(time.time() - t0), flush=True)
