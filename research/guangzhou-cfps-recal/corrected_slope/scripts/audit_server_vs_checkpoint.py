"""Compare the server-side recomputation with the immutable Mac checkpoint, row by row.

For draws 0..17054 (the checkpointed range): count fields differing from the checkpoint beyond tolerance,
the maximum absolute difference, and any acceptance-flag differences. This decides whether the checkpoint
and the completed sweep are decision-equivalent despite the Apple-arm64/x86 corrcoef last-bit difference.
"""
import csv
import json
from pathlib import Path

import numpy as np

import cfps_common as C

RES = C.HERE
CP = Path('/root/work/slope_recheck/checkpoint_pristine/results')


def load(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def main():
    server = {int(r['draw']): r for r in load(RES / 'cfps_results_0_20480.csv')}
    ck = load(CP / 'cfps_results_0_64.csv') + load(CP / 'cfps_results_64_20480.csv')
    maxdiff = 0.0
    n_gt = {1e-12: 0, 1e-9: 0, 1e-6: 0}
    flag_a = []
    flag_b = []
    per_field = {}
    for ref in ck:
        i = int(ref['draw'])
        got = server[i]
        for k in ref:
            if k in ('draw', 'acc_A', 'acc_B'):
                continue
            try:
                a, b = float(got[k]), float(ref[k])
            except (TypeError, ValueError):
                if str(got[k]) != str(ref[k]):
                    n_gt[1e-12] += 1
                continue
            d = abs(a - b)
            if np.isfinite(d):
                maxdiff = max(maxdiff, d)
                if d > 0:
                    per_field[k] = max(per_field.get(k, 0.0), d)
                for t in n_gt:
                    if d > t:
                        n_gt[t] += 1
        if int(got['acc_A']) != int(ref['acc_A']):
            flag_a.append((i, int(ref['acc_A']), int(got['acc_A'])))
        if int(got['acc_B']) != int(ref['acc_B']):
            flag_b.append((i, int(ref['acc_B']), int(got['acc_B'])))
    lines = [
        f'checkpoint rows compared: {len(ck)} (draws 0..17054); server rows: {len(server)}',
        f'max abs field difference: {maxdiff:.3e}',
        f'fields differing >1e-12: {n_gt[1e-12]}; >1e-9: {n_gt[1e-9]}; >1e-6: {n_gt[1e-6]}',
        f'largest per-field differences: {json.dumps({k: v for k, v in sorted(per_field.items(), key=lambda kv: -kv[1])[:6]})}',
        f'acceptance flag differences: A {len(flag_a)}, B {len(flag_b)}',
        f'  A: {flag_a[:20]}',
        f'  B: {flag_b[:20]}',
        'VERDICT: ' + ('decision-equivalent (all flags identical)' if not flag_a and not flag_b
                       else 'FLAG DIFFERENCES FOUND - use server-only rows'),
    ]
    txt = '\n'.join(lines) + '\n'
    (RES / 'audit_server_vs_checkpoint.txt').write_text(txt)
    json.dump({'maxdiff': maxdiff, 'gt': {str(k): v for k, v in n_gt.items()}, 'flag_a': flag_a,
               'flag_b': flag_b, 'per_field': per_field}, open(RES / 'audit_server_vs_checkpoint.json', 'w'), indent=1)
    print(txt)


if __name__ == '__main__':
    main()
