"""v2 Sobol (Saltelli/Jansen), the frozen final_sobol method on the v2 input space, under three declared prior designs.

Inputs: the frozen 42 (CFPS ranges for PRE_SHARE, BAN_RED; corrected PRE_SLOPE 0.10-1.00) + HOME_WSHARE + BOARD_SEL = 44.
Designs (F16, prior-width sensitivity; fixed here, before any v2 Sobol run):
  v2        the v2 prior ranges
  homehalf  as v2, HOME's range halved about its midpoint (the F16 pilot rule, now on all 44 inputs)
  allhalf   every input's range halved about its midpoint (a uniform rule, no per-input judgement)
One fixed cohort seed for every run (as frozen). Same N_BASE in each design so rankings are comparable.

Usage:
  python sobol_v2.py check                    to_kw(v2 values) rebuilds V.setting kwargs for 20 kept settings
  python sobol_v2.py run DESIGN N_BASE W      writes results/sobol_{DESIGN}_N{N}.csv (restartable)
  python sobol_v2.py analyze DESIGN N_BASE    writes results/sobol_{DESIGN}_summary.json
"""
import csv
import json
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from final_common import HERE, V, v4, gz_v5, metrics, N_PUPILS, kept_ids  # noqa: F401  (v2 shim)
import fit_reality_v2 as fr2                                               # noqa: E402
from rev25_common import SPEC27, MED_INCOME_25, KG_ACC_SHARE_25, draw_rev25  # noqa: E402
from rev26_common import draw_rev26                                        # noqa: E402

V.C.set_ranges('cfps')
BASE = {}
for block in (fr2.RANGES, fr2.NEW, fr2.NEW2, v4.NEW4, SPEC27, {'PRE_SLOPE': V.C.CFPS['PRE_SLOPE']}):
    BASE.update({k: tuple(b) for k, b in block.items()})
for k in ('PRE_SHARE', 'BAN_RED', 'PRE_SLOPE'):
    BASE[k] = tuple(V.C.CFPS[k])
BASE.update({k: tuple(v) for k, v in V.PRIORS.items()})
NAMES = list(BASE); D = len(NAMES)
COHORT_SEED = int(np.random.SeedSequence([v4.SEED, 777]).generate_state(1)[0])   # the frozen Sobol cohort seed
OUTS = ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk')


def half(r):
    m, h = (r[0] + r[1]) / 2, (r[1] - r[0]) / 4
    return (m - h, m + h)


def ranges(design):
    R = dict(BASE)
    if design == 'homehalf':
        R['HOME'] = half(R['HOME'])
    elif design == 'allhalf':
        R = {k: half(v) for k, v in R.items()}
    else:
        assert design == 'v2', design
    return R


def to_kw(x):
    v = dict(zip(NAMES, map(float, x)))
    kw = {k: v[k] for k in fr2.RANGES}
    kw['HS_TEACH_SD'] = kw['TEACH_SD']
    kw.update({k: v[k] for k in fr2.NEW})
    kw.update({'TUT_TAL_SLOPE': v['TUT_TAL_SLOPE'], 'NH_TALENT': False, 'DECAY_HOME': v['DECAY'] * v['HOME_FADE_RATIO']})
    kw.update(v4.FIX4)
    kw.update({k: v[k] for k in v4.NEW4})
    kw.update({'MED_INCOME': MED_INCOME_25, 'INC_SIGMA': v['INC_SIGMA'], 'KG_EFF': v['KG_EFF'],
               'KG_ACC_SHARE': KG_ACC_SHARE_25, 'KG_ACC_GAP': v['KG_ACC_GAP'], 'PRE_SLOPE': v['PRE_SLOPE'],
               'HOME_WSHARE': v['HOME_WSHARE'], 'BOARD_SEL': v['BOARD_SEL']})
    return kw


def check():
    ok = 0
    for i in sorted(kept_ids())[:20]:
        p, q, r, s, seed, kw0 = V.C.setting(i)
        _, _, _, _, _, main = V.setting(i)
        vals = {**p, **q, **r, **s, **draw_rev25(i), **draw_rev26(i), 'PRE_SLOPE': main['PRE_SLOPE'],
                'HOME_WSHARE': main['HOME_WSHARE'], 'BOARD_SEL': main['BOARD_SEL']}
        kw = to_kw([vals[k] for k in NAMES])
        if kw == main:
            ok += 1
        else:
            print('mismatch', i, {k: (kw.get(k), main.get(k)) for k in set(kw) | set(main) if kw.get(k) != main.get(k)})
    msg = f'to_kw rebuilds v2 kwargs: {ok}/20 ' + ('PASS' if ok == 20 else 'FAIL') + f'; D = {D}'
    print(msg); (HERE / 'sobol_v2_gate.txt').write_text(msg + '\n')
    return ok == 20


