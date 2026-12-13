"""F14r: can performance-based (incl. remedial) pre-exam demand reconcile large tutoring effects with CFPS class rank?

Spec: SPEC_F14R.md. Model: gz_v5r (gz_v5 + optional selection on prior within-class performance, overall take-up held).
Per setting (342 frozen): PRE_EFF x demand variant, everything else at the frozen values, same seed.

Usage: python3 f14r.py WORKERS run | time
"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'f14'))
sys.path.insert(0, str(HERE))
import f14  # noqa: E402  (frozen settings, outcomes(), driver)
import gz_v5r  # noqa: E402

PRE_GRID = (0.0, 0.15, 0.30, 0.60, 1.00, 1.50)
LINEAR = (-1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0)
BOTTOM = (0.25, 0.5, 0.75)
GATE_KEYS = ('S', 'Sstar', 'T', 'poor40', 'rich40')


INDEP_PRE = (0.0, 0.60, 1.00)


def variants(e):
    v = [('lin', s, {'PRE_PERF': s}) for s in LINEAR]
    v += [('bot', b, {'PRE_BOTTOM': b}) for b in BOTTOM]
    if e in INDEP_PRE:                                   # prior with independent noise (families cannot foresee exam noise)
        v += [('lin_indep', s, {'PRE_PERF': s, 'PRIOR_INDEP': True}) for s in LINEAR]
    return v


def task(i):
    seed, kw = f14.main_setting(i)
    ref = f14.REF[i]
    rows = []
    d0 = gz_v5r.run(n=f14.N_PUPILS, seed=seed, **kw)              # frozen setting through gz_v5r, no selection
    m = f14.metrics(d0, 'b')
    gate = int(all(abs(m['b_' + k] - float(ref['rev26_' + k])) <= 1e-12 for k in GATE_KEYS))
    for e in PRE_GRID:
        for fam, val, mod in variants(e):
            k2 = {**kw, 'PRE_EFF': e, **mod}
            d = gz_v5r.run(n=f14.N_PUPILS, seed=seed, **k2)
            r = {'draw': i, 'PRE_EFF': e, 'family': fam, 'value': val, 'gate_ref': gate,
                 'git': f14.GIT, 'numpy': np.__version__}
            r.update(f14.outcomes(d, k2, 'x'))
            r['pre_p_mean'] = float(d['pre_p'].mean())
            r['resc_k'] = d['p'].get('F14R_K', 1.0)
            r['clipped_share'] = d['p'].get('F14R_CLIPPED', float((d['pre_p'] >= 1).mean()))
            rows.append(r)
    return rows


if __name__ == '__main__':
    f14.WORKERS = int(sys.argv[1])
    ids = sorted(f14.REF)
    n_rows = sum(len(variants(e)) for e in PRE_GRID)
    if sys.argv[2] == 'time':
        t = time.time(); rows = task(ids[0]); dt = time.time() - t
        print(f'one setting: {dt:.1f}s, {len(rows)} rows, gate_ref {rows[0]["gate_ref"]}; '
              f'projected core-hours {dt * len(ids) / 3600:.2f}')
        print('take-up held (lin, by s) at PRE_EFF 0:',
              [round(r['pre_all'], 4) for r in rows if r['family'] == 'lin' and r['PRE_EFF'] == 0.0])
        print('class22 bottom take-up by s at PRE_EFF 0:',
              [round(r['rank_class22_bottom'], 3) for r in rows if r['family'] == 'lin' and r['PRE_EFF'] == 0.0])
    else:
        f14.run(task, ids, HERE / 'f14r.csv', lambda a: str(a['draw']) if isinstance(a, dict) else str(a), n_rows)
