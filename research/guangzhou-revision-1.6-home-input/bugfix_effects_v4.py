"""Revision 2.3: effect of each model fix and of dynamic complementarity on the accepted settings of draws_fit4.csv (paired, same cohort seed).

Arms: base (as drawn); nolink BOARD_LINK=False; noroute ROUTE_STD=False; dyn0 DYN_COMP=0; grow05 GROW=0.5;
and the boarding contrast (HOME_HS=1 with BOARD_HOME=0 vs BOARD_SHARE=0) with BOARD_LINK False ('nl_boarding', 'nl_allday') for comparison with
fitted_contrasts_v4.csv. Records S, S*, poor40, rich40, take-up and the art/HK share of university places. Writes bugfix_effects_v4.csv.
"""
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import gz_v5, sweep
from sweep_calibrated import metrics
from fit_reality_v4 import setting as setting4

ROOT = Path(__file__).resolve().parent
ARMS = {'base': {}, 'nolink': dict(BOARD_LINK=False), 'noroute': dict(ROUTE_STD=False), 'dyn0': dict(DYN_COMP=0.0),
        'nl_boarding': dict(BOARD_LINK=False, HOME_HS=1.0, BOARD_HOME=0.0), 'nl_allday': dict(BOARD_LINK=False, HOME_HS=1.0, BOARD_SHARE=0.0)}


def one(i):
    p, q, r, s, seed, kw = setting4(i)
    out = dict(draw=i)
    for tag, mod in ARMS.items():
        d = gz_v5.run(n=sweep.N, seed=seed, **{**kw, **mod})
        out.update(metrics(d, tag))
        out[f'{tag}_routeshare'] = float((d['uni'] & (d['art'] | d['hkr'])).sum() / d['uni'].sum())
        out[f'{tag}_routeeff'] = float(d['p']['ART_BONUS'] * (d['sd_gk0'] if d['p']['ROUTE_STD'] else 1))
        out[f'{tag}_term'] = float(d['term'][d['acad']].mean())
    return out


if __name__ == '__main__':
    acc = [int(r['draw']) for r in csv.DictReader((ROOT / 'draws_fit4.csv').open()) if r['accepted'] == '1']
    with ProcessPoolExecutor(4) as pool, (ROOT / 'bugfix_effects_v4.csv').open('w', newline='') as fh:
        for j, r in enumerate(pool.map(one, acc, chunksize=8)):
            if j == 0:
                w = csv.DictWriter(fh, fieldnames=r); w.writeheader()
            w.writerow(r)
    print('done', len(acc))
