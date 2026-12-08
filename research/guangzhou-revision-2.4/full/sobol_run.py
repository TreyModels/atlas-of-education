"""Big server, part 4: run the importance-ranking design.

Usage: python3 sobol_run.py N_BASE START END WORKERS
Total runs = N_BASE x 44. Writes sobol_N{N_BASE}_{START}_{END}.csv; safe to restart (finished runs are skipped).
"""
import csv, sys, time, traceback
from concurrent.futures import ProcessPoolExecutor
from common import HERE, gz_v5, metrics, N_PUPILS
import sobol_design as sd

N_BASE = None
_A = _B = None


def _init(n):
    global N_BASE, _A, _B
    N_BASE = n; _A, _B = sd.matrices(n)


def one(j):
    block, b = divmod(j, N_BASE)
    if block == 0:
        x = _A[b]
    elif block == 1:
        x = _B[b]
    else:
        x = _A[b].copy(); x[block - 2] = _B[b, block - 2]
    try:
        out = metrics(gz_v5.run(n=N_PUPILS, seed=sd.COHORT_SEED, **sd.to_kw(x)), 'y')
        return {'run': j, 'error': '', **{k[2:]: v for k, v in out.items()}}
    except Exception:
        return {'run': j, 'error': traceback.format_exc().replace('\n', ' | ')}


if __name__ == '__main__':
    n_base, start, end, workers = map(int, sys.argv[1:5])
    assert end <= n_base * (sd.D + 2)
    path = HERE / f'sobol_N{n_base}_{start}_{end}.csv'
    done = set()
    if path.exists():
        with path.open() as f:
            done = {int(r['run']) for r in csv.DictReader(f)}
    todo = [j for j in range(start, end) if j not in done]
    _init(n_base)
    fields = list(one(start).keys())
    t = time.time()
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(n_base,)) as pool, path.open('a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, restval='')
        if not done:
            w.writeheader()
        for i, r in enumerate(pool.map(one, todo, chunksize=16)):
            w.writerow(r)
            if r['error']:
                print('ERROR in run', r['run'], r['error'][:300], flush=True)
            if i % 2000 == 0:
                f.flush(); print(f'{i}/{len(todo)} runs, {time.time() - t:.0f}s', flush=True)
    print('finished', len(todo), 'runs in', round(time.time() - t), 'seconds')
