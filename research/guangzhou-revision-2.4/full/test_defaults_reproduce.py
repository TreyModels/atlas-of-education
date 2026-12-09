"""Gate 1: the edited model, with every new switch off, must reproduce Revision 2.3 and the 2.4 exploratory run."""
import csv, sys
from common import v4, gz_v5, metrics, SOURCE, V24, N_PUPILS, draw_extras

COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 200
TOL = 1e-9
arch = {int(r['draw']): r for r in csv.DictReader((SOURCE / 'draws_fit4.csv').open())}
expl = {int(r['draw']): r for r in csv.DictReader((V24 / 'exploratory_results.csv').open())}
bad = 0
for i in range(COUNT):
    p, q, r, s, seed, kw = v4.setting(i)
    base = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **kw), 'b')
    off = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **kw, TUT_FLOOR=None, BOARD_TAL=0.0, COMP_INV=0.0), 'b')
    for m in ('S', 'Sstar', 'T', 'pre_share', 'post_share', 'R2zk'):
        a = float(arch[i]['fit_' + m])
        if abs(base['b_' + m] - a) > TOL or abs(off['b_' + m] - a) > TOL:
            bad += 1; print('MISMATCH vs 2.3', i, m, base['b_' + m], off['b_' + m], a)
    if i in expl:
        v24, _ = draw_extras(i)
        assert abs(v24['N_WEIGHT'] - float(expl[i]['N_WEIGHT'])) < 1e-12, 'stream 24 changed'
        out = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **{**kw, **v24}), 'v')
        for m in ('S', 'Sstar', 'T', 'pre_share', 'post_share'):
            if abs(out['v_' + m] - float(expl[i]['v24_' + m])) > TOL:
                bad += 1; print('MISMATCH vs 2.4 exploratory', i, m)
print('checked', COUNT, 'settings;', 'PASS' if bad == 0 else f'FAIL ({bad} mismatches)')
sys.exit(1 if bad else 0)
