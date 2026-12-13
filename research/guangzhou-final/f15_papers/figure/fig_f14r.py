"""Figure for 2026c: F14r by assigned pre-exam efficacy. Reads existing run-level results only (no simulation)."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / 'f14'))
from f14_summary import rank_loss  # noqa
r = pd.read_csv(R / 'f14r' / 'f14r.csv')
r['loss'], _ = rank_loss(r, '22', 'class')
r['under'] = r.reg_true_pre - r.reg_est_iii           # true minus estimated (SD): positive = understatement
def prof(df):
    p = df.loc[df.groupby(['draw', 'PRE_EFF']).loss.idxmin()]
    return p.groupby('PRE_EFF').agg(loss=('loss', 'median'), lo=('loss', lambda x: x.quantile(.25)), hi=('loss', lambda x: x.quantile(.75)),
                                    under=('under', 'median'), ulo=('under', lambda x: x.quantile(.25)), uhi=('under', lambda x: x.quantile(.75)))
S = {'Wealth-only purchasing (frozen rule)': prof(r[(r.family == 'lin') & (r.value == 0)]),
     'Best linear rule (remedial allowed)': prof(r[r.family == 'lin']),
     'Best bottom-suppression rule (weakest buy less)': prof(r[r.family == 'bot'])}
C = ['#257de0', '#f47230', '#00b894']; M = ['o', 's', '^']
plt.rcParams.update({'font.family': 'serif', 'font.size': 9})
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.1))
for (name, d), c, m in zip(S.items(), C, M):
    x = d.index.values
    ax[0].plot(x, d.loss, color=c, marker=m, ms=5, lw=1.6, label=name)
    ax[0].fill_between(x, d.lo, d.hi, color=c, alpha=.12, lw=0)
    ax[1].plot(x, d.under, color=c, marker=m, ms=5, lw=1.6, label=name)
    ax[1].fill_between(x, d.ulo, d.uhi, color=c, alpha=.12, lw=0)
ax[1].plot([0, 1.5], [0, 1.5], color='#9c9c9c', lw=1, ls=':', label='Whole assigned effect missed')
ax[0].set_yscale('log'); ax[0].set_ylabel('Class-rank fit loss vs CFPS 2022\n(median; lower is better; log scale)')
ax[1].set_ylabel('Regression understatement (SD)\n(true minus estimated effect, median)')
for a, t in zip(ax, ('A. Fit to national class-rank take-up', 'B. Bias of the standard regression')):
    a.set_xlabel('Assigned pre-exam tutoring effect (SD)'); a.set_title(t, fontsize=9, loc='left')
    a.set_xticks([0, .15, .3, .6, 1, 1.5], ['0', '.15', '.3', '.6', '1.0', '1.5']); a.grid(alpha=.25, lw=.5)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
ax[1].set_ylim(-0.08, 0.8)
h, l = ax[1].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=2, frameon=False, fontsize=8, bbox_to_anchor=(.5, -0.06))
fig.tight_layout(rect=(0, .12, 1, 1))
fig.savefig('fig_f14r.png', dpi=300, bbox_inches='tight')
pd.concat(S, names=['rule']).round(3).to_csv('fig_f14r_data.csv')
print(pd.concat(S, names=['rule'])[['loss','under']].round(3).to_string())
