"""Fitted-design figures for the Revision 2.3 working paper (figure numbers follow reading order: 1 and 2 in Section 6.1 and 6.2, 3 in 6.3;
the phase diagram, Figure 4, is drawn by phase_map.py).

Reads draws_fit4.csv (accepted settings only, accepted == 1; columns fit_*) and writes three
PNGs (1600 px wide, 200 dpi) to public/guangzhou-explorer/paper-figures/.
Prints every plotted number so it can be checked against the paper.
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "..", "public", "guangzhou-explorer", "paper-figures"))
os.makedirs(OUT, exist_ok=True)

POOR, RICH, INK, GRID = "#07665e", "#aa4c28", "#1d2b3a", "#e3e8e8"
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "text.color": INK, "axes.labelcolor": INK, "xtick.color": "#4a5a66", "ytick.color": INK,
})
W, DPI = 8.0, 200  # 8 in x 200 dpi = 1600 px

with open(os.path.join(HERE, "draws_fit4.csv"), newline="") as f:
    rows = [r for r in csv.DictReader(f) if r["accepted"] == "1"]
N = len(rows)
assert N == 735, N


def col(name):
    return np.array([float(r[name]) for r in rows])


def q(x):
    return tuple(float(v) for v in np.percentile(x, [50, 5, 95]))


def style(ax, xgrid=True):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#b9c4c4")
    if xgrid:
        ax.xaxis.grid(True, color=GRID, lw=1.2)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=15)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=DPI)
    plt.close(fig)
    print("wrote", os.path.join(OUT, name))


# ---- Figure 1: rates by wealth group, local pupils, top tenth of ability
groups = [("Poorest 10%", "fit_poor10", POOR), ("Poorer 40%", "fit_poor40", POOR),
          ("Richer 40%", "fit_rich40", RICH), ("Richest 10%", "fit_rich10", RICH)]
print(f"\nFigure 1 (n={N} fitted settings): median [5th, 95th], %")
fig, ax = plt.subplots(figsize=(W, 5.0))
for i, (lab, c, colr) in enumerate(groups):
    m, lo, hi = [100 * v for v in q(col(c))]
    print(f"  {lab:12s} {m:5.1f} [{lo:5.1f}, {hi:5.1f}]")
    y = len(groups) - 1 - i
    ax.plot([lo, hi], [y, y], color=colr, lw=4, solid_capstyle="butt")
    for e in (lo, hi):
        ax.plot([e, e], [y - .12, y + .12], color=colr, lw=3)
    ax.plot(m, y, "o", color=colr, ms=15, mec="white", mew=2, zorder=5)
    ax.text(m, y + .30, f"{m:.1f}%", ha="center", va="bottom", fontsize=17, fontweight="bold", color=colr)
ax.set_yticks(range(len(groups)))
ax.set_yticklabels([g[0] for g in groups][::-1], fontsize=16)
ax.set_xlim(35, 100); ax.set_ylim(-.6, len(groups) - .2)
ax.set_xticks(range(40, 101, 10)); ax.set_xticklabels([f"{t}%" for t in range(40, 101, 10)])
ax.set_xlabel("Reach the selective university proxy", fontsize=16, labelpad=8)
style(ax)
fig.suptitle("Local pupils in the top tenth of starting ability", fontsize=18, fontweight="bold", x=0.02, ha="left", y=0.97)
fig.text(0.02, 0.885, f"Median and 5th to 95th percentile, {N} fitted settings", fontsize=14, color="#4a5a66", ha="left")
fig.subplots_adjust(left=0.24, right=0.94, top=0.80, bottom=0.17)
save(fig, "fitted-figure-1.png")

# ---- Figure 2: S by thirds of DYN_COMP, S*, T
S, SS, T = col("fit_S"), col("fit_Sstar"), col("fit_T")
DC = col("DYN_COMP"); cut = np.quantile(DC, [1 / 3, 2 / 3])
th = np.digitize(DC, cut)  # 0 bottom, 1 middle, 2 top third of DYN_COMP
ratios = [("S, bottom third\nof DYN_COMP", S[th == 0]), ("S, middle third", S[th == 1]), ("S, top third", S[th == 2]),
          ("S*: equal score\nand ability", SS), ("T: equal ability", T)]
print(f"\nFigure 2 (n={N}): median [5th, 95th]; DYN_COMP thirds cut at {cut[0]:.4f}, {cut[1]:.4f}")
for lab, x in ratios:
    m, lo, hi = q(x)
    print(f"  {lab.replace(chr(10), ' '):28s} n={len(x):3d} {m:.3f} [{lo:.3f}, {hi:.3f}]  share>1: {np.mean(x > 1):.3f}")
print(f"  share of all settings with S < 1:  {np.mean(S < 1):.4f}")
print(f"  share of settings with S* > 1: {np.mean(SS > 1):.4f} ({int((SS > 1).sum())} of {N})")
print(f"  share of settings with T > 1:  {np.mean(T > 1):.4f}")
fig, ax = plt.subplots(figsize=(W, 5.8))
ax.axvline(1, color="#555", lw=2, ls=(0, (5, 4)), zorder=1)
for i, (lab, x) in enumerate(ratios):
    m, lo, hi = q(x)
    colr = POOR if m < 1 else RICH
    y = len(ratios) - 1 - i
    ax.plot([lo, hi], [y, y], color=colr, lw=4, solid_capstyle="butt")
    for e in (lo, hi):
        ax.plot([e, e], [y - .12, y + .12], color=colr, lw=3)
    ax.plot(m, y, "o", color=colr, ms=15, mec="white", mew=2, zorder=5)
    ax.text(m, y + .28, f"{m:.2f}", ha="center", va="bottom", fontsize=17, fontweight="bold", color=colr,
            bbox=dict(fc="white", ec="none", pad=1.5), zorder=6)
ax.set_yticks(range(len(ratios)))
ax.set_yticklabels([r[0] for r in ratios][::-1], fontsize=14)
ax.set_xlim(0.6, 2.4); ax.set_ylim(-.6, len(ratios) - .3)
ax.text(1.01, -.55, "1 = parity", fontsize=13, color="#555", ha="left", va="bottom")
ax.set_xlabel("Rich-to-poor ratio of selective-proxy rates", fontsize=16, labelpad=8)
style(ax)
fig.suptitle("Rich-to-poor ratios by what is held equal", fontsize=18, fontweight="bold", x=0.02, ha="left", y=0.97)
fig.text(0.02, 0.895, f"Median and 5th to 95th percentile, {N} fitted settings", fontsize=14, color="#4a5a66", ha="left")
fig.text(0.02, 0.855, "S is shown by thirds of DYN_COMP (how much early skill compounds)", fontsize=14, color="#4a5a66", ha="left")
fig.subplots_adjust(left=0.26, right=0.95, top=0.80, bottom=0.17)
save(fig, "fitted-figure-2.png")

# ---- Figure 3: rates by DECAY band
D, P, R = col("DECAY"), col("fit_poor40"), col("fit_rich40")
bands = [("DECAY < 0.3", D < 0.3), ("0.3 to 0.6", (D >= 0.3) & (D < 0.6)), ("DECAY ≥ 0.6", D >= 0.6)]
print(f"\nFigure 3 (n={N}): poorer-40 and richer-40 rates by DECAY band, median [5th, 95th], %")
fig, ax = plt.subplots(figsize=(W, 5.6))
off = 0.14
for i, (lab, mask) in enumerate(bands):
    n = int(mask.sum())
    for series, x, colr, dx, nm in ((P, P, POOR, -off, "poorer"), (R, R, RICH, off, "richer")):
        m, lo, hi = [100 * v for v in q(x[mask])]
        print(f"  {lab:12s} n={n:3d} {nm:6s} {m:5.1f} [{lo:5.1f}, {hi:5.1f}]")
        xx = i + dx
        ax.plot([xx, xx], [lo, hi], color=colr, lw=4, solid_capstyle="butt")
        for e in (lo, hi):
            ax.plot([xx - .05, xx + .05], [e, e], color=colr, lw=3)
        ax.plot(xx, m, "o", color=colr, ms=14, mec="white", mew=2, zorder=5)
        ax.text(xx + (-0.09 if dx < 0 else 0.09), m, f"{m:.1f}", ha="right" if dx < 0 else "left",
                va="center", fontsize=15, fontweight="bold", color=colr)
ax.set_xticks(range(len(bands)))
ax.set_xticklabels([f"{b[0]}\nn = {int(b[1].sum())}" for b in bands], fontsize=15)
ax.set_xlim(-.6, len(bands) - .4); ax.set_ylim(40, 100)
ax.set_yticks(range(40, 101, 10)); ax.set_yticklabels([f"{t}%" for t in range(40, 101, 10)])
ax.set_ylabel("Reach the selective proxy", fontsize=16, labelpad=8)
ax.set_xlabel("Assumed fade-out of early advantage (DECAY)", fontsize=16, labelpad=8)
style(ax, xgrid=False); ax.yaxis.grid(True, color=GRID, lw=1.2)
ax.plot([], [], "o", color=POOR, ms=12, label="Poorer 40%")
ax.plot([], [], "o", color=RICH, ms=12, label="Richer 40%")
ax.legend(loc="lower right", fontsize=15, frameon=False, bbox_to_anchor=(1.0, 0.0))
fig.suptitle("Rates by assumed fade-out, top tenth of ability", fontsize=18, fontweight="bold", x=0.02, ha="left", y=0.97)
fig.text(0.02, 0.885, f"Median and 5th to 95th percentile, {N} fitted settings", fontsize=14, color="#4a5a66", ha="left")
fig.subplots_adjust(left=0.14, right=0.97, top=0.81, bottom=0.21)
save(fig, "fitted-figure-3.png")

# ---- extra checks quoted in the paper text
rich_gap = np.median(R - P) * 100
print(f"\nMedian of per-setting gap (rich40 - poor40): {rich_gap:.1f} pp; "
      f"difference of medians: {100*np.median(R) - 100*np.median(P):.1f} pp")
