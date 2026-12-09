"""Paper figures from saved files only. Palette: dataviz reference slots 1-2 (#257de0, #f47230), validated (light).
fig1_gates.png  able local pupils passing each gate, poorer vs richer (sorting_losses_rev26_summary.json)
fig2_stages.png richer-poorer skill gap by source at 15 and 18 (final_stages.json)
fig3_sobol.png  total-effect indices for S, ten largest, 5-95% bootstrap (final_sobol_summary.json)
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
         'BAN_RED': '2021 restriction', 'ART_SHARE': 'Art-route share', 'HK_SHARE': 'Hong Kong-route share', 'REBAND_PERF': 'Re-sorting on results', 'HOL_SHARE': 'Holiday tutoring'}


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
    fig.tight_layout(); fig.savefig(OUT / 'fig3_sobol.png'); plt.close(fig)


def fig_stages():
    """fig2_stages.png: richer-poorer skill gap among able local pupils, by source, at 15 and at 18 (final_stages.json)."""
    s = json.loads((H / 'final_stages.json').read_text())
    cats = [('Kindergarten', 'nokg', 'nokg'), ('Home\n(to 15)', 'nohome', 'nohome'), ('Junior\nteachers', 'nozone', 'nozone'),
            ('Pre-zhongkao\ntutoring', 'nopre', 'nopre'), ('Senior-high\nschool & peers', None, 'noschool'),
            ('Home in\nsenior high', None, 'nohomehs'), ('Senior-high\ntutoring', None, 'nopost'),
            ('Full-time\npreparation', None, 'noft'), ('Art & HK\nroutes', None, 'noroutes'), ('Total gap', 'TOTAL', 'TOTAL')]
    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=200)
    w = 0.24
    def bar(x, q, col, hatch=None, face=None, top=False):
        v, lo, hi = q['median'], q['p05'], q['p95']
        ax.bar(x, v, w, color=face or col, edgecolor=col if face else 'white', linewidth=1.2 if face else 0.8, hatch=hatch)
        ax.plot([x, x], [lo, hi], color=INK, linewidth=0.9)
        if top:
            ax.text(x - w * 0.27, v - 0.015, f'{v:.2f}', ha='center', va='top', fontsize=7, color=INK if face else 'white', rotation=90)
        elif v >= 0.05:
            ax.text(x + w * 0.55, v, f'{v:.2f}', ha='left', va='center', fontsize=7.5, color=INK)
    for i, (lab, a15, a18) in enumerate(cats):
        if a15 == 'TOTAL':
            bar(i - w, s['gap15_before_restriction'], INK2, face='white', top=True)
            bar(i, s['gap15'], BLUE, top=True); bar(i + w, s['gap18'], ORANGE, top=True)
            continue
        if a15:
            if a15 == 'nopre':
                bar(i - w, s['pre_tutoring_before_restriction_g15'], INK2, face='white')
            bar(i, s['by15'][a15], BLUE)
        bar(i + w if a15 else i, s['by18'][a18], ORANGE)
    ax.axvline(3.55, color=GRID, linewidth=1)
    ax.text(1.5, 0.8, 'Built before the zhongkao', ha='center', color=INK2, fontsize=9)
    ax.text(6.5, 0.8, 'Added in senior high', ha='center', color=INK2, fontsize=9)
    ax.set_xticks(range(len(cats))); ax.set_xticklabels([c[0] for c in cats], color=INK, fontsize=8)
    ax.set_ylim(0, 0.9); ax.set_ylabel('Richer minus poorer able pupils (SD of score)')
    ax.yaxis.grid(True, color=GRID, linewidth=0.6); ax.set_axisbelow(True)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(facecolor=BLUE, label='At 15 (zhongkao)'), Patch(facecolor=ORANGE, label='At 18 (gaokao, before exam-day luck)'),
                       Patch(facecolor='white', edgecolor=INK2, label='At 15, without the 2021 restriction')],
              frameon=False, fontsize=8, loc='upper center', bbox_to_anchor=(0.5, -0.17), ncol=3)
    fig.tight_layout(); fig.savefig(OUT / 'fig2_stages.png'); plt.close(fig)


if __name__ == '__main__':
    fig1(); fig_stages(); fig2(); print('figures written to', OUT)
