"""Saltelli/Jansen variance-based importance ranking for the EXPERIMENTAL recalibration ranges.

Same 42 inputs and same design as the frozen final_sobol.py, but the three changed ranges are the
experimental ones. One fixed cohort seed for every run; extensions off.

Usage:
  python3 cfps_sobol.py check            gate: to_kw rebuilds the experimental kwargs of kept settings
  python3 cfps_sobol.py run N_BASE W     runs N_BASE x 44 runs (restartable)
  python3 cfps_sobol.py analyze N_BASE   writes cfps_sobol_summary.json
"""
import csv
import json
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import cfps_common as C

C.set_ranges('cfps')
from cfps_common import gz_v5, metrics, N_PUPILS, v4  # noqa: E402
import fit_reality_v2 as v2  # noqa: E402
from rev25_common import SPEC27, MED_INCOME_25, KG_ACC_SHARE_25  # noqa: E402
from rev26_common import draw_rev25, draw_rev26  # noqa: E402
from fit_reality_v4 import FIX4, NEW4  # noqa: E402

RANGES = {}
for block in (v2.RANGES, v2.NEW, v2.NEW2, NEW4, SPEC27, {'PRE_SLOPE': C.CFPS['PRE_SLOPE']}):
    RANGES.update({k: tuple(b) for k, b in block.items()})
NAMES = list(RANGES)
D = len(NAMES)
COHORT_SEED = int(np.random.SeedSequence([v4.SEED, 777]).generate_state(1)[0])
OUTS = ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk')


def to_kw(x):
    v = dict(zip(NAMES, map(float, x)))
    kw = {k: v[k] for k in v2.RANGES}
    kw['HS_TEACH_SD'] = kw['TEACH_SD']
    kw.update({k: v[k] for k in v2.NEW})
    kw.update({'TUT_TAL_SLOPE': v['TUT_TAL_SLOPE'], 'NH_TALENT': False,
               'DECAY_HOME': v['DECAY'] * v['HOME_FADE_RATIO']})
    kw.update(FIX4)
    kw.update({k: v[k] for k in NEW4})
    kw.update({'MED_INCOME': MED_INCOME_25, 'INC_SIGMA': v['INC_SIGMA'], 'KG_EFF': v['KG_EFF'],
               'KG_ACC_SHARE': KG_ACC_SHARE_25, 'KG_ACC_GAP': v['KG_ACC_GAP'], 'PRE_SLOPE': v['PRE_SLOPE']})
    return kw


def check():
    ids = [int(r['draw']) for r in csv.DictReader((C.HERE / 'cfps_kept_A.csv').open())][:20]
    ok = 0
    for i in ids:
        p, q, r, s, seed, kw0 = C.setting(i)
        vals = {**p, **q, **r, **s, **draw_rev25(i), **draw_rev26(i)}
        kw = to_kw([vals[k] for k in NAMES])
        if kw == kw0:
            ok += 1
        else:
            print('mismatch', i, {k: (kw.get(k), kw0.get(k)) for k in set(kw) | set(kw0) if kw.get(k) != kw0.get(k)})
    txt = f'to_kw rebuilds experimental kwargs: {ok}/20 ' + ('PASS' if ok == 20 else 'FAIL') + f'; D = {D}\n'
    (C.HERE / 'cfps_sobol_gate.txt').write_text(txt)
    print(txt)
    return ok == 20 and D == 42


def matrices(n):
    rng = np.random.default_rng(np.random.SeedSequence([v4.SEED, 780, n]))
    lo = np.array([RANGES[k][0] for k in NAMES])
    hi = np.array([RANGES[k][1] for k in NAMES])
    return lo + (hi - lo) * rng.random((n, D)), lo + (hi - lo) * rng.random((n, D))


_N = _A = _B = None


def _init(n):
    global _N, _A, _B
    _N = n
    _A, _B = matrices(n)


def one(j):
    block, b = divmod(j, _N)
    x = _A[b] if block == 0 else _B[b] if block == 1 else np.where(np.arange(D) == block - 2, _B[b], _A[b])
    try:
        m = metrics(gz_v5.run(n=N_PUPILS, seed=COHORT_SEED, **to_kw(x)), 'y')
        return {'run': j, 'error': '', **{k: m['y_' + k] for k in OUTS}}
    except Exception:
        return {'run': j, 'error': traceback.format_exc().replace('\n', ' | ')}


def run(n, workers):
    path = C.HERE / f'cfps_sobol_N{n}.csv'
    done = set()
    if path.exists():
        done = {int(r['run']) for r in csv.DictReader(path.open())}
    todo = [j for j in range(n * (D + 2)) if j not in done]
    t = time.time()
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(n,)) as pool, path.open('a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['run', 'error', *OUTS], restval='')
        if not done:
            w.writeheader()
        for i, r in enumerate(pool.map(one, todo, chunksize=32)):
            w.writerow(r)
            if r['error']:
                print('ERROR', r['run'], r['error'][:300], flush=True)
            if i % 20000 == 0:
                f.flush()
                print(f'{i}/{len(todo)} {time.time() - t:.0f}s', flush=True)
    print('finished', len(todo), 'runs in', round(time.time() - t), 's')


def analyze(n):
    rows = {int(r['run']): r for r in csv.DictReader((C.HERE / f'cfps_sobol_N{n}.csv').open())}
    total = n * (D + 2)
    assert len(rows) == total and all(not rows[j]['error'] for j in range(total)), 'missing or failed runs'
    rng = np.random.default_rng(20261205)
    out = {'n_base': n, 'inputs': D, 'runs': total, 'cohort_seed': COHORT_SEED,
           'ranges': {k: list(v) for k, v in RANGES.items()}, 'outcomes': {}}
    for y in OUTS:
        v = np.array([float(rows[j][y]) for j in range(total)]).reshape(D + 2, n)
        fA, fB, fAB = v[0], v[1], v[2:]
        ok = np.isfinite(fA) & np.isfinite(fB) & np.isfinite(fAB).all(axis=0)
        fA, fB, fAB = fA[ok], fB[ok], fAB[:, ok]

        def est(idx):
            a, b, ab = fA[idx], fB[idx], fAB[:, idx]
            var = np.var(np.concatenate([a, b]))
            return (np.mean(b * (ab - a), axis=1) / var,
                    0.5 * np.mean((a - ab) ** 2, axis=1) / var)
        first, tot = est(np.arange(ok.sum()))
        boots = [est(rng.integers(0, ok.sum(), ok.sum())) for _ in range(500)]
        bt = np.array([bb[1] for bb in boots])
        res = {name: {'first_order': float(first[d]), 'total': float(tot[d]),
                      'total_p05': float(np.quantile(bt[:, d], .05)),
                      'total_p95': float(np.quantile(bt[:, d], .95))}
               for d, name in enumerate(NAMES)}
        out['outcomes'][y] = {'base_rows_used': int(ok.sum()),
                              'ranking': dict(sorted(res.items(), key=lambda kv: -kv[1]['total']))}
    (C.HERE / 'cfps_sobol_summary.json').write_text(json.dumps(out, indent=1) + '\n')
    for y in ('S', 'Sstar', 'T'):
        print(y, [(k, round(v['total'], 3)) for k, v in list(out['outcomes'][y]['ranking'].items())[:8]])


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        sys.exit(0 if check() else 1)
    if cmd == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]))
    if cmd == 'analyze':
        analyze(int(sys.argv[2]))
