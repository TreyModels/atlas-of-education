"""Revision 2.3, analysis B: phase diagram of S (rich-to-poor ratio at equal zhongkao score) over DECAY and DYN_COMP.

Reads draws_fit4.csv (735 accepted). 6 x 6 equal-width bins, median fit_S and share S>1 per bin, bins with n < 8 masked.
Overlays (dashed) the analytic boundary of ANALYTIC.md at central values (analytic_summary.json: median h, lambda, rho, k, GROW;
delta_eff = slope * DECAY from the through-origin fit across settings). Writes phase_map.csv (cell medians; the drawn S = 1 line is a kernel-smoothed surface of the 735 settings) and
public/guangzhou-explorer/paper-figures/fitted-figure-4-phase.png.
"""
import json
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm, LinearSegmentedColormap

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parents[1] / 'public' / 'guangzhou-explorer' / 'paper-figures'
POOR, RICH, INK = '#07665e', '#aa4c28', '#1d2b3a'
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['DejaVu Sans', 'Arial'], 'text.color': INK,
                     'axes.labelcolor': INK, 'xtick.color': '#4a5a66', 'ytick.color': INK})
A = pd.read_csv(ROOT / 'draws_fit4.csv'); A = A[A.accepted == 1].reset_index(drop=True)
NB, MINN = 6, 8
xe = np.linspace(0, 0.9, NB + 1); ye = np.linspace(0, 1.0, NB + 1)
A['bx'] = np.clip(np.digitize(A.DECAY, xe) - 1, 0, NB - 1); A['by'] = np.clip(np.digitize(A.DYN_COMP, ye) - 1, 0, NB - 1)
rows = []
for by in range(NB):
    for bx in range(NB):
        g = A[(A.bx == bx) & (A.by == by)]
        rows.append(dict(decay_lo=xe[bx], decay_hi=xe[bx + 1], comp_lo=ye[by], comp_hi=ye[by + 1], n=len(g), shown=int(len(g) >= MINN),
                         median_S=g.fit_S.median() if len(g) else np.nan, share_S_gt_1=(g.fit_S > 1).mean() if len(g) else np.nan,
                         median_Sstar=g.fit_Sstar.median() if len(g) else np.nan))
M = pd.DataFrame(rows); M.to_csv(ROOT / 'phase_map.csv', index=False)
Z = M.median_S.where(M.shown == 1).values.reshape(NB, NB); N = M.n.values.reshape(NB, NB)
cmap = LinearSegmentedColormap.from_list('pr', [POOR, '#f4f1ea', RICH])
fig, ax = plt.subplots(figsize=(8, 6.6))
im = ax.imshow(np.ma.masked_invalid(Z), origin='lower', extent=[0, .9, 0, 1], aspect='auto', cmap=cmap, norm=TwoSlopeNorm(1.0, 0.85, 1.25))
xc = (xe[:-1] + xe[1:]) / 2; yc = (ye[:-1] + ye[1:]) / 2
for by in range(NB):
    for bx in range(NB):
        if N[by, bx] < MINN:
            ax.text(xc[bx], yc[by], f'n={N[by, bx]}', ha='center', va='center', fontsize=9, color='#8a979f')
            ax.add_patch(plt.Rectangle((xe[bx], ye[by]), xe[1], ye[1], fc='#ececec', ec='white', lw=1.5, zorder=1.5, alpha=.9)); continue
        ax.text(xc[bx], yc[by] + .02, f'{Z[by, bx]:.2f}', ha='center', va='center', fontsize=13, fontweight='bold', color=INK)
        ax.text(xc[bx], yc[by] - .045, f'n={N[by, bx]}', ha='center', va='center', fontsize=9, color='#34454f')