def matrices(design, n):
    R = ranges(design)
    rng = np.random.default_rng(np.random.SeedSequence([v4.SEED, 780, n]))      # same A/B unit draws in every design
    lo = np.array([R[k][0] for k in NAMES]); hi = np.array([R[k][1] for k in NAMES])
    return lo + (hi - lo) * rng.random((n, D)), lo + (hi - lo) * rng.random((n, D))


_N = _A = _B = None


def _init(design, n):
    global _N, _A, _B
    V.C.set_ranges('cfps')
    _N = n; _A, _B = matrices(design, n)


def one(j):
    block, b = divmod(j, _N)
    x = _A[b] if block == 0 else _B[b] if block == 1 else np.where(np.arange(D) == block - 2, _B[b], _A[b])
    try:
        m = metrics(gz_v5.run(n=N_PUPILS, seed=COHORT_SEED, **to_kw(x)), 'y')
        return {'run': j, 'error': '', **{k: m['y_' + k] for k in OUTS}}
    except Exception:
        return {'run': j, 'error': traceback.format_exc().replace('\n', ' | ')}


def run(design, n, workers):
    path = HERE / f'sobol_{design}_N{n}.csv'
    done = {int(r['run']) for r in csv.DictReader(path.open())} if path.exists() else set()
    todo = [j for j in range(n * (D + 2)) if j not in done]
    t = time.time()
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(design, n)) as pool, path.open('a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['run', 'error', *OUTS], restval='')
        if not done:
            w.writeheader()
        for i, r in enumerate(pool.map(one, todo, chunksize=32)):
            w.writerow(r)
            if r['error']:
                print('ERROR', r['run'], r['error'][:300], flush=True)
            if i % 20000 == 0:
                f.flush(); print(design, f'{i}/{len(todo)} {time.time() - t:.0f}s', flush=True)
    print(design, 'finished', len(todo), 'runs in', round(time.time() - t), 's', flush=True)


def analyze(design, n):
    rows = {int(r['run']): r for r in csv.DictReader((HERE / f'sobol_{design}_N{n}.csv').open())}
    total = n * (D + 2)
    assert len(rows) == total and all(not rows[j]['error'] for j in range(total)), 'missing or failed runs'
    rng = np.random.default_rng(20261205)
    out = {'design': design, 'ranges': ranges(design), 'n_base': n, 'inputs': D, 'runs': total,
           'cohort_seed': COHORT_SEED, 'numpy': np.__version__, 'outcomes': {}}
    for y in OUTS + ('gap',):
        if y == 'gap':
            v = np.array([100 * (float(rows[j]['rich40']) - float(rows[j]['poor40'])) for j in range(total)])
        else:
            v = np.array([float(rows[j][y]) for j in range(total)])
        v = v.reshape(D + 2, n)
        fA, fB, fAB = v[0], v[1], v[2:]
        ok = np.isfinite(fA) & np.isfinite(fB) & np.isfinite(fAB).all(axis=0)
        fA, fB, fAB = fA[ok], fB[ok], fAB[:, ok]

        def est(idx):
            a, b, ab = fA[idx], fB[idx], fAB[:, idx]
            var = np.var(np.concatenate([a, b]))
            return np.mean(b * (ab - a), axis=1) / var, 0.5 * np.mean((a - ab) ** 2, axis=1) / var
        first, tot = est(np.arange(ok.sum()))
        boots = [est(rng.integers(0, ok.sum(), ok.sum())) for _ in range(500)]
        bt = np.array([bb[1] for bb in boots])
        res = {name: {'first_order': float(first[d]), 'total': float(tot[d]),
                      'total_p05': float(np.quantile(bt[:, d], .05)), 'total_p95': float(np.quantile(bt[:, d], .95))}
               for d, name in enumerate(NAMES)}
        out['outcomes'][y] = {'base_rows_used': int(ok.sum()),
                              'ranking': dict(sorted(res.items(), key=lambda kv: -kv[1]['total']))}
    (HERE / f'sobol_{design}_summary.json').write_text(json.dumps(out, indent=1) + '\n')
    for y in ('T', 'gap'):
        print(design, y, [(k, round(v['total'], 3)) for k, v in list(out['outcomes'][y]['ranking'].items())[:8]])


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        sys.exit(0 if check() else 1)
    if cmd == 'run':
        run(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    if cmd == 'analyze':
        analyze(sys.argv[2], int(sys.argv[3]))
