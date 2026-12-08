"""Phase 3: rerun the legacy checks behind Figure 6 and the 216-campus check on the CURRENT fitted design.

Revision 2.3's paper took these from the principal 1.4 design (1,024 settings, older switches). Here every accepted setting
of draws_fit4.csv (735; the 0.90-screen subset of 708 is flagged) is rerun with the current model and switches
(TUT_STD, BOARD_LINK, ROUTE_STD, DYN_COMP as drawn, via fit_reality_v4.setting). All arms of a setting share its cohort seed.

Arms (n = 40,000 unless noted):
  base                         as drawn (REBAND=True: senior-2 class reassignment with fresh teachers)
  bundled_off                  REBAND=False (no reassignment AND year-1 teachers persist)  -> Figure 6 "bundled" = base - bundled_off
  ra_on / ra_off               REASSIGN_CLASS True/False, TEACHER_PERSIST=False in both     -> Figure 6 "controlled" (= Table 13)
  sty151 / campus151           n = 151,000 (real cohort size): stylized 60+12 schools vs the 216 compiled 2026 campuses
                               (schools_2026.csv: plan, beds, ownership, cutoff order)        -> 216-campus check
Note: with real campuses, boarding follows each school's beds, so BOARD_LINK does not apply in campus151 (as in gz_v5.py).
Institutional inputs keep the fitted draws (the legacy calibrated.py also narrowed ZHIBIAO/QUOTA/etc.; not done here).
Caveats from the independent review: with SCHOOLS, seat supply comes from the compiled plans (ACAD_PLAN, PRIV_FILL=0.8 default)
and the fitted ACAD is ignored, so campus151 - sty151 also changes the number of academic seats; legacy_matched.py adds a
seat-matched stylized arm. The two arms share cohort, talent and zhongkao draws, but not post-gate take-up draws (the campus
branch draws a bed-based boarder flag from rng_post first), which adds noise but no bias. Writes legacy_rerun.csv.

Usage: python3 legacy_rerun.py WORKERS [LIMIT]
"""
import csv, sys, time, traceback
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE.parent.parent / 'guangzhou-revision-1.6-home-input'
sys.path.insert(0, str(SRC))
import gz_v5                                   # noqa: E402
from fit_reality_v4 import setting             # noqa: E402
from sweep_calibrated import metrics           # noqa: E402

_rows = list(csv.DictReader((HERE / 'schools_2026.csv').open(encoding='utf-8')))
SCHOOLS = {k: np.array([float(r[k]) for r in _rows]) for k in ('plan', 'beds', 'cutoff')}
SCHOOLS['private'] = np.array([r['ownership'] == '民办' for r in _rows])
N, N_FULL = 40_000, 151_000


def local_demand(kw):
    return kw['ACAD'] * (1 - kw['QUOTA']) / (1 - kw['NONHUKOU'])


def one(i):
    try:
        p, q, r, s, seed, kw = setting(i)
        out = {'draw': i, 'seed': seed, 'local_demand': local_demand(kw), 'REBAND_drawn': kw.get('REBAND', gz_v5.P['REBAND']), 'error': ''}
        run = lambda n, **mod: gz_v5.run(n=n, seed=seed, **{**kw, **mod})
        out.update(metrics(run(N), 'base'))
        out.update(metrics(run(N, REBAND=False, REASSIGN_CLASS=None, TEACHER_PERSIST=None), 'bundled_off'))
        out.update(metrics(run(N, REBAND=True, REASSIGN_CLASS=None, TEACHER_PERSIST=None), 'bundled_on'))
        out.update(metrics(run(N, REASSIGN_CLASS=True, TEACHER_PERSIST=False), 'ra_on'))
        out.update(metrics(run(N, REASSIGN_CLASS=False, TEACHER_PERSIST=False), 'ra_off'))
        out.update(metrics(run(N_FULL), 'sty151'))
        out.update(metrics(run(N_FULL, SCHOOLS=SCHOOLS), 'campus151'))
        return out
    except Exception:
        return {'draw': i, 'error': traceback.format_exc().replace('\n', ' | ')}


if __name__ == '__main__':
    workers = int(sys.argv[1]); limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
    ids = [int(r['draw']) for r in csv.DictReader((SRC / 'draws_fit4.csv').open()) if r['accepted'] == '1']
    assert len(ids) == 735, f'expected 735 accepted settings, found {len(ids)}'
    ids = ids[:limit] if limit else ids
    print('settings:', len(ids), flush=True)
    t = time.time(); rows = []
    with ProcessPoolExecutor(workers) as pool:
        for j, row in enumerate(pool.map(one, ids, chunksize=2)):
            rows.append(row)
            if row['error']:
                print('ERROR', row['draw'], row['error'][:300], flush=True)
            if j % 50 == 0:
                print(f'{j}/{len(ids)}, {time.time() - t:.0f}s', flush=True)
    good = [r for r in rows if not r['error']]
    fields = list(good[0]) if good else ['draw', 'error']
    name = 'legacy_rerun.csv' if not limit else f'legacy_rerun_first{limit}.csv'
    with (HERE / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, restval=''); w.writeheader(); w.writerows(rows)
    print('finished', len(rows), 'settings,', len(rows) - len(good), 'errors,', round(time.time() - t), 'seconds')
