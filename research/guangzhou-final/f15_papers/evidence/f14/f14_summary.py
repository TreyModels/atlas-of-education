"""Summarise F14 (A, B, C) from f14_ab.csv, f14_c.csv and the CFPS aggregate export. Runs on the Mac; no model runs.

Writes f14_summary.json and prints a short report.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CFPS = json.loads((HERE.parents[1] / 'guangzhou-v1.4' / 'cfps' / 'cfps_export_v14.json').read_text())
PRE_GRID = (0.0, 0.05, 0.10, 0.15, 0.30, 0.60, 1.00, 1.50)


def q(x):
    x = pd.to_numeric(pd.Series(x), errors='coerce').dropna()
    if x.empty:
        return None
    return {'n': int(x.size), 'median': round(float(x.median()), 4), 'p05': round(float(x.quantile(.05)), 4),
            'p95': round(float(x.quantile(.95)), 4)}


def stat(year, *path):
    node = CFPS[year]['national']
    for p in path:
        node = node[p]
    return node


def rank_bench(year, kind):
    blk = stat(year, 'R_class_rank_kr425_12_15' if kind == 'class' else 'R_grade_rank_kr426_12_15')
    names = ['acad_top_1_2', 'acad_mid_3_4', 'acad_bottom_5']
    m = np.array([blk['stats'][k]['est'] for k in names])
    cn = blk['cov']['names']
    idx = [cn.index(k) for k in names]
    S = np.array(blk['cov']['matrix'], float)[np.ix_(idx, idx)]
    return m, S


def rank_loss(df, wave, kind):
    """Astra's two-contrast loss and the three residuals, per row."""
    m_hat, S = rank_bench('20' + wave, kind)
    D = np.array([[1, -1, 0], [0, 1, -1]], float)
    Wi = np.linalg.inv(D @ S @ D.T)
    M = df[[f'rank_{kind}{wave}_top', f'rank_{kind}{wave}_middle', f'rank_{kind}{wave}_bottom']].to_numpy(float)
    r = (M - m_hat) @ D.T
    L = np.einsum('ij,jk,ik->i', r, Wi, r)
    return L, M - m_hat


