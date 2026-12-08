"""Phase 3 add-on (from the independent review): a stylized arm with seat supply matched to the campus arm.

With real campuses (SCHOOLS), gz_v5 sets public seats from the compiled plans (ACAD_PLAN, PRIV_FILL) and ignores the fitted ACAD,
so campus151 - sty151 bundles school structure with a change in the number of academic seats. For each setting this script
reruns campus151, reads its realized academic share (public + private), and runs the stylized structure with ACAD adjusted
until its realized academic share matches within 0.002 (sty151_matched).
campus151 - sty151_matched then isolates school structure (plans, cutoff order, beds) at equal academic seat supply.
Same 735 settings and cohort seeds as legacy_rerun.py. Writes legacy_matched.csv.
Usage: python3 legacy_matched.py WORKERS [LIMIT]
"""
import csv, sys, time, traceback
from concurrent.futures import ProcessPoolExecutor
from legacy_rerun import HERE, SRC, SCHOOLS, N_FULL, gz_v5, setting, metrics, local_demand


def one(i):
    try:
        p, q, r, s, seed, kw = setting(i)
        camp = gz_v5.run(n=N_FULL, seed=seed, **kw, SCHOOLS=SCHOOLS)
        share = float(camp['acad'].mean())
        out = {'draw': i, 'seed': seed, 'local_demand': local_demand(kw), 'ACAD_fitted': kw['ACAD'], 'acad_share_campus': share, 'error': ''}
        out.update(metrics(camp, 'campus151'))
        # Academic track = public | private in both structures, so set ACAD (public seats) by fixed-point steps until the
        # stylized REALIZED academic share is within 0.002 of the campus share (at most 4 runs).
        a = share
        for it in range(4):
            sty = gz_v5.run(n=N_FULL, seed=seed, **{**kw, 'ACAD': a})
            diff = float(sty['acad'].mean()) - share
            if abs(diff) < 0.002:
                break
            a -= diff
        out.update({'ACAD_matched': a, 'match_iterations': it + 1, 'acad_share_sty_matched': float(sty['acad'].mean()),
                    'matched_within_0.002': int(abs(diff) < 0.002)})
        out.update(metrics(sty, 'sty151_matched'))
        return out
    except Exception:
        return {'draw': i, 'error': traceback.format_exc().replace('\n', ' | ')}


if __name__ == '__main__':
    workers = int(sys.argv[1]); limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
    ids = [int(r['draw']) for r in csv.DictReader((SRC / 'draws_fit4.csv').open()) if r['accepted'] == '1']
    assert len(ids) == 735
    ids = ids[:limit] if limit else ids
    t = time.time()
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(one, ids, chunksize=2))
    good = [r for r in rows if not r['error']]
    name = 'legacy_matched.csv' if not limit else f'legacy_matched_first{limit}.csv'
    with (HERE / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(good[0]) if good else ['draw', 'error'], restval=''); w.writeheader(); w.writerows(rows)
    print('finished', len(rows), 'settings,', len(rows) - len(good), 'errors,', round(time.time() - t), 'seconds')
