"""Revision 2.4 final, part C: places with the art and Hong Kong routes switched off.

Paired on the 342 kept settings and the same cohort seed as the main design. New file only: it reuses
final_common (kept_ids, main_setting) and the final_arms KEEP metrics, and does not edit any existing file.

Usage: python3 final_noroutes.py WORKERS. Writes final_noroutes.csv (one row per setting).
"""
import csv
import sys
import time
from concurrent.futures import ProcessPoolExecutor

from final_common import HERE, gz_v5, metrics, N_PUPILS, kept_ids, main_setting

KEEP = ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk')
MOD = {'ART_BONUS': 0.0, 'HK_BONUS': 0.0}


def one(i):
    seed, kw = main_setting(i)
    d = gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, **MOD})
    m = metrics(d, 'noroutes')
    return {'draw': i, **{f'noroutes_{k}': m[f'noroutes_{k}'] for k in KEEP}}


if __name__ == '__main__':
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    ids = sorted(kept_ids())
    t = time.time()
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(one, ids, chunksize=8))
    with (HERE / 'final_noroutes.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print('finished', len(rows), 'settings in', round(time.time() - t), 's')
    print('wrote final_noroutes.csv')
