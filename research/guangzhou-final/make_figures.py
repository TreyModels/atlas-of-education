"""Paper figures from saved files only. Palette: dataviz reference slots 1-2 (#257de0, #f47230), validated (light).
fig1_gates.png  able local pupils passing each gate, poorer vs richer (sorting_losses_rev26_summary.json)
fig2_sobol.png  total-effect indices for S, ten largest, 5-95% bootstrap (final_sobol_summary.json)
"""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

H = Path(__file__).resolve().parent; R = H.parent; OUT = H / 'figures'; OUT.mkdir(exist_ok=True)
BLUE, ORANGE, INK, INK2, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': INK2,
                     'xtick.color': INK2, 'ytick.color': INK2, 'axes.spines.top': False, 'axes.spines.right': False})

# Inputs with no measurement behind them (Appendix A status "Open guess"); DECAY has only a one-year US anchor at one end.
OPEN = {'HOME', 'DYN_COMP', 'NOISE', 'TEACH_ZONE', 'HOME_FADE_RATIO', 'HOME_HS', 'BOARD_HOME', 'GROW', 'TAL_WEALTH',
        'MINBAN_PEN', 'NH_WEALTH', 'FT_EFF', 'KG_ACC_GAP', 'NONHUKOU', 'RHO_DEMAND', 'ART_SHARE', 'ART_BONUS', 'HK_SHARE', 'HK_BONUS'}
LABEL = {'DECAY': 'Fade of early advantage', 'DYN_COMP': 'Compounding of skill at 15', 'HOME': 'Home contribution',
         'NOISE': 'Exam-day luck', 'TEACH_ZONE': 'Neighbourhood teacher gap', 'HOME_FADE_RATIO': 'Home vs school fade',
         'GROW': 'Senior-high learning', 'TAL_WEALTH': 'Ability–wealth link', 'SCHOOL_VA': 'School value added',
         'TEACH_SD': 'Teacher quality spread', 'ACAD': 'Academic places', 'ZB_FLOOR': 'Quota score floor',
         'ZHIBIAO': 'Quota share of elite places', 'HOME_HS': 'Home help, day pupils', 'BOARD_HOME': 'Home help, boarders',
         'PEER': 'Top-band peer premium', 'TOP_TEACH': 'Top-band teaching', 'NONHUKOU': 'Non-local share', 'QUOTA': 'Non-local cap',
         'POST_EFF': 'Senior-high tutoring effect', 'PRE_EFF': 'Pre-zhongkao tutoring effect', 'INSURE': 'Fear-of-falling demand',
         'MINBAN_PEN': 'Private junior-school penalty', 'NH_WEALTH': 'Non-local wealth gap', 'FT_EFF': 'Full-time prep effect',
         'BAN_RED': '2021 restriction', 'REBAND_PERF': 'Re-sorting on results', 'HOL_SHARE': 'Holiday tutoring'}


def fig1():
    s = json.loads((R / 'guangzhou-revision-2.6/sorting_losses_rev26_summary.json').read_text())['stats']
    m = lambda k: 100 * s[k]['median']
    gates = ['Reach academic\nsenior high', 'Enter an elite\nsenior high', 'Reach a selective\nuniversity place']
    poor = [100 - m('offacad_local_poor'), m('elite_local_poor'), m('uni_local_poor')]
    rich = [100 - m('offacad_local_rich'), m('elite_local_rich'), m('uni_local_rich')]
    fig, ax = plt.subplots(figsize=(7, 3.8), dpi=200)
    w = 0.36; x = range(3)
    for off, vals, col, name in ((-w / 2 - 0.01, poor, ORANGE, 'Poorer 40% of local families'), (w / 2 + 0.01, rich, BLUE, 'Richer 40% of local families')):
        bars = ax.bar([i + off for i in x], vals, w, color=col, label=name, edgecolor='white', linewidth=1)
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f'{v:.1f}%', ha='center', va='bottom', color=INK, fontsize=9)
    ax.set_xticks(list(x)); ax.set_xticklabels(gates, color=INK)
    ax.set_ylim(0, 112); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_ylabel('Able local pupils (%)')
    ax.yaxis.grid(True, color=GRID, linewidth=0.6); ax.set_axisbelow(True)
    ax.legend(frameon=False, loc='upper right', fontsize=9, ncol=2, bbox_to_anchor=(1, 1.08))
    fig.tight_layout(); fig.savefig(OUT / 'fig1_gates.png'); plt.close(fig)


def fig2():
    p = H / 'final_sobol_summary.json'
    if not p.exists():
        print('fig2 skipped: no final_sobol_summary.json'); return
    rk = json.loads(p.read_text())['outcomes']['S']['ranking']
    top = list(rk.items())[:10][::-1]
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=200)
    for i, (k, v) in enumerate(top):
        unmeasured = k in OPEN
        ax.barh(i, 100 * v['total'], 0.62, color=BLUE, hatch='////' if unmeasured else None, edgecolor='white', linewidth=0.8)
        ax.plot([100 * v['total_p05'], 100 * v['total_p95']], [i, i], color=INK, linewidth=1)
        ax.text(100 * v['total_p95'] + 0.6, i, f"{100 * v['total']:.0f}%", va='center', fontsize=9, color=INK)
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels([LABEL.get(k, k) + (' *' if k in OPEN else '') for k, _ in top], color=INK)
    ax.set_xlabel('Share of variation in the equal-score measure S (total-effect index, %)')
    ax.xaxis.grid(True, color=GRID, linewidth=0.6); ax.set_axisbelow(True)
    ax.text(1.0, -0.16, '* hatched: no measurement behind the input (Appendix A, "Open guess")', transform=ax.transAxes,
            ha='right', fontsize=8, color=INK2)
    fig.tight_layout(); fig.savefig(OUT / 'fig2_sobol.png'); plt.close(fig)


if __name__ == '__main__':
    fig1(); fig2(); print('figures written to', OUT)
