"""Checkpoint provenance audit on the server before extending it.

1. Coverage/uniqueness/error checks on the merged 20,480-row sweep.
2. Boundary-margin analysis: for every acceptance predicate, the minimum distance of any row's value to
   its band edge. A platform-induced last-bit difference (observed max 7.8e-16 on R2zk/R2gk) cannot flip a
   stored acceptance flag unless a margin is below that. Reports the tightest margins.
3. Stratified replay: recompute 30 settings spread over the sweep and compare all fields and both flags
   against the stored rows.
4. Checkpoint battery rows: confirm each stored decomposition draw is in the new B ensemble and that its
   base arm matches the merged sweep row (R2zk aside).
"""
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

import cfps_common as C
from cfps_sweep import one as sweep_one

RES = C.HERE
CP = Path('/root/work/slope_recheck/checkpoint_pristine/results')
BANDS = {
    'base_pre_share': (0.15, 0.30),
    'base_post_share': (0.20, 0.40),
    'base_R2zk': (0.08, 0.17),
    'm_noban_any': (0.678 * 0.75, 0.678 * 1.25),
    'm_postban_any': (0.375 * 0.75, 0.375 * 1.25),
    'm_noban_gap40': (0.265416 * 0.75, 0.265416 * 1.25),
}


def load(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def main():
    lines = []
    merged = load(RES / 'cfps_results_0_20480.csv')
    ck = load(CP / 'cfps_results_0_64.csv') + load(CP / 'cfps_results_64_20480.csv')
    ids = [int(r['draw']) for r in merged]
    lines.append(f'merged rows {len(merged)}; unique {len(set(ids))}; range {min(ids)}..{max(ids)}')
    lines.append(f'error rows: {sum(1 for r in merged if r["error"])}')
    lines.append(f'checkpoint rows: {len(ck)} (draws {min(int(r["draw"]) for r in ck)}..{max(int(r["draw"]) for r in ck)})')
    assert len(merged) == 20480 and len(set(ids)) == 20480 and not any(r['error'] for r in merged)
    assert len(ck) == 17055

    # boundary margins
    lines.append('\nDistance to nearest acceptance edge (all 20,480 rows; platform noise observed <= 7.8e-16):')
    worst = {}
    for k, (lo, hi) in BANDS.items():
        vals = [float(r[k]) for r in merged if np.isfinite(float(r[k]))]
        m = min(min(abs(v - lo), abs(v - hi)) for v in vals)
        worst[k] = m
        lines.append(f'  {k:18s} band [{lo:.6f}, {hi:.6f}]  min |value-edge| {m:.3e}')
    mld = min(abs(0.9 - float(r['local_demand'])) for r in merged)
    worst['local_demand'] = mld
    lines.append(f'  {"local_demand":18s} cut 0.900000          min |value-cut| {mld:.3e}')
    vals = [float(r['base_pre_ratio']) for r in merged if np.isfinite(float(r['base_pre_ratio']))]
    mpr = min(min(abs(v - 2.5), abs(v - 6.0)) for v in vals)
    worst['pre_ratio'] = mpr
    lines.append(f'  {"pre_ratio":18s} band [2.5, 6.0]      min |value-edge| {mpr:.3e}')
    lines.append(f'  tightest distance overall: {min(worst.values()):.3e}  (platform noise <= 7.8e-16)')
    n_near = sum(1 for r in merged for k, (lo, hi) in BANDS.items()
                 if np.isfinite(float(r[k])) and min(abs(float(r[k]) - lo), abs(float(r[k]) - hi)) < 1e-9)
    lines.append(f'rows within 1e-9 of any band edge: {n_near}')

    # direct perturbation test on the acceptance flags
    def perturbed(row, eps):
        out = dict(row)
        for k in list(BANDS) + ['local_demand', 'base_pre_ratio']:
            if k in out:
                try:
                    out[k] = float(out[k]) + eps
                except (TypeError, ValueError):
                    pass
        return out
    flips = {1e-12: 0, 1e-9: 0}
    for eps in flips:
        for r in merged:
            p = perturbed(r, eps)
            if int(C.accept_A(p)) != int(r['acc_A']) or int(C.accept_B(p)) != int(r['acc_B']):
                flips[eps] += 1
    lines.append(f'flag flips under +eps perturbation of every acceptance input: '
                 f'{flips[1e-12]} at 1e-12, {flips[1e-9]} at 1e-9')

    # stratified replay
    lines.append('\nStratified replay (30 settings spread over 0..20479):')
    by_id = {int(r['draw']): r for r in merged}
    picks = list(range(0, 20480, 683))[:30]
    maxdiff = 0.0
    flag_flips = 0
    field_mismatch = 0
    for i in picks:
        got = sweep_one(i)
        ref = by_id[i]
        for k in ref:
            if k not in got or k in ('acc_A', 'acc_B'):
                continue
            try:
                d = abs(float(got[k]) - float(ref[k]))
            except (TypeError, ValueError):
                d = 0.0 if str(got[k]) == str(ref[k]) else float('inf')
            if np.isfinite(d):
                maxdiff = max(maxdiff, d)
            if d > 1e-12:
                field_mismatch += 1
        for flag in ('acc_A', 'acc_B'):
            if int(got[flag]) != int(ref[flag]):
                flag_flips += 1
    lines.append(f'  fields differing >1e-12: {field_mismatch}; acceptance flag flips: {flag_flips}; '
                 f'max abs numeric diff {maxdiff:.3e}')

    # checkpoint battery coverage vs new B
    kept_b = {int(r['draw']) for r in load(RES / 'cfps_kept_B.csv')}
    bats = [json.loads(l) for l in open(RES / 'battery_B_CHECKPOINT.jsonl') if l.strip()]
    in_b = [z['draw'] for z in bats if z['draw'] in kept_b]
    lines.append(f'\ncheckpoint battery rows: {len(bats)}; of these in new B ({len(kept_b)} settings): {len(in_b)}')
    base_t_bad = 0
    for z in bats:
        if z['draw'] not in by_id:
            continue
        row = by_id[z['draw']]
        b = z['arms']['base']
        if abs(b['T'] - float(row['base_T'])) > 1e-12:
            base_t_bad += 1
    lines.append(f'checkpoint battery base-T vs merged sweep base-T: {len(bats) - base_t_bad}/{len(bats)} within 1e-12')
    lines.append('\nRESULT: ' + ('PASS' if flag_flips == 0 and field_mismatch == 0 and base_t_bad == 0 else 'CHECK'))
    txt = '\n'.join(lines) + '\n'
    (RES / 'audit_checkpoint.txt').write_text(txt)
    json.dump({'nearest_edges': worst, 'flag_flips': flag_flips, 'max_field_diff': maxdiff,
               'rows_within_1e9_of_edge': n_near, 'perturbation_flag_flips': {str(k): v for k, v in flips.items()},
               'battery_rows': len(bats), 'battery_in_new_B': len(in_b)},
              open(RES / 'audit_checkpoint.json', 'w'), indent=1)
    print(txt)
    return 0


if __name__ == '__main__':
    sys.exit(main())
