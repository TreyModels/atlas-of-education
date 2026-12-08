"""Task A: run all 20,480 settings in six paired arms on the original cohort seeds.

Usage: python3 full_sweep.py START END WORKERS [PREFIX]
Writes PREFIX_START_END.csv (PREFIX defaults to full_results; the big-server sweep uses big_results).
Any draw number works: draws beyond 20,479 are fresh settings from the same ranges. Safe to restart: draws already in the file are skipped.
No admission screen is applied here; local_demand is saved so any screen can be applied afterwards.
"""
import csv, sys, time, traceback
from concurrent.futures import ProcessPoolExecutor
from common import HERE, v4, gz_v5, metrics, N_PUPILS, draw_extras, arms, accepted, local_demand


def one(i):
    try:
        p, q, r, s, seed, kw = v4.setting(i)
        v24, new = draw_extras(i)
        row = {'draw': i, 'seed': seed, 'local_demand': local_demand(p), 'error': ''}
        for k, v in {**p, **q, **r, **s}.items():
            if k != 'HS_TEACH_SD':
                row['in_' + k] = v
        row.update({'in_N_WEIGHT': v24['N_WEIGHT'], 'in_POST_EFF_24': v24['POST_EFF']})
        row.update({'in_' + k: v for k, v in new.items()})
        for tag, a in arms(kw, v24, new).items():
            out = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **a), tag)
            row.update(out)
            row[tag + '_accepted'] = accepted(out, tag)
        return row
    except Exception:
        return {'draw': i, 'error': traceback.format_exc().replace('\n', ' | ')}


if __name__ == '__main__':
    start, end, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    prefix = sys.argv[4] if len(sys.argv) > 4 else 'full_results'
    path = HERE / f'{prefix}_{start}_{end}.csv'
    done = set()
    if path.exists():
        with path.open() as f:
            done = {int(r['draw']) for r in csv.DictReader(f)}
    todo = [i for i in range(start, end) if i not in done]
    print('to run:', len(todo), 'already done:', len(done), flush=True)
    t = time.time()
    fields = list(one(start).keys()) if not done else None
    with ProcessPoolExecutor(workers) as pool, path.open('a', newline='') as f:
        if fields is None:
            with path.open() as g:
                fields = next(csv.reader(g))
        w = csv.DictWriter(f, fieldnames=fields, restval='')
        if not done:
            w.writeheader()
        for j, row in enumerate(pool.map(one, todo, chunksize=8)):
            w.writerow(row)
            if row['error']:
                print('ERROR in draw', row['draw'], row['error'][:300], flush=True)
            if j % 500 == 0:
                f.flush(); print(f'{j}/{len(todo)} done, {time.time() - t:.0f}s', flush=True)
    print('finished', len(todo), 'draws in', round(time.time() - t), 'seconds')
