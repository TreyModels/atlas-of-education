"""Unified final run, part 1: all paired arms and the observational-regression check on the 342 kept settings.

Gate: the base arm must reproduce the saved 2.6 metrics for every setting (S, S*, T, poor40, rich40 to 1e-12).
Usage: python3 final_arms.py WORKERS. Writes final_arms.csv and final_gate.txt.
"""
import csv, math, sys, time
from concurrent.futures import ProcessPoolExecutor
from final_common import HERE, R, gz_v5, metrics, N_PUPILS, kept_rows, main_setting, arms, extension_values

sys.path.insert(0, str(R / 'guangzhou-revision-1.6-home-input'))
from naive_vs_true import estimate  # noqa: E402  (regressions observational studies use; module patches nothing in gz_v5)

KEEP = ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk')


def one(i):
    seed, kw = main_setting(i)
    row = {'draw': i, **{'ext_' + k: v for k, v in extension_values(i).items()}}
    for tag, mod in arms(i).items():
        a = {**kw, **mod}
        d = gz_v5.run(n=N_PUPILS, seed=seed, **a)
        m = metrics(d, tag)
        row.update({f'{tag}_{k}': m[f'{tag}_{k}'] for k in KEEP})
        if tag == 'base':
            row.update({'naive_' + k: v for k, v in estimate(d, a).items()})
    return row


def same(a, b):
    a, b = float(a), float(b)
    return (math.isnan(a) and math.isnan(b)) or abs(a - b) <= 1e-12


if __name__ == '__main__':
    workers = int(sys.argv[1])
    ref = {int(r['draw']): r for r in kept_rows()}
    t = time.time()
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(one, sorted(ref), chunksize=4))
    bad = [r['draw'] for r in rows if not all(same(r[f'base_{m}'], ref[r['draw']][f'rev26_{m}']) for m in ('S', 'Sstar', 'T', 'poor40', 'rich40'))]
    msg = f'base arm reproduces saved 2.6 metrics: {len(rows) - len(bad)}/{len(rows)} ' + ('PASS' if not bad else f'FAIL {bad[:10]}')
    (HERE / 'final_gate.txt').write_text(msg + '\n'); print(msg)
    with (HERE / 'final_arms.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print('finished', len(rows), 'settings in', round(time.time() - t), 's')
