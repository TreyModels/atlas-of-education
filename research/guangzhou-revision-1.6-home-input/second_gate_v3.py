"""Revision 2.2: the second-gate bundle on the accepted settings of draws_fit3.csv (TUT_STD=True).

Per accepted setting (same cohort seed), runs the setting as drawn and with post-gate tutoring (TERM_SHARE, HOL_SHARE), full-time
instruction (FT_SHARE) and both alternative routes (ART_SHARE, HK_SHARE) removed (the 'no_post' bundle of
guangzhou-working-paper/mechanisms.py), and records S*, T and S. Writes second_gate_v3.csv.
Excess removed = (ratio as drawn - ratio without the bundle) / (ratio as drawn - 1), as in analyze_mechanisms.py.
"""
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gz_v5, sweep
from sweep_calibrated import metrics
from fit_reality_v2 import setting

ROOT = Path(__file__).resolve().parent
OFF = dict(TERM_SHARE=0, HOL_SHARE=0, FT_SHARE=0, ART_SHARE=0, HK_SHARE=0)


def one(i):
    p, q, r, seed, kw = setting(i)
    kw = {**kw, 'TUT_STD': True}
    out = dict(draw=i)
    for tag, mod in (('base', {}), ('nopost', OFF)):
        out.update(metrics(gz_v5.run(n=sweep.N, seed=seed, **{**kw, **mod}), tag))
    return out


if __name__ == '__main__':
    acc = [int(r['draw']) for r in csv.DictReader((ROOT / 'draws_fit3.csv').open()) if r['accepted'] == '1']
    with ProcessPoolExecutor(4) as pool, (ROOT / 'second_gate_v3.csv').open('w', newline='') as fh:
        for j, r in enumerate(pool.map(one, acc, chunksize=8)):
            if j == 0:
                w = csv.DictWriter(fh, fieldnames=r); w.writeheader()
            w.writerow(r)
    print('done', len(acc))
