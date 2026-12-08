"""Revision 2.6 sweep. Usage: python3 rev26_sweep.py START END WORKERS. Restartable. Writes rev26_results_START_END.csv."""
import csv, sys, time, traceback
from concurrent.futures import ProcessPoolExecutor
from rev26_common import HERE, v4, gz_v5, metrics, N_PUPILS, local_demand, accepted, arms26, draw_rev25, draw_rev26, quartile_ratios, GRAD_TARGET


def one(i):
    try:
        p, q, r, s, seed, kw = v4.setting(i)
        row = {'draw': i, 'seed': seed, 'local_demand': local_demand(p), 'error': ''}
        for k, v in {**p, **q, **r, **s, **draw_rev25(i), **draw_rev26(i)}.items():
            if k != 'HS_TEACH_SD':
                row['in_' + k] = v
        for tag, a in arms26(kw, i).items():
            d = gz_v5.run(n=N_PUPILS, seed=seed, **a)
            out = metrics(d, tag)
            row.update(out)
            row.update({f'{tag}_{k}': v for k, v in quartile_ratios(d).items()})
            row[tag + '_accepted'] = accepted(out, tag)
            row[tag + '_accepted4'] = int(row[tag + '_accepted'] and GRAD_TARGET[0] <= row[f'{tag}_pre_ratio'] <= GRAD_TARGET[1])
        return row
    except Exception:
        return {'draw': i, 'error': traceback.format_exc().replace('\n', ' | ')}


if __name__ == '__main__':
    start, end, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    path = HERE / f'rev26_results_{start}_{end}.csv'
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
        first = one(start); assert not first['error'], first['error'][:500]; fields = list(first)
    with ProcessPoolExecutor(workers) as pool, path.open('a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, restval='')
        if not done:
            w.writeheader()
        for j, row in enumerate(pool.map(one, todo, chunksize=16)):
            w.writerow(row)
            if row['error']:
                print('ERROR', row['draw'], row['error'][:300], flush=True)
            if j % 1000 == 0:
                f.flush(); print(f'{j}/{len(todo)} {time.time() - t:.0f}s', flush=True)
    print('finished', len(todo), 'in', round(time.time() - t), 's')
