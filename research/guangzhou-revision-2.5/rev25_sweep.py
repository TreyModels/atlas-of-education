"""Revision 2.5 sweep: all settings in five paired arms on the original cohort seeds.

Usage: python3 rev25_sweep.py START END WORKERS
Writes rev25_results_START_END.csv. Safe to restart: finished draws are skipped.
No screen is applied here; local_demand is saved so any screen can be applied afterwards.
"""
import csv, sys, time, traceback
from concurrent.futures import ProcessPoolExecutor
from rev25_common import HERE, v4, gz_v5, metrics, N_PUPILS, draw_rev25, rev25_arms, accepted, local_demand


def one(i):
    try:
        p, q, r, s, seed, kw = v4.setting(i)
        s27 = draw_rev25(i)
        row = {'draw': i, 'seed': seed, 'local_demand': local_demand(p), 'error': ''}
        for k, v in {**p, **q, **r, **s}.items():
            if k != 'HS_TEACH_SD':
                row['in_' + k] = v
        row.update({'in_' + k: v for k, v in s27.items()})
        for tag, a in rev25_arms(kw, s27).items():
            out = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **a), tag)
            row.update(out)
            row[tag + '_accepted'] = accepted(out, tag)
        return row
    except Exception:
        return {'draw': i, 'error': traceback.format_exc().replace('\n', ' | ')}


if __name__ == '__main__':
    start, end, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    path = HERE / f'rev25_results_{start}_{end}.csv'
    done = set()
    if path.exists():
        with path.open() as f:
            done = {int(r['draw']) for r in csv.DictReader(f)}
    todo = [i for i in range(start, end) if i not in done]
    print('to run:', len(todo), 'already done:', len(done), flush=True)
    t = time.time()
    if done:
        with path.open() as g:
            fields = next(csv.reader(g))
    else:
        first = one(start)
        assert not first['error'], 'first draw failed, cannot build header: ' + first['error'][:500]
        fields = list(first.keys())
    with ProcessPoolExecutor(workers) as pool, path.open('a', newline='') as f:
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
