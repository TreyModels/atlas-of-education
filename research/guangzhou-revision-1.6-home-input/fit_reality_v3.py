"""Revision 2.2: fit_reality_v2.py rerun with tutoring effects in SD units of the exam score (TUT_STD=True).

Identical to fit_reality_v2.py (SEED 1122026, same 20,480 settings and cohort seeds, same ranges, NH_TALENT=False,
HOME_FADE_RATIO, TUT_TAL_SLOPE, same three acceptance targets on the fit arm) except that PRE_EFF is scaled by the SD of the
zhongkao score zk and POST_EFF/FT_EFF by the SD of the gaokao score gk among academic pupils, both measured with
all tutoring effects removed from the same cohort. An effect of 0.1 therefore means 0.1 SD of the relevant exam.
Arms per setting (same cohort seed): fit, same (DECAY_HOME = DECAY), notut (PRE_EFF = POST_EFF = 0).
Writes draws_fit3.csv (also sd_zk0 and sd_gk0, the scaling SDs of the fit arm).
"""
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import gz_v5, sweep
from sweep_calibrated import metrics
from fit_reality_v2 import setting, SEED, DRAWS, RANGES, NEW2, TARGETS  # same draws as v2

ROOT = Path(__file__).resolve().parent


def simulate(i):
    p, q, r, seed, kw = setting(i)
    kw = {**kw, 'TUT_STD': True}
    out = dict(draw=i, seed=seed, **p, **q, **r, DECAY_HOME=kw['DECAY_HOME'])
    d = gz_v5.run(n=sweep.N, seed=seed, **kw)
    out.update(metrics(d, 'fit')); out['sd_zk0'] = d['sd_zk0']; out['sd_gk0'] = d['sd_gk0']
    out.update(metrics(gz_v5.run(n=sweep.N, seed=seed, **{**kw, 'DECAY_HOME': p['DECAY']}), 'same'))
    out.update(metrics(gz_v5.run(n=sweep.N, seed=seed, **{**kw, 'PRE_EFF': 0.0, 'POST_EFF': 0.0}), 'notut'))
    out['accepted'] = int(all(lo <= out['fit_' + k] <= hi for k, (lo, hi) in TARGETS.items()))
    return out


if __name__ == '__main__':
    with ProcessPoolExecutor(4) as pool, (ROOT / 'draws_fit3.csv').open('w', newline='') as fh:
        for j, r in enumerate(pool.map(simulate, range(DRAWS), chunksize=16)):
            if j == 0:
                w = csv.DictWriter(fh, fieldnames=r); w.writeheader()
            w.writerow(r)
    print('done')
