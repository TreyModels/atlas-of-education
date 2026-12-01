"""Revision 2.3: extra numbers quoted in the paper and the site that summary_fit4.json does not hold.
Reads draws_fit4.csv (735 accepted), naive_vs_true.csv, analytic_summary.json; writes paper_numbers.json (printed too)."""
import json
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent
R = pd.read_csv(ROOT / 'draws_fit4.csv'); A = R[R.accepted == 1].reset_index(drop=True)
q = lambda x: [round(float(v), 6) for v in np.quantile(x, [.5, .05, .95])]
out = {}
A['gap'] = A.fit_rich40 - A.fit_poor40
th = pd.qcut(A.DYN_COMP, 3, labels=False)
rows = []
for t in range(3):
    g = A[th == t]
    rows.append(dict(third=t, n=len(g), comp_lo=round(g.DYN_COMP.min(), 3), comp_hi=round(g.DYN_COMP.max(), 3), S=q(g.fit_S), share_S_gt_1=round(float((g.fit_S > 1).mean()), 6),
                     poor40=q(g.fit_poor40), rich40=q(g.fit_rich40), gap_pp=q(100 * g.gap), Sstar=q(g.fit_Sstar), T=q(g.fit_T),
                     tut_gap_pp=q(100 * ((g.fit_rich40 - g.fit_poor40) - (g.notut_rich40 - g.notut_poor40))),
                     S_below_1=round(float((g.fit_S < 1).mean()), 4)))
out['dyn_comp_thirds'] = rows
out['overall'] = dict(S=q(A.fit_S), share_S_gt_1=round(float((A.fit_S > 1).mean()), 4), poor40=q(A.fit_poor40), rich40=q(A.fit_rich40), gap_pp=q(100 * A.gap),
                      Sstar=q(A.fit_Sstar), T=q(A.fit_T))
out['S_gt_1_DYN_COMP_gt_0.9'] = [int((A.DYN_COMP > .9).sum()), round(float((A.fit_S[A.DYN_COMP > .9] > 1).mean()), 4)]
out['S_gt_1_DYN_COMP_lt_0.1'] = [int((A.DYN_COMP < .1).sum()), round(float((A.fit_S[A.DYN_COMP < .1] > 1).mean()), 4)]
d3 = pd.qcut(A.DECAY, 3, labels=False)
out['S_gt_1_by_DECAY_thirds'] = [round(float((A.fit_S[d3 == t] > 1).mean()), 4) for t in range(3)]
# 2x2: DECAY half by DYN_COMP half
for nm, m in (('fade_lowcomp', (A.DECAY >= .45) & (A.DYN_COMP < .5)), ('fade_highcomp', (A.DECAY >= .45) & (A.DYN_COMP >= .5)),
              ('slowfade_lowcomp', (A.DECAY < .45) & (A.DYN_COMP < .5)), ('slowfade_highcomp', (A.DECAY < .45) & (A.DYN_COMP >= .5))):
    out['quad_' + nm] = [int(m.sum()), q(A.fit_S[m]), round(float((A.fit_S[m] > 1).mean()), 4)]
m5 = A.DECAY >= .5
out['DECAY_ge_0.5_S_gt_1'] = round(float((A.fit_S[m5] > 1).mean()), 4)
out['DECAY_ge_0.5_by_DYN_COMP_half'] = {'lt0.5': [int((m5 & (A.DYN_COMP < .5)).sum()), q(A.fit_S[m5 & (A.DYN_COMP < .5)]), round(float((A.fit_S[m5 & (A.DYN_COMP < .5)] > 1).mean()), 4)],
                                          'ge0.5': [int((m5 & (A.DYN_COMP >= .5)).sum()), q(A.fit_S[m5 & (A.DYN_COMP >= .5)]), round(float((A.fit_S[m5 & (A.DYN_COMP >= .5)] > 1).mean()), 4)]}
out['acceptance_share'] = round(735 / 20480, 4)
out['S_p_share_poorer_ahead'] = round(float((A.fit_S < 1).mean()), 4)
# thirds of GROW
g3 = pd.qcut(A.GROW, 3, labels=False)
out['grow_thirds_S'] = [q(A.fit_S[g3 == t]) for t in range(3)]
out['grow_thirds_poor40'] = [q(A.fit_poor40[g3 == t]) for t in range(3)]
# naive vs true extras
N = pd.read_csv(ROOT / 'naive_vs_true.csv')
for k in ('est_i', 'est_ii', 'est_iii'):
    out['naive_' + k + '_share_negative'] = round(float((N[k] < 0).mean()), 4)
out['naive_true_post_share_of_settings_true_positive'] = round(float((N.true_post > 0).mean()), 4)
out['naive_tutored_share_of_academic'] = q(N.tutored_share)
out['naive_tail_share_of_tutored'] = q(N.tail_share_of_tutored)
out['naive_bottom_tail_share_of_tutored'] = q(N.bottom_tail_share_of_tutored)
for lab, m in (('INSURE_lt_0.5', N.INSURE < .5), ('INSURE_0.5_1.5', (N.INSURE >= .5) & (N.INSURE < 1.5)), ('INSURE_ge_1.5', N.INSURE >= 1.5)):
    out['naive_' + lab] = dict(n=int(m.sum()), est_i=q(N.est_i[m]), est_ii=q(N.est_ii[m]), true=q(N.true_post[m]),
                               share_i_le0=round(float((N.est_i[m] <= 0).mean()), 4), share_ii_le0=round(float((N.est_ii[m] <= 0).mean()), 4))
out['naive_est_iii_pre_share_le0'] = round(float((N.est_iii <= 0).mean()), 4)
(ROOT / 'paper_numbers.json').write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
S = json.load(open(ROOT / 'summary_fit4.json'))
print(json.dumps(S['paper']['complementarity_thirds'])); print(json.dumps(S['paper']['differential_decay']['by_HOME_FADE_RATIO_thirds']))
print(json.dumps(S['grow_dyncomp']['thirds_GROW']))
