"""Task B: rerun accepted settings on five fresh groups of pupils (baseline, v24 and full arms).

Usage: python3 repeat_cohorts.py WORKERS [K] [N]   (needs full_results.csv)
K = number of fresh groups of pupils (default 5), N = pupils per group (default 40,000).
Defaults write repeat_results.csv; anything else writes repeat_results_K{K}_N{N}.csv.
Settings used: local_demand < 0.90 and accepted in the baseline arm or in the full arm.
"""
import csv, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from common import HERE, v4, gz_v5, metrics, N_PUPILS, SCREEN, draw_extras, arms, extra_seed

K = 5
N = N_PUPILS


def one(i):
    p, q, r, s, seed, kw = v4.setting(i)
    v24, new = draw_extras(i)
    a = arms(kw, v24, new)
    out = []
    for k in range(1, K + 1):
        sk = extra_seed(i, k)
        row = {'draw': i, 'k': k, 'n': N, 'seed': sk}
        for tag in ('baseline', 'v24', 'full'):
            row.update(metrics(gz_v5.run(n=N, seed=sk, **a[tag]), tag))
        out.append(row)
    return out


def _set(k, n):
    global K, N
    K, N = k, n


if __name__ == '__main__':
    workers = int(sys.argv[1])
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    N = int(sys.argv[3]) if len(sys.argv) > 3 else N_PUPILS
    name = 'repeat_results.csv' if (K, N) == (5, N_PUPILS) else f'repeat_results_K{K}_N{N}.csv'
    with (HERE / 'full_results.csv').open() as f:
        ids = [int(r['draw']) for r in csv.DictReader(f)
               if float(r['local_demand']) < SCREEN and (r['baseline_accepted'] == '1' or r['full_accepted'] == '1')]
    print('settings:', len(ids), flush=True)
    t = time.time(); rows = []
    with ProcessPoolExecutor(workers, initializer=_set, initargs=(K, N)) as pool:
        for j, res in enumerate(pool.map(one, ids, chunksize=2)):
            rows.extend(res)
            if j % 50 == 0:
                print(f'{j}/{len(ids)} settings, {time.time() - t:.0f}s', flush=True)
    with (HERE / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print('finished in', round(time.time() - t), 'seconds')
