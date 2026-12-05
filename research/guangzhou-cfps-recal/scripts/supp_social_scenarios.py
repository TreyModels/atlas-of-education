"""Supplementary identification runs for the Codex social-capital model (NOT a modification of Codex's files).

Runs fixed-seed paired scenarios beyond the runner's default set:
  - zero-effect identity arms at non-zero SOC_CORR (must be identical to base);
  - SOC_ACCESS across zero/weak/moderate/strong, at network-wealth correlation 0 / 0.5 / 0.9;
  - SOC_QUALITY weak/strong, orthogonal and correlated;
  - overlap tests: SOC_ACCESS with BAN_GRAD=0, SOC_QUALITY with EFF_SLOPE=0;
  - boarding-time weak/strong; combined arms.
All coefficients are illustrative scenario assumptions, not estimates.

Usage: python3 supp_social_scenarios.py --repo /root/work/atlas-gz [--ensemble A] [--count 206] [--output supp_A.json]
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

ARMS = {
    'base': {},
    'zero_effect_corr9': {'SOC_CORR': 0.9},                 # no effect parameters: must equal base
    'access_orth': {'SOC_CORR': 0.0, 'SOC_ACCESS': 0.5},
    'access_weak': {'SOC_CORR': 0.5, 'SOC_ACCESS': 0.25},
    'access_mod': {'SOC_CORR': 0.5, 'SOC_ACCESS': 0.5},
    'access_corr9': {'SOC_CORR': 0.9, 'SOC_ACCESS': 0.5},
    'access_no_bangrad': {'SOC_CORR': 0.5, 'SOC_ACCESS': 0.5, 'BAN_GRAD': 0.0},
    'access_no_banred': {'SOC_CORR': 0.5, 'SOC_ACCESS': 0.5, 'BAN_RED': 0.0},
    'quality_orth': {'SOC_CORR': 0.0, 'SOC_QUALITY': 0.5},
    'quality_weak': {'SOC_CORR': 0.5, 'SOC_QUALITY': 0.25},
    'quality_mod': {'SOC_CORR': 0.5, 'SOC_QUALITY': 0.5},
    'quality_no_effslope': {'SOC_CORR': 0.5, 'SOC_QUALITY': 0.5, 'EFF_SLOPE': 0.0},
    'time_weak': {'SOC_BOARD_TIME': 0.1},
    'time_strong': {'SOC_BOARD_TIME': 0.5},
    'combo_corr0': {'SOC_CORR': 0.0, 'SOC_ACCESS': 0.5, 'SOC_QUALITY': 0.5, 'SOC_BOARD_TIME': 0.25},
    'combo_corr9': {'SOC_CORR': 0.9, 'SOC_ACCESS': 0.5, 'SOC_QUALITY': 0.5, 'SOC_BOARD_TIME': 0.25},
}
N = 40000


def diag(d):
    wr, sn = d['wr'], d['social_center']
    pre = d['pre']
    acad = d['acad']
    post = (d['term'] > 0) | (d['hol'] > 0)
    any_stage = np.where(acad, 1.0 - (1.0 - pre) * (1.0 - post), pre)
    uni = d['uni']
    out = {}
    mid = (wr >= .45) & (wr < .55)
    out['mid_net_dpre'] = float(pre[mid & (sn >= 0)].mean() - pre[mid & (sn < 0)].mean()) if (mid & (sn < 0)).any() else 0.0
    # within each wealth quintile: high vs low network tercile, descriptive
    for qi in range(5):
        qm = (wr >= qi / 5) & (wr < (qi + 1) / 5)
        if qm.sum() < 100 or np.std(sn[qm]) == 0:
            continue
        lo, hi = sn[qm] <= np.quantile(sn[qm], 1 / 3), sn[qm] >= np.quantile(sn[qm], 2 / 3)
        out[f'q{qi + 1}_dpre'] = float(pre[qm][hi].mean() - pre[qm][lo].mean())
        out[f'q{qi + 1}_dany'] = float(any_stage[qm][hi].mean() - any_stage[qm][lo].mean())
        out[f'q{qi + 1}_duni'] = float(uni[qm][hi].mean() - uni[qm][lo].mean())
    if np.std(sn) > 0:
        out['corr_social_wr'] = float(np.corrcoef(sn, wr)[0, 1])
        A1 = np.column_stack([np.ones_like(wr), wr])
        A2 = np.column_stack([np.ones_like(wr), wr, sn])
        def r2(A, y):
            beta, *_ = np.linalg.lstsq(A, y, rcond=None)
            return 1.0 - (y - A @ beta).var() / y.var()
        out['dR2_any_from_social'] = float(r2(A2, any_stage) - r2(A1, any_stage))
        out['dR2_uni_from_social'] = float(r2(A2, uni.astype(float)) - r2(A1, uni.astype(float)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', type=Path, required=True)
    ap.add_argument('--ensemble', default='A')
    ap.add_argument('--count', type=int, default=206)
    ap.add_argument('--n', type=int, default=N)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    sys.path.insert(0, str(args.repo / 'research/guangzhou-cfps-recal' / 'scripts'))
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import cfps_common as c
    import social_model
    c.set_ranges('cfps')
    import csv
    ids = [int(r['draw']) for r in csv.DictReader(
        (args.repo / 'research/guangzhou-cfps-recal' / 'outputs' / f'cfps_kept_{args.ensemble}.csv').open())][:args.count]
    recs = []
    identity_bad = 0
    for i in ids:
        *_, seed, kw = c.setting(i)
        original = c.gz_v5.run(n=args.n, seed=seed, **kw)
        base = social_model.run(n=args.n, seed=seed, **kw)
        for k, v in original.items():
            if isinstance(v, np.ndarray) and not np.array_equal(v, base[k], equal_nan=True):
                identity_bad += 1
        for name, opts in ARMS.items():
            d = base if name == 'base' else social_model.run(n=args.n, seed=seed, **{**kw, **opts})
            m = c.metrics(d, 'm')
            rec = {'draw': i, 'arm': name, 'T': float(m['m_T']), 'S': float(m['m_S']),
                   'Sstar': float(m['m_Sstar']), 'poor40': float(m['m_poor40']),
                   'rich40': float(m['m_rich40']), 'pre_uptake': float(d['pre'].mean()),
                   'post_uptake': float(((d['term'] > 0) | (d['hol'] > 0))[d['acad']].mean())}
            rec.update(diag(d))
            recs.append(rec)
    out = {'description': 'Supplementary identification runs; scenario assumptions, not estimates.',
           'ensemble': args.ensemble, 'n': args.n, 'draws': len(ids), 'identity_mismatches': identity_bad,
           'scenarios': {k: v for k, v in ARMS.items()}, 'records': recs}
    args.output.write_text(json.dumps(out, indent=1) + '\n')
    print(f'identity mismatches: {identity_bad}; wrote {args.output}')


if __name__ == '__main__':
    main()
