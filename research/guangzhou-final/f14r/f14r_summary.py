"""Summarise F14r (SPEC_F14R.md + Amendment 1). Mac only; reads f14r.csv, ../f14/f14_ab.csv, CFPS export."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'f14'))
from f14_summary import rank_loss, q  # noqa: E402

GRAD = (2.5, 6.0)
SKIP = {'draw', 'arm', 'PRE_EFF', 'POST_EFF', 'git', 'numpy', 'family', 'value', 'gate_ref', 'gate_jcls',
        'gate_same_takers', 'chg_acad', 'chg_post', 'sd_gk0', 'sd_zk0', 'pre_p_mean', 'resc_k', 'clipped_share'}


def main():
    r = pd.read_csv(HERE / 'f14r.csv')
    r['loss'], _ = rank_loss(r, '22', 'class')
    r['loss_grade'], _ = rank_loss(r, '22', 'grade')
    r['in_band'] = r.pre_ratio_q4_q1.between(*GRAD)
    out = {'rows': int(len(r)), 'settings': int(r.draw.nunique()), 'gates': {}}

    g = out['gates']
    g['ref_reproduced'] = f"{int(r.groupby('draw').gate_ref.first().sum())}/{r.draw.nunique()}"
    lin0 = r[(r.family == 'lin') & (r.value == 0)].set_index(['draw', 'PRE_EFF'])
    m = r.join(lin0[['pre_p_mean']].rename(columns={'pre_p_mean': 'ref_p'}), on=['draw', 'PRE_EFF'])
    g['take_up_held_1e-9'] = f"{int((abs(m.pre_p_mean - m.ref_p) <= 1e-9).sum())}/{len(m)}"
    g['realised_take_up_spread_max'] = float(m.groupby(['draw', 'PRE_EFF']).pre_all.agg(lambda x: x.max() - x.min()).max())
    ab = pd.read_csv(HERE.parent / 'f14' / 'f14_ab.csv', dtype=str)
    rs = pd.read_csv(HERE / 'f14r.csv', dtype=str)
    l0 = rs[(rs.family == 'lin') & (rs.value.astype(float) == 0)]
    cols = [c for c in l0.columns if c in ab.columns and c not in SKIP]
    bad = 0
    for _, row in l0.iterrows():
        a = ab[(ab.draw == row.draw) & (ab.arm == f"pre{float(row.PRE_EFF):g}")]
        if len(a) != 1 or any(a.iloc[0][c] != row[c] for c in cols):
            bad += 1
    g['lin0_equals_F14B_all_shared_columns'] = f"{len(l0) - bad}/{len(l0)} ({len(cols)} columns)"

    # frozen demand loss at PRE_EFF 0 (lin 0) per setting
    froz0 = r[(r.family == 'lin') & (r.value == 0) & (r.PRE_EFF == 0)].set_index('draw').loss

    def profile(df):
        idx = df.groupby(['draw', 'PRE_EFF']).loss.idxmin()
        return df.loc[idx].set_index(['draw', 'PRE_EFF'])

    fams = {'linear_optimistic': r[r.family == 'lin'],
            'linear_nonneg': r[(r.family == 'lin') & (r.value >= 0)],
            'linear_in_grad_band': r[(r.family == 'lin') & r.in_band],
            'bottom_suppression_or_frozen': r[(r.family == 'bot') | ((r.family == 'lin') & (r.value == 0))],
            'linear_indep_noise': r[r.family == 'lin_indep']}
    P = {}
    for name, df in fams.items():
        if df.empty:
            continue
        pr = profile(df)
        base0 = pr.xs(0.0, level='PRE_EFF').loss if 0.0 in pr.index.get_level_values(1) else None
        blk = {}
        for e in sorted(pr.index.get_level_values(1).unique()):
            x = pr.xs(e, level='PRE_EFF')
            b = {'n': int(len(x)), 'profiled_loss': q(x.loss), 'best_value': q(x.value),
                 'share_at_grid_boundary': round(float(x.value.abs().eq(1).mean()), 3) if name.startswith('linear') else None,
                 'gap_at_best': q(x.gap), 'pre_reg_bias_at_best': q(x.reg_est_iii - x.reg_true_pre),
                 'q4q1_at_best': q(x.pre_ratio_q4_q1), 'share_q4q1_in_band_at_best': round(float(x.in_band.mean()), 3),
                 'bottom_take_up_at_best': q(x.rank_class22_bottom), 'grade_loss_at_best': q(x.loss_grade)}
            if base0 is not None:
                b['share_profiled_le_profiled_at_0'] = round(float((x.loss <= base0.reindex(x.index)).mean()), 3)
                b['median_profiled_minus_profiled_at_0'] = round(float((x.loss - base0.reindex(x.index)).median()), 3)
            b['share_profiled_le_frozen_at_0'] = round(float((x.loss <= froz0.reindex(x.index)).mean()), 3)
            blk[f'{e:g}'] = b
        P[name] = blk
    out['profiles'] = P
    (HERE / 'f14r_summary.json').write_text(json.dumps(out, indent=1))
    print(json.dumps(out['gates'], indent=1))
    for name, blk in P.items():
        print('==', name)
        for e, b in blk.items():
            print(f"  {e:>4}: loss {b['profiled_loss']['median']:7.2f}  vs0 {b.get('median_profiled_minus_profiled_at_0')}  "
                  f"best {b['best_value']['median']:+.2f} bnd {b['share_at_grid_boundary']}  gap {b['gap_at_best']['median']:.1f}  "
                  f"bottom {b['bottom_take_up_at_best']['median']:.3f}  q4q1 {b['q4q1_at_best']['median']:.2f} "
                  f"inband {b['share_q4q1_in_band_at_best']}  preBias {b['pre_reg_bias_at_best']['median']:+.3f}")


if __name__ == '__main__':
    main()
