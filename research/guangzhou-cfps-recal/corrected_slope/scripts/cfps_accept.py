"""Apply the two declared calibration filters to the experimental sweep and describe the kept ensemble.

Filter A keeps the frozen four targets literally (incl. the CIEFR pre-ratio window) plus the CFPS
moments; it is expected to conflict and is reported as the diagnostic.
Filter B (the national/proxy recalibration) replaces the CIEFR pre-ratio window with the CFPS absolute
participation-gradient moment and keeps the other three frozen targets, the local-demand screen and all
three CFPS moments.

Usage: python3 cfps_accept.py
Writes cfps_accept_summary.json, cfps_kept_A.csv, cfps_kept_B.csv, cfps_accept.txt
"""
import csv
import json
from pathlib import Path

import numpy as np

import cfps_common as C

SRC = C.HERE / 'cfps_results_0_20480.csv'


def q(v):
    v = np.asarray([x for x in v if np.isfinite(x)], dtype=float)
    if v.size == 0:
        return None
    return {'n': int(v.size), 'median': float(np.median(v)), 'p10': float(np.percentile(v, 10)),
            'p90': float(np.percentile(v, 90)), 'min': float(v.min()), 'max': float(v.max())}


def contraction(rows, in_keys):
    out = {}
    for k in in_keys:
        vals = np.array([float(r[k]) for r in rows])
        out[k] = {'median': float(np.median(vals)), 'min': float(vals.min()), 'max': float(vals.max())}
    return out


def main():
    rows = list(csv.DictReader(SRC.open()))
    assert len(rows) == 20480
    N = len(rows)
    lines = ['Experimental recalibration - calibration filters', f'draws: {N}', '']
    stage = {}
    # stage-by-stage counts for transparency
    def count(name, fn):
        keep = [r for r in rows if fn(r)]
        stage[name] = len(keep)
        lines.append(f'{name:55s} {len(keep):6d}')
        return keep
    count('all experimental draws', lambda r: True)
    keep_local = count('local_demand < 0.9', lambda r: float(r['local_demand']) < 0.9)
    keep_3 = count('  + frozen targets pre_share/post_share/R2zk', lambda r: float(r['local_demand']) < 0.9 and
                   all(lo <= float(r['base_' + k]) <= hi for k, (lo, hi) in C.OLD_TARGETS.items()))
    lines.append('')
    b = C.bands()
    for k, (lo, hi) in b.items():
        lines.append(f'CFPS moment {k}: band [{lo:.4f}, {hi:.4f}]')
    keep_m = count('  + three CFPS moments (both arms)', lambda r: float(r['local_demand']) < 0.9 and
                   all(lo <= float(r['base_' + k]) <= hi for k, (lo, hi) in C.OLD_TARGETS.items()) and
                   all(lo <= float(r[k]) <= hi for k, (lo, hi) in b.items()))
    A = [r for r in rows if int(r['acc_A']) == 1]
    B = [r for r in rows if int(r['acc_B']) == 1]
    lines.append('')
    lines.append(f'filter A (frozen 4 targets incl. CIEFR pre-ratio + CFPS moments): {len(A)} kept')
    lines.append(f'filter B (CIEFR pre-ratio REPLACED by CFPS gradient + CFPS moments): {len(B)} kept')
    # which single constraint is binding for B
    lines.append('')
    if B:
        pre_ratio_pass = sum(C.GRAD_TARGET[0] <= float(r['base_pre_ratio']) <= C.GRAD_TARGET[1] for r in B)
        lines.append(f'of the {len(B)} filter-B settings, {pre_ratio_pass} also satisfy the frozen CIEFR '
                     f'pre-ratio window; filter A and B intersect in {len(A)} settings')
    # moment distributions kept vs all
    summ = {'n_draws': N, 'stages': stage, 'n_kept_A': len(A), 'n_kept_B': len(B),
            'cfps_bands': {k: list(v) for k, v in b.items()},
            'adm_sens_band': [C.ADM_SENS[0] * (1 - C.ADM_SENS[1]), C.ADM_SENS[0] * (1 + C.ADM_SENS[1])],
            'moments_all': {}, 'moments_kept_B': {}, 'inputs_kept_B': {}, 'inputs_all': {}}
    for k in ('m_noban_any', 'm_postban_any', 'm_noban_gap40', 'm_postban_gap40_any', 'm_adm_sens_local',
              'base_pre_share', 'base_post_share', 'base_R2zk', 'base_pre_ratio', 'base_T', 'base_S',
              'base_Sstar', 'base_poor40', 'base_rich40', 'base_poor10', 'base_rich10'):
        summ['moments_all'][k] = q([float(r[k]) for r in rows])
        summ['moments_kept_B'][k] = q([float(r[k]) for r in B])
    in_keys = [k for k in rows[0] if k.startswith('in_')]
    summ['inputs_all'] = contraction(rows, in_keys)
    summ['inputs_kept_B'] = contraction(B, in_keys)
    (C.HERE / 'cfps_accept_summary.json').write_text(json.dumps(summ, indent=1))
    for tag, keep in (('A', A), ('B', B)):
        with (C.HERE / f'cfps_kept_{tag}.csv').open('w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(keep)
    lines.append('')
    lines.append('kept-B moment medians: ' + json.dumps({k: (v['median'] if v else None) for k, v in
                                                         summ['moments_kept_B'].items()}, indent=0))
    txt = '\n'.join(lines) + '\n'
    (C.HERE / 'cfps_accept.txt').write_text(txt)
    print(txt)


if __name__ == '__main__':
    main()
