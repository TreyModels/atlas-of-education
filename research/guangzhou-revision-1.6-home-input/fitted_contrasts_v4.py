"""Boarding contrast and mechanism switch-offs on the accepted settings of draws_fit4.csv.

For each accepted setting (same cohort seed, other inputs as drawn, including NH_TALENT=False, TUT_STD=True,
DECAY_HOME and TUT_TAL_SLOPE), runs:
  base      the setting as drawn
  boarding  HOME_HS=1, BOARD_HOME=0   (continuing home input, boarders cut off from it)
  allday    HOME_HS=1, BOARD_SHARE=0  (continuing home input, everyone a day pupil)
  nohome    HOME=0          nozone  TEACH_ZONE=0          nopre  PRE_EFF=0
and records poor40, rich40 (floor10 groups) and S. Writes fitted_contrasts_v4.csv.
"""
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import gz_v5, sweep
from fit_reality_v4 import setting as setting4

ROOT = Path(__file__).resolve().parent
ARMS = {'base': {}, 'boarding': dict(HOME_HS=1.0, BOARD_HOME=0.0), 'allday': dict(HOME_HS=1.0, BOARD_SHARE=0.0),
        'nohome': dict(HOME=0.0), 'nozone': dict(TEACH_ZONE=0.0), 'nopre': dict(PRE_EFF=0.0)}


def one(i):
    p, q, r, s, seed, kw = setting4(i)
    out = dict(draw=i)
    for tag, mod in ARMS.items():
        d = gz_v5.run(n=sweep.N, seed=seed, **{**kw, **mod}); f = sweep.floor_rates(d)
        out.update({f'{tag}_poor40': f['floor10_poor40'], f'{tag}_rich40': f['floor10_rich40'],
                    f'{tag}_S': sweep.rates(d, d['uni'], 'zk'), f'{tag}_post': float((d['term'] | d['hol'])[d['acad']].mean())})
    return out


if __name__ == '__main__':
    acc = [int(r['draw']) for r in csv.DictReader((ROOT / 'draws_fit4.csv').open()) if r['accepted'] == '1']
    with ProcessPoolExecutor(4) as pool, (ROOT / 'fitted_contrasts_v4.csv').open('w', newline='') as fh:
        for j, r in enumerate(pool.map(one, acc, chunksize=8)):
            if j == 0:
                w = csv.DictWriter(fh, fieldnames=r); w.writeheader()
            w.writerow(r)
    print('done', len(acc))
