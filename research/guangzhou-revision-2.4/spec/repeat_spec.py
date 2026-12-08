"""Rerun screened, accepted settings on fresh groups of pupils, all seven spec arms.

Usage: python3 repeat_spec.py WORKERS [K] [N]   (needs spec_results.csv)
Settings: local_demand < 0.90 and accepted in the baseline arm or the spec_full arm.
Cohort seeds are the same extra_seed(i, k) as ../full/repeat_cohorts.py, so baseline and v24 rows match it for equal K, N.
Writes repeat_spec_K{K}_N{N}.csv.
"""
import csv, sys, time
from concurrent.futures import ProcessPoolExecutor
from spec_common import HERE, v4, gz_v5, metrics, N_PUPILS, SCREEN, draw_extras, draw_spec, spec_arms, extra_seed

K, N = 5, N_PUPILS


def _set(k, n):
    global K, N
    K, N = k, n


def one(i):
    p, q, r, s, seed, kw = v4.setting(i)
    v24, new25 = draw_extras(i)
    a = spec_arms(kw, v24, new25, draw_spec(i))
    out = []
    for k in range(1, K + 1):
        sk = extra_seed(i, k)
        row = {'draw': i, 'k': k, 'n': N, 'seed': sk}
        for tag, kwa in a.items():
            row.update(metrics(gz_v5.run(n=N, seed=sk, **kwa), tag))
        out.append(row)
    return out


if __name__ == '__main__':
    workers = int(sys.argv[1])
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    N = int(sys.argv[3]) if len(sys.argv) > 3 else N_PUPILS
    with (HERE / 'spec_results.csv').open() as f:
        ids = [int(r['draw']) for r in csv.DictReader(f)
               if float(r['local_demand']) < SCREEN and (r['baseline_accepted'] == '1' or r['spec_full_accepted'] == '1')]
    print('settings:', len(ids), flush=True)
    t = time.time(); rows = []
    with ProcessPoolExecutor(workers, initializer=_set, initargs=(K, N)) as pool:
        for j, res in enumerate(pool.map(one, ids, chunksize=2)):
            rows.extend(res)
            if j % 50 == 0:
                print(f'{j}/{len(ids)} settings, {time.time() - t:.0f}s', flush=True)
    with (HERE / f'repeat_spec_K{K}_N{N}.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print('finished', len(ids), 'settings in', round(time.time() - t), 'seconds')
