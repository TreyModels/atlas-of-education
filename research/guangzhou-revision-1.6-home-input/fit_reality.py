"""Fit to observed targets by rejection (approximate Bayesian computation).

Draws 4,096 new settings: the published 32-input ranges (tutoring effects as in Revision 1.4,
0-0.15 SD pre-gate and 0-0.1 SD per post-gate episode, spanning Chinese null estimates to Korean
estimates), except HOL_SHARE, widened downward to 0.05-0.6 so senior-high take-up can reach survey
levels; plus continuing family input (HOME_HS 0-1, BOARD_HOME 0-0.5). Each setting also runs a
paired arm with tutoring effects set to zero. A setting is accepted if all three targets hold:
  pre-gate tutoring share of cohort 15-30%   (post-2021: Liu et al. 2024 Guangzhou 19.75%; CIEFR 2025 20.1%)
  post-gate share of academic pupils 20-40%  (Wei 2024 first-tier senior high 39.6%, pre-policy, as ceiling)
  wealth share of zhongkao variance 8-17%    (PISA 2018 B-S-J-Z: ESCS explains 12.6% of reading variance)
Writes draws_fit.csv and summary_fit.json.
"""
import csv, json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import gz_v5, sweep
from sweep_home import NEW
from sweep_calibrated import metrics

ROOT = Path(__file__).resolve().parent
SEED, DRAWS = 30112026, 4096
RANGES = {**sweep.RANGES, 'HOL_SHARE': [0.05, 0.6]}
TARGETS = {'pre_share': (0.15, 0.30), 'post_share': (0.20, 0.40), 'R2zk': (0.08, 0.17)}


def simulate(i):
    design, cohort = np.random.SeedSequence([SEED, i]).spawn(2)
    rng = np.random.default_rng(design)
    p = {k: rng.uniform(*b) for k, b in RANGES.items()}
    p['HS_TEACH_SD'] = p['TEACH_SD']
    q = {k: rng.uniform(*b) for k, b in NEW.items()}
    seed = int(cohort.generate_state(1)[0])
    out = dict(draw=i, seed=seed, **p, **q)
    out.update(metrics(gz_v5.run(n=sweep.N, seed=seed, **p, **q), 'fit'))
    out.update(metrics(gz_v5.run(n=sweep.N, seed=seed, **{**p, 'PRE_EFF': 0.0, 'POST_EFF': 0.0}, **q), 'notut'))
    out['accepted'] = int(all(lo <= out['fit_' + k] <= hi for k, (lo, hi) in TARGETS.items()))
    return out


if __name__ == '__main__':
    with ProcessPoolExecutor(4) as pool, (ROOT / 'draws_fit.csv').open('w', newline='') as fh:
        for j, r in enumerate(pool.map(simulate, range(DRAWS), chunksize=16)):
            if j == 0:
                w = csv.DictWriter(fh, fieldnames=r); w.writeheader()
            w.writerow(r)
    print('done')
