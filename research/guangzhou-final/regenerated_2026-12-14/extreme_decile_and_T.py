"""Regenerate two unarchived results on the 342 kept settings (14 Dec 2026, run on the MacBook).

1. 2026c Section 5: paired change in the extreme-decile placement gap (rich10 - poor10, able pupils in the
   top tenth) when tutoring effects are removed (notut) and when the home advantage is removed (nohome).
   The paper reports 2.8 and 23.9 points.
2. 2026a Table 3 note: median equal-ability ratio T under each Table F9a single-assumption intervention.
   The paper reports a range of 1.59 to 1.78 (baseline 1.72).

Design: final_common.main_setting / arms (the frozen design behind final_arms.csv), same cohort seed per arm.
Gate: the base arm must reproduce final_arms.csv base_{T,S,Sstar,poor40,rich40} to 1e-12 in every setting, and
the notut/nohome arms must reproduce their final_arms.csv poor40/rich40/T, before anything is written.
Usage: OPENBLAS_NUM_THREADS=1 python3 extreme_decile_and_T.py WORKERS
"""
import csv, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
GF = HERE.parent
sys.path.insert(0, str(GF))
sys.path.insert(0, str(GF.parent / 'guangzhou-revision-1.6-home-input'))
from final_common import gz_v5, N_PUPILS, main_setting, arms, kept_ids  # noqa: E402
from sweep_calibrated import metrics  # noqa: E402

F9A = {'rho0': dict(RHO_DEMAND=0), 'insure0': dict(INSURE=0), 'seg03': dict(SEG=.3), 'seg09': dict(SEG=.9),
       'talwealth0': dict(TAL_WEALTH=0), 'noise025': dict(NOISE=.25), 'noise050': dict(NOISE=.50),
       'bonuses0': dict(ART_BONUS=0, HK_BONUS=0)}
KEYS = ('T', 'S', 'Sstar', 'poor40', 'rich40', 'poor10', 'rich10')


def one(i):
    seed, kw = main_setting(i)
    a = arms(i)
    row = {'draw': i}
    for tag, mod in [('base', a['base']), ('notut', a['notut']), ('nohome', a['nohome'])] + list(F9A.items()):
        m = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, **mod}), tag)
        row.update({f'{tag}_{k}': m[f'{tag}_{k}'] for k in KEYS})
    return row


if __name__ == '__main__':
    ref = {int(r['draw']): r for r in csv.DictReader((GF / 'final_arms.csv').open())}
    ids = kept_ids()
    assert sorted(ids) == sorted(ref), 'kept settings differ from final_arms.csv'
    t = time.time()
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        rows = list(pool.map(one, sorted(ids), chunksize=4))
    bad = []
    for r in rows:
        f = ref[r['draw']]
        for tag, ks in [('base', ('T', 'S', 'Sstar', 'poor40', 'rich40')), ('notut', ('T', 'poor40', 'rich40')), ('nohome', ('T', 'poor40', 'rich40'))]:
            for k in ks:
                if abs(float(r[f'{tag}_{k}']) - float(f[f'{tag}_{k}'])) > 1e-12:
                    bad.append((r['draw'], tag, k))
    gate = f'gate: {len(rows)} settings, {len(bad)} mismatches against final_arms.csv at 1e-12 ' + ('PASS' if not bad else f'FAIL {bad[:5]}')
    print(gate)
    (HERE / 'gate.txt').write_text(gate + '\n')
    if bad:
        sys.exit(1)
    with (HERE / 'extreme_decile_and_T.csv').open('w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print('finished in', round(time.time() - t), 's')
