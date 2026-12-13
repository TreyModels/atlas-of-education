"""v2 calibration sweep: all 20,480 settings of the frozen design on their original cohort seeds.

Per setting: base run (post-Double-Reduction regime as drawn) and noban run (BAN_RED=0) under gz_v6 with the
setting's drawn HOME_WSHARE and BOARD_SEL; plus 'v1s', the same setting with the v2 switches at their frozen
values (paired structural comparison). Usage: python3 sweep_v2.py WORKERS
"""
import csv
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor

import v2_common as V
from v2_common import C, metrics, local_demand, quartile_ratios


def one(i):
    try:
        p, q, r, s, seed, kw = V.setting(i)
        row = {'draw': i, 'seed': seed, 'local_demand': local_demand(p), 'error': '',
               'in_HOME_WSHARE': kw['HOME_WSHARE'], 'in_BOARD_SEL': kw['BOARD_SEL']}
        for k, v in {**p, **q, **r, **s}.items():
            if k != 'HS_TEACH_SD':
                row['in_' + k] = v
        row['in_PRE_SLOPE'] = kw['PRE_SLOPE']
        db = V.run(seed, **kw)
        row.update(metrics(db, 'base'))
        row.update({f'base_{k}': v for k, v in quartile_ratios(db).items()})
        m = C.moments(db)
        row['m_postban_any'] = m['any_stage']; row['m_postban_gap40_any'] = m['gap40_any']
        row['m_adm_sens_local'] = m['adm_sens_local']
        row['board_prev'] = float(db['boarder_hs'].mean())
        row['beta_obs'], row['gain_true'] = V.shortfall(db, kw)
        mn = C.moments(V.run(seed, **{**kw, 'BAN_RED': 0.0}))
        row['m_noban_any'] = mn['any_stage']; row['m_noban_gap40'] = mn['gap40_any']
        mv1 = metrics(V.run(seed, **{**kw, 'HOME_WSHARE': 1.0, 'BOARD_SEL': 0.0}), 'v1s')
        for k in ('T', 'S', 'Sstar', 'rich40', 'poor40', 'R2zk'):
            row['v1s_' + k] = mv1['v1s_' + k]
        row['acc_A'] = int(V.accept_A(row)); row['acc_B'] = int(V.accept_B(row))
        return row
    except Exception:
        return {'draw': i, 'error': traceback.format_exc().replace('\n', ' | ')}


if __name__ == '__main__':
    workers = int(sys.argv[1])
    path = V.OUT / 'v2_sweep_0_20480.csv'
    done = set()
    if path.exists():
        done = {int(r['draw']) for r in csv.DictReader(path.open())}
    todo = [i for i in range(20480) if i not in done]
    print('to run:', len(todo), 'done:', len(done), flush=True)
    t = time.time()
    if done:
        fields = next(csv.reader(path.open()))
    else:
        first = one(0); assert not first['error'], first['error'][:800]
        fields = list(first.keys())
    with ProcessPoolExecutor(workers) as pool, path.open('a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, restval='', extrasaction='ignore')
        if not done:
            w.writeheader()
        for j, row in enumerate(pool.map(one, todo, chunksize=32)):
            w.writerow(row)
            if row.get('error'):
                print('ERROR', row['draw'], row['error'][:300], flush=True)
            if j % 1000 == 0:
                f.flush(); print(f'{j}/{len(todo)} {time.time() - t:.0f}s', flush=True)
    print('finished', len(todo), 'in', round(time.time() - t), 's', flush=True)
