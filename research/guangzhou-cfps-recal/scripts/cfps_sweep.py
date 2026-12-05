"""Experimental CFPS recalibration sweep: 20,480 settings on the original cohort seeds, two runs each.

  base   the experimental model (post-Double-Reduction regime as drawn)
  noban  the same setting with BAN_RED = 0 (pre-Double-Reduction counterfactual)

Every setting's other 39 inputs are exactly the frozen ones (same SeedSequence streams); only PRE_SHARE,
BAN_RED and PRE_SLOPE are drawn from the experimental ranges.

Usage: python3 cfps_sweep.py START END WORKERS   (restartable; writes cfps_results_START_END.csv)
"""
import csv
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor

import cfps_common as C
from cfps_common import gz_v5, metrics, N_PUPILS, local_demand, quartile_ratios, draw_rev25  # noqa: F401

FIELDS = None


def one(i):
    C.set_ranges('cfps')
    try:
        p, q, r, s, seed, kw = C.setting(i)
        row = {'draw': i, 'seed': seed, 'local_demand': local_demand(p), 'error': ''}
        for k, v in {**p, **q, **r, **s, **draw_rev25(i)}.items():
            if k != 'HS_TEACH_SD':
                row['in_' + k] = v
        row['in_PRE_SLOPE'] = kw['PRE_SLOPE']
        db = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
        mb = metrics(db, 'base')
        row.update(mb)
        row.update({f'base_{k}': v for k, v in quartile_ratios(db).items()})
        m = C.moments(db)
        row['m_postban_any'] = m['any_stage']
        row['m_postban_gap40_any'] = m['gap40_any']
        row['m_adm_sens_local'] = m['adm_sens_local']
        dn = gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, 'BAN_RED': 0.0})
        mn = C.moments(dn)
        row['m_noban_any'] = mn['any_stage']
        row['m_noban_gap40'] = mn['gap40_any']
        row['acc_A'] = int(C.accept_A(row))
        row['acc_B'] = int(C.accept_B(row))
        return row
    except Exception:
        return {'draw': i, 'error': traceback.format_exc().replace('\n', ' | ')}


if __name__ == '__main__':
    start, end, workers = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    C.set_ranges('cfps')
    path = C.HERE / f'cfps_results_{start}_{end}.csv'
    done = set()
    if path.exists():
        done = {int(r['draw']) for r in csv.DictReader(path.open())}
    todo = [i for i in range(start, end) if i not in done]
    print('to run:', len(todo), 'already done:', len(done), flush=True)
    t = time.time()
    if done:
        fields = next(csv.reader(path.open()))
    else:
        first = one(start)
        assert not first['error'], first['error'][:500]
        fields = list(first.keys())
    with ProcessPoolExecutor(workers) as pool, path.open('a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, restval='')
        if not done:
            w.writeheader()
        for j, row in enumerate(pool.map(one, todo, chunksize=16)):
            w.writerow(row)
            if row.get('error'):
                print('ERROR', row['draw'], row['error'][:300], flush=True)
            if j % 2000 == 0:
                f.flush()
                print(f'{j}/{len(todo)} {time.time() - t:.0f}s', flush=True)
    print('finished', len(todo), 'in', round(time.time() - t), 's', flush=True)