def main():
    ab = pd.read_csv(HERE / 'f14_ab.csv')
    out = {'gates': {}}
    base = ab[ab.arm == 'base'].set_index('draw')
    nored = ab[ab.arm == 'nored'].set_index('draw')
    out['gates']['ref_reproduced'] = f"{int(base.gate_ref.sum())}/{len(base)}"
    out['gates']['class_reconstructed'] = f"{int(base.gate_jcls.sum())}/{len(base)}"
    grid = ab[ab.arm.str.startswith('pre')]
    out['gates']['same_pre_takers_across_grid'] = f"{int(grid.gate_same_takers.sum())}/{len(grid)}"

    # ---------------- A ----------------
    A = {}
    for arm, df, yr, wave in (('base_vs_2022', base, '2022', '22'), ('nored_vs_2020', nored, '2020', '20')):
        T = stat(yr, 'T_tutoring_12_15', 'acad')['stats']
        K = stat(yr, 'K_track_16_18_all')['stats']
        Ha = stat(yr, 'T16_ordinary_hs_16_18', 'acad')['stats']
        # amendment 1: 16-18 statistics always from the no-ban arm (cohorts sat the zhongkao before July 2021)
        rows = {
            'pre_take_up': (df.pre_all, T['mean']),
            'pre_ratio_q4_q1': (df.pre_ratio_q4_q1, T['ratio_q4_q1']),
            'hs_any_tutoring_academic': (nored.any_post_acad, Ha['mean']),
            'hs_any_gap40_academic': (nored.any_gap40_acad, Ha['gap40']),
            'hs_term_tutoring_academic_sens': (nored.term_acad, Ha['mean']),
            'hs_term_gap40_academic_sens': (nored.term_gap40_acad, Ha['gap40']),
            'track_probit_gap_local': (nored.track_local_probit_gap, K['probit_gap40']),
            'track_probit_gap_all': (nored.track_all_probit_gap, K['probit_gap40']),
            'track_probit_gap_all_noexit': (nored.track_all_noexit_probit_gap, K['probit_gap40']),
        }
        blk = {}
        for k, (model, b) in rows.items():
            est, se = b['est'], b['se']
            z = (pd.to_numeric(model) - est) / se if se else None
            blk[k] = {'model': q(model), 'cfps_est': est, 'cfps_se': se,
                      'share_within_2se': round(float((z.abs() <= 2).mean()), 3) if z is not None else None}
        for kind in ('class', 'grade'):
            m_hat, S = rank_bench(yr, kind)
            L, res = rank_loss(df, wave, kind)
            blk[f'rank_{kind}'] = {
                'cfps_top_mid_bottom': [round(float(v), 4) for v in m_hat],
                'model_top': q(df[f'rank_{kind}{wave}_top']), 'model_middle': q(df[f'rank_{kind}{wave}_middle']),
                'model_bottom': q(df[f'rank_{kind}{wave}_bottom']),
                'loss_two_contrast': q(L),
                'share_loss_below': {str(c): round(float((L <= c).mean()), 3) for c in (1, 2.71, 3.84, 6.63)}}
        A[arm] = blk
    r2 = nored.R2zk
    A['tests_2016_R2'] = {'model_R2zk_local': q(r2), 'cfps_range': [0.014, 0.033],
                          'share_compatible_by_r': {str(r): round(float(((r * r * r2 >= .014) & (r * r * r2 <= .033)).mean()), 3)
                                                    for r in (0.35, 0.45, 0.55, 0.65)}}
    out['A'] = A

    # ---------------- B ----------------
    B = {}
    for e in PRE_GRID:
        g = grid[np.isclose(grid.PRE_EFF, e)].set_index('draw')
        d_gap = g.gap - base.gap.reindex(g.index)
        L, _ = rank_loss(g, '22', 'class')
        B[f'{e:g}'] = {'gap': q(g.gap), 'gap_change_vs_own_pre_eff': q(d_gap),
                       'rank_class22_top': q(g.rank_class22_top), 'rank_class22_bottom': q(g.rank_class22_bottom),
                       'rank_class22_loss': q(L),
                       'pre_reg_bias': q(g.reg_est_iii - g.reg_true_pre), 'pre_reg_est': q(g.reg_est_iii),
                       'post_reg_bias_i': q(g.reg_est_i - g.reg_true_post),
                       'share_post_reg_below_true': round(float((g.reg_est_i < g.reg_true_post).mean()), 3),
                       'T': q(g['T']), 'S': q(g['S']),
                       'share_pupils_changing_academic_seat': q(g.chg_acad),
                       'share_pupils_changing_post_purchase': q(g.chg_post)}
    out['B'] = B

    # ---------------- C ----------------
    pc = HERE / 'f14_c.csv'
    if pc.exists():
        c = pd.read_csv(pc)
        out['gates']['shapley_sum'] = f"{int(c.gate_sum.sum())}/{len(c)}"
        C = {}
        for e in PRE_GRID:
            g = c[np.isclose(c.PRE_EFF, e)]
            if g.empty:
                continue
            tot = g.total.replace(0, np.nan)
            blk = {'n': int(len(g)), 'total_gap': q(g.total)}
            for m in ('home', 'zone', 'tutoring', 'boarding', 'routes', 'kindergarten'):
                blk[f'share_{m}'] = q(g[f'shapley_{m}'] / tot)
            blk['share_settings_tutoring_gt_zone'] = round(float((g.shapley_tutoring > g.shapley_zone).mean()), 3)
            blk['share_settings_tutoring_gt_home'] = round(float((g.shapley_tutoring > g.shapley_home).mean()), 3)
            C[f'{e:g}'] = blk
        out['C'] = C
    (HERE / 'f14_summary.json').write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1)[:6000])


if __name__ == '__main__':
    main()
