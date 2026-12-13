"""Unified final run, part 3: Guangzhou's 216 real campuses vs the stylised schools, at equal academic seat supply.

Same method as guangzhou-revision-2.4/phase3/legacy_matched.py, on the 342 kept settings with main-model inputs.
With real campuses, public seats come from the compiled 2026 plans and any family able to pay may take a private place
(PRIV_FILL); the stylised arm's ACAD is adjusted until its realised academic share matches within 0.002.
Usage: python3 final_campus.py WORKERS. Writes final_campus.csv.
"""
import csv, sys, time, traceback
from concurrent.futures import ProcessPoolExecutor
from final_common import HERE, R, gz_v5, metrics, kept_ids, main_setting

sys.path.insert(0, str(R / 'guangzhou-revision-2.4' / 'phase3'))
from legacy_rerun import SCHOOLS, N_FULL  # noqa: E402

KEEP = ('S', 'Sstar', 'T', 'poor40', 'rich40')


def one(i):
    try:
        seed, kw = main_setting(i)
        camp = gz_v5.run(n=N_FULL, seed=seed, **kw, SCHOOLS=SCHOOLS)
        share = float(camp['acad'].mean())
        out = {'draw': i, 'acad_share_campus': share, 'error': ''}
        m = metrics(camp, 'campus'); out.update({f'campus_{k}': m[f'campus_{k}'] for k in KEEP})
        a = share
        for it in range(4):
            sty = gz_v5.run(n=N_FULL, seed=seed, **{**kw, 'ACAD': a})
            diff = float(sty['acad'].mean()) - share
            if abs(diff) < 0.002:
                break
            a -= diff
        out.update({'matched_within_0.002': int(abs(diff) < 0.002), 'acad_share_sty': float(sty['acad'].mean())})
        m = metrics(sty, 'sty'); out.update({f'sty_{k}': m[f'sty_{k}'] for k in KEEP})
        return out
    except Exception:
        return {'draw': i, 'error': traceback.format_exc().replace('\n', ' | ')}


if __name__ == '__main__':
    workers = int(sys.argv[1]); t = time.time()
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(one, sorted(kept_ids()), chunksize=2))
    good = [r for r in rows if not r['error']]
    with (HERE / 'final_campus.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(good[0]), restval=''); w.writeheader(); w.writerows(rows)
    print('finished', len(rows), 'settings,', len(rows) - len(good), 'errors,', round(time.time() - t), 's')