# S = 1 boundary from a kernel-smoothed surface of log S (Gaussian weights, bandwidths 0.12 in DECAY and 0.15 in DYN_COMP)
gx, gy = np.linspace(0, .9, 91), np.linspace(0, 1, 101); GX, GY = np.meshgrid(gx, gy)
Wt = np.exp(-.5 * (((GX[..., None] - A.DECAY.values) / .12) ** 2 + ((GY[..., None] - A.DYN_COMP.values) / .15) ** 2))
SM = np.exp((Wt * np.log(A.fit_S.values)).sum(-1) / Wt.sum(-1))
cs = ax.contour(GX, GY, SM, levels=[1.0], colors=[INK], linewidths=2.6, zorder=4)
smooth_share_gt1 = float((SM > 1).mean())
def cross(vec, grid):
    i = np.flatnonzero(np.sign(vec[:-1] - 1) != np.sign(vec[1:] - 1))
    return None if len(i) == 0 else float(grid[i[0]] + (1 - vec[i[0]]) / (vec[i[0] + 1] - vec[i[0]]) * (grid[i[0] + 1] - grid[i[0]]))
bnd = {'decay_where_S_crosses_1_at_DYN_COMP': {f'{c:.2f}': cross(SM[int(round(c * 100)), :], gx) for c in (0, .25, .5, .75, 1)},
       'DYN_COMP_where_S_crosses_1_at_DECAY': {f'{d:.2f}': cross(SM[:, int(round(d * 100))], gy) for d in (.1, .3, .5, .7, .9)}}
# analytic boundary at central values
try:
    J = json.loads((ROOT / 'analytic_summary.json').read_text()); a = J['central']; k0 = J['delta_eff_through_origin_slope']
    x = np.linspace(0, .9, 100); delta = k0 * x; lam, gr, kk, h, rho = a['lam'], a['GROW'], a['k'], a['h'], a['rho']
    # D(c) = A + B c = 0 with g = GROW(1-c), gamma = GROW*c*k (rho-extended condition of ANALYTIC.md)
    A_ = h * ((1 - delta) - lam * (1 + gr)) + rho * (1 - lam) * (1 + gr)
    B_ = h * gr * (kk * (1 - lam) + lam) + rho * (1 - lam) * gr * (kk - 1)
    c_star = -A_ / B_
    bnd['analytic_DYN_COMP_at_DECAY'] = {f'{d:.2f}': float(np.interp(d, x, c_star)) for d in (0, .1, .2, .3, .4, .5)}
    bnd['analytic_DECAY_where_DYN_COMP_is_1'] = float(np.interp(1.0, c_star, x))
    ok = (c_star >= 0) & (c_star <= 1); xi = np.flatnonzero(ok)[len(np.flatnonzero(ok)) // 2]
    ax.plot(x[ok], c_star[ok], color=INK, lw=2.2, ls=(0, (5, 3)), zorder=5)
except FileNotFoundError:
    pass
ax.set_xlim(0, .9); ax.set_ylim(0, 1)
ax.set_xlabel('How much of the early advantage fades by senior high (DECAY)', fontsize=13, labelpad=8)
ax.set_ylabel('How much early skill compounds (DYN_COMP)', fontsize=13, labelpad=8)
ax.tick_params(length=0, labelsize=12)
for s in ax.spines.values(): s.set_visible(False)
cb = fig.colorbar(im, ax=ax, fraction=.045, pad=.02, ticks=[.85, .9, 1.0, 1.1, 1.2]); cb.set_label('Median S (1 = parity at equal score)', fontsize=12); cb.outline.set_visible(False)
ax.plot([], [], color=INK, lw=2.6, label='S = 1 (smoothed over the 735 settings)'); ax.plot([], [], color=INK, lw=2.2, ls='--', label='analytic S = 1 line (central values)')
fig.suptitle('Where the system tips: rich-to-poor ratio at equal score', fontsize=16, fontweight='bold', x=0.02, ha='left', y=0.985)
fig.text(0.02, 0.925, f'Median S per cell, {len(A)} fitted settings; cells with fewer than {MINN} settings are greyed', fontsize=12, color='#4a5a66')
ax.legend(loc='upper center', bbox_to_anchor=(.5, -.13), ncol=2, frameon=False, fontsize=11)
fig.subplots_adjust(left=.11, right=.97, top=.87, bottom=.19)
(ROOT / 'phase_boundary.json').write_text(json.dumps(bnd, indent=1)); print(json.dumps(bnd, indent=1))
OUT.mkdir(exist_ok=True); fig.savefig(OUT / 'fitted-figure-4-phase.png', dpi=200, facecolor='white'); print('wrote figure'); print(M.to_string())
