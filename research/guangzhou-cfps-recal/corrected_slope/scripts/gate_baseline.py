"""Phase 0 gate: the unchanged frozen main model must reproduce the saved 2.6 metrics.

Reads the frozen sweep research/guangzhou-revision-2.6/rev26_results_0_20480.csv, takes the 342 kept
settings (rev26_accepted4 == 1 and local_demand < 0.9), rebuilds each setting's main inputs exactly as
the 2.6 'rev26' arm, runs one base-model cohort per setting with the original seed, and compares
S, S*, T, poor40, rich40 against the saved values at 1e-12 (the same gate as the 4 Dec Shapley run).

Usage: python3 gate_baseline.py [WORKERS]
Writes gate_baseline.txt in this directory. Exit 0 iff 342/342 PASS.
"""
import csv
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1] / 'atlas-social' / 'research'
sys.path.insert(0, str(RESEARCH / 'guangzhou-final'))
from final_common import gz_v5, metrics, N_PUPILS, kept_rows, main_setting  # noqa: E402

SRC26 = RESEARCH / 'guangzhou-revision-2.6' / 'rev26_results_0_20480.csv'
GATE_KEYS = ('S', 'Sstar', 'T', 'poor40', 'rich40')
TOL = 1e-12


def load_ref():
    ref = {}
    with SRC26.open() as f:
        for r in csv.DictReader(f):
            ref[int(r['draw'])] = r
    return ref


REF = load_ref()


def one(i):
    seed, kw = main_setting(i)
    d = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
    m = metrics(d, 'base')
    diffs = {}
    ok = True
    for k in GATE_KEYS:
        a = float(m['base_' + k])
        b = float(REF[i]['rev26_' + k])
        if not ((math.isnan(a) and math.isnan(b)) or abs(a - b) <= TOL):
            ok = False
        diffs[k] = a - b
    return {'draw': i, 'gate_ok': int(ok), 'max_abs_diff': max(abs(v) for v in diffs.values()
                                                               if not math.isnan(v)) if not all(math.isnan(v) for v in diffs.values()) else float('nan')}


def main():
    w = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    ids = [int(r['draw']) for r in kept_rows()]
    lines = []
    lines.append('Phase 0 gate - frozen main model vs saved 2.6 metrics')
    lines.append('source sweep: research/guangzhou-revision-2.6/rev26_results_0_20480.csv')
    lines.append('kept rows: %d (rev26_accepted4==1 and local_demand<0.9)' % len(ids))
    lines.append('gate keys: %s tol=%g; model=N_PUPILS=%d' % (','.join(GATE_KEYS), TOL, N_PUPILS))
    lines.append('workers: %d' % w)
    t0 = time.time()
    rows = []
    with ProcessPoolExecutor(max_workers=w) as ex:
        for j, r in enumerate(ex.map(one, ids, chunksize=4), 1):
            rows.append(r)
            if j % 50 == 0 or j == len(ids):
                print('  %d/%d checked' % (j, len(ids)), flush=True)
    dt = time.time() - t0
    npass = sum(r['gate_ok'] for r in rows)
    finite = [r['max_abs_diff'] for r in rows if not math.isnan(r['max_abs_diff'])]
    lines.append('checked %d settings' % len(rows))
    lines.append('PASS %d/%d' % (npass, len(rows)))
    lines.append('max |diff| over finite diffs: %.3e' % (max(finite) if finite else float('nan')))
    fails = [r['draw'] for r in rows if not r['gate_ok']]
    lines.append('fail settings: %s' % (fails if fails else 'none'))
    lines.append('wall seconds: %.1f' % dt)
    out = 'PASS %d/%d' % (npass, len(rows)) if npass == len(rows) else 'FAIL %d/%d' % (npass, len(rows))
    lines.append('RESULT: ' + out)
    txt = '\n'.join(lines) + '\n'
    (HERE / 'gate_baseline.txt').write_text(txt)
    print(txt)
    return 0 if npass == len(rows) else 1


if __name__ == '__main__':
    sys.exit(main())
