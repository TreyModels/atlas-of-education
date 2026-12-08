"""Independent platform-equivalence replay of Codex checkpoint rows on this server.

Recomputes selected sweep rows and battery (arms + Shapley) rows from the checkpoint scripts and compares
every field against the checkpoint files, case-by-case. Any mismatch is reported rather than mixed.
Usage: python3 replay_check.py DRAWS   (comma-separated draw ids)
"""
import csv
import json
import sys

import numpy as np

import cfps_common as C
import cfps_sweep
from cfps_runs import one as battery_one

RES = C.HERE


def load_rows():
    rows = {}
    for p in (RES / 'cfps_results_0_64.csv', RES / 'cfps_results_64_20480.csv'):
        with p.open() as f:
            for r in csv.DictReader(f):
                rows[int(r['draw'])] = r
    return rows


def eq(a, b):
    if isinstance(a, str) and isinstance(b, str):
        if a == b:
            return True
        try:
            fa, fb = float(a), float(b)
        except ValueError:
            return False
        a, b = fa, fb
    try:
        fa, fb = float(a), float(b)
    except (TypeError, ValueError):
        return a == b
    if np.isnan(fa) and np.isnan(fb):
        return True
    return fa == fb


def deepeq(a, b, path=''):
    bad = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in b:
            if k not in a:
                bad.append((path + '/' + k, 'MISSING', b[k]))
            else:
                bad += deepeq(a[k], b[k], path + '/' + k)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            bad.append((path, len(a), len(b)))
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                bad += deepeq(x, y, f'{path}[{i}]')
    else:
        if not eq(a, b):
            bad.append((path, a, b))
    return bad


def main():
    draws = [int(x) for x in sys.argv[1].split(',')]
    rows = load_rows()
    print(f'checkpoint sweep rows available: {len(rows)}')
    tot = bad = 0
    maxdiff = 0.0
    for i in draws:
        got = cfps_sweep.one(i)
        assert not got.get('error'), got.get('error')
        ref = rows[i]
        mism = []
        for k in ref:
            if k not in got:
                continue
            tot += 1
            if not eq(str(got[k]), ref[k]):
                bad += 1
                mism.append(k)
                try:
                    maxdiff = max(maxdiff, abs(float(got[k]) - float(ref[k])))
                except (TypeError, ValueError):
                    pass
        print(f'sweep draw {i}: {len(ref)} fields, mismatches {len(mism)} {mism[:6]}')
    print(f'SWEEP REPLAY: {tot - bad}/{tot} fields exactly equal; max abs diff {maxdiff:.3e}')

    bpath = RES / 'battery_B.jsonl'
    bats = {}
    if bpath.exists():
        with bpath.open() as f:
            for z in map(json.loads, f):
                if z:
                    bats[z['draw']] = z
    print(f'checkpoint battery rows available: {len(bats)}')
    for i in draws:
        if i not in bats:
            continue
        got = battery_one(i)
        b = deepeq(got, bats[i])
        print(f'battery draw {i}: {"EXACT" if not b else str(len(b)) + " mismatches"} {b[:4]}')
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
