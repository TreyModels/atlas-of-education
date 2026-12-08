"""Gates for the Revision 2.4 spec switches. Run before any spec sweep.

Usage: python3 test_spec_switches.py [COUNT]
1. Reproduction: with QF_CUT=None and BOARD_LAG=0 (explicitly passed), COUNT settings match Revision 2.3 (draws_fit4.csv) to 1e-9.
2. Quality floor never raises a gain, zeroes exactly the pupils below the cut, leaves everything before the gaokao untouched.
   Also checked with negative POST_EFF: the floor then changes nothing (harm is kept, never removed).
3. Lagged boarding leaves skill at 16 untouched, never lowers anyone's skill at 18, and is zero for non-boarders,
   non-academic pupils, pupils in the bottom half of ability and the richest pupil.
"""
import csv, sys
import numpy as np
from spec_common import v4, gz_v5, metrics, N_PUPILS, draw_spec
from common import SOURCE  # noqa: E402  (../full/common.py, on the path via spec_common)

COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 200
TOL = 1e-9
bad = 0
def fail(msg):
    global bad
    bad += 1; print('FAIL:', msg)

# 1. reproduction
arch = {int(r['draw']): r for r in csv.DictReader((SOURCE / 'draws_fit4.csv').open())}
for i in range(COUNT):
    p, q, r, s, seed, kw = v4.setting(i)
    off = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **kw, QF_CUT=None, BOARD_LAG=0.0), 'b')
    for m in ('S', 'Sstar', 'T', 'pre_share', 'post_share', 'R2zk'):
        if abs(off['b_' + m] - float(arch[i]['fit_' + m])) > TOL:
            fail(f'reproduction draw {i} {m}: {off["b_" + m]} vs {arch[i]["fit_" + m]}')
print('reproduction: checked', COUNT, 'settings')

# 2 and 3: pupil-level checks on a few settings, with POST_EFF > 0 so gains are visible
CASES = [(i, 0.05) for i in (0, 1, 7, 123)] + [(i, -0.04) for i in (1, 5, 7)]   # (draw, POST_EFF): positive and harmful tutoring
for i, post_eff in CASES:
    p, q, r, s, seed, kw = v4.setting(i)
    kw = {**kw, 'POST_EFF': post_eff}
    base = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
    for basis in ('wealth', 'talent'):
        out = gz_v5.run(n=N_PUPILS, seed=seed, **kw, QF_CUT=0.3, QF_BASIS=basis)
        rk = base['wr'] if basis == 'wealth' else (np.argsort(np.argsort(base['tal'])) + .5) / len(base['tal'])
        for k in ('zk', 'skill15', 'term', 'hol', 'ft', 'acad', 'elite'):
            if not np.array_equal(base[k], out[k]):
                fail(f'QF {basis} draw {i}: {k} changed (must be untouched before the post-gate gain)')
        d = out['skill18'] - base['skill18']
        if (d > 1e-12).any():
            fail(f'QF {basis} draw {i}: raised skill18 for {(d > 1e-12).sum()} pupils')
        tutored_low = (base['term'] | base['hol']) & (rk < 0.3)
        if post_eff > 0:
            if not tutored_low.any():
                fail(f'QF {basis} draw {i}: test has no tutored pupils below the cut')
            elif not (d[tutored_low] < 0).any():
                fail(f'QF {basis} draw {i}: no tutored pupil below the cut lost a gain')
        elif np.abs(d).max() > 1e-12:
            fail(f'QF {basis} draw {i}: with harmful tutoring the floor must change nothing')
        if np.abs(d[~(base['term'] | base['hol'])]).max() > 1e-12:
            fail(f'QF {basis} draw {i}: untutored pupils changed')
        if np.abs(d[rk >= 0.3]).max() > 1e-12:
            fail(f'QF {basis} draw {i}: pupils at or above the cut changed')
    out = gz_v5.run(n=N_PUPILS, seed=seed, **kw, BOARD_LAG=0.1)
    tr = (np.argsort(np.argsort(base['tal'])) + .5) / len(base['tal'])
    d = out['skill18'] - base['skill18']
    if not np.array_equal(base['zk'], out['zk']):
        fail(f'BOARD_LAG draw {i}: zhongkao changed')
    if (d < -1e-12).any():
        fail(f'BOARD_LAG draw {i}: lowered skill18 for {(d < -1e-12).sum()} pupils')
    zero = ~(base['boarder_hs'] & base['acad']) | (tr <= 0.5)
    if np.abs(d[zero]).max() > 1e-12:
        fail(f'BOARD_LAG draw {i}: non-eligible pupils changed')
    expect = 0.1 * (base['boarder_hs'] & base['acad']) * np.maximum(0, 2 * tr - 1) * (1 - base['wr'])
    if np.abs(d - expect).max() > 1e-12:
        fail(f'BOARD_LAG draw {i}: gain differs from the formula')
print('pupil-level checks: done (', len(CASES), 'cases, incl. negative POST_EFF)')
print('PASS' if bad == 0 else f'FAIL ({bad})')
sys.exit(1 if bad else 0)
