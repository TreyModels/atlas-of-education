"""Paper figures 2-5 (9 December 2026 draft), drawn from saved model outputs only; no model is run here.

Palette: one accent (teal #007a70) for the group the paper is about, neutral grey (#a9adb4) for the comparison.
Validated with the dataviz validator (light): CVD dE 19.6, normal-vision dE 24.3; the grey is below 3:1 contrast,
so every grey mark carries a visible value label. Each chart's legend says what its whiskers or bands measure.

fig2_gates.png   able local pupils passing each gate, poorer vs richer 40%  (revision-2.6 sorting_losses summary)
fig3_stages.png  richer-poorer skill gap by source at 15 and 18           (guangzhou-final/final_stages.json)
fig4_sobol.png   total-effect indices for S, ten largest                   (guangzhou-final/final_sobol_summary.json)
fig5_rungs.png   share of able pupils ranking within the top t% on the gaokao, poorest vs richest tenth
                 (guangzhou-decile-destinations/decile_destinations.csv)
"""
import csv, json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

H = Path(__file__).resolve().parent; R = H.parent; OUT = H / 'figures'; OUT.mkdir(exist_ok=True)
TEAL, GREY, DARK, INK, INK2, GRID = '#007a70', '#a9adb4', '#5f6670', '#1f2328', '#5f6670', '#e3e5e8'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': INK2,
                     'xtick.color': INK2, 'ytick.color': INK2, 'axes.spines.top': False, 'axes.spines.right': False,
                     'savefig.dpi': 300, 'savefig.bbox': 'tight'})
WHISK = dict(color=INK, linewidth=1.1)
RANGE342 = Line2D([], [], color=INK, linewidth=1.1, marker='|', markersize=9, label='Line: 5th–95th percentile across the 342 settings')

OPEN = {'HOME', 'DYN_COMP', 'NOISE', 'TEACH_ZONE', 'HOME_FADE_RATIO', 'HOME_HS', 'BOARD_HOME', 'GROW', 'TAL_WEALTH',
        'MINBAN_PEN', 'NH_WEALTH', 'FT_EFF', 'KG_ACC_GAP', 'NONHUKOU', 'RHO_DEMAND', 'ART_SHARE', 'ART_BONUS', 'HK_SHARE', 'HK_BONUS'}
LABEL = {'DECAY': 'Fade-out of early advantage', 'DYN_COMP': 'Compounding of skill at 15', 'NOISE': 'Examination-day luck',
         'HOME': 'Home contribution by 15', 'TAL_WEALTH': 'Ability–wealth link', 'TEACH_ZONE': 'Neighbourhood teacher gap',
         'HOME_FADE_RATIO': 'Home vs. school fade rate', 'ART_SHARE': 'Art-route share', 'TEACH_SD': 'Teacher quality spread',
         'HK_SHARE': 'Hong Kong-route share'}


def tick_whisker(ax, x, lo, hi, cap=0.05):
    ax.plot([x, x], [lo, hi], **WHISK)
    for y in (lo, hi):
        ax.plot([x - cap, x + cap], [y, y], **WHISK)


def fig2():
    s = json.loads((R / 'guangzhou-revision-2.6/sorting_losses_rev26_summary.json').read_text())['stats']
    get = lambda k, f=lambda v: 100 * v: (f(s[k]['median']), f(s[k]['p05']), f(s[k]['p95']))
    inv = lambda v: 100 - 100 * v
    gates = ['Reach academic\nsenior high', 'Enter an elite\nsenior high', 'Reach a selective\nuniversity place']
    groups = []
    for tag, col, name in (('poor', TEAL, 'Poorer 40% of local families'), ('rich', GREY, 'Richer 40% of local families')):
        m, lo, hi = get(f'offacad_local_{tag}', inv)
        vals = [(m, hi, lo), get(f'elite_local_{tag}'), get(f'uni_local_{tag}')]  # off-academic inverted: p95 -> low end
        groups.append((col, name, vals))
    fig, ax = plt.subplots(figsize=(7.1, 4.0))
    w = 0.34
    for j, (col, name, vals) in enumerate(groups):
        off = (-0.5 + j) * (w + 0.03)
        for i, (m, lo, hi) in enumerate(vals):
            ax.bar(i + off, m, w, color=col, edgecolor='white', linewidth=1, label=name if i == 0 else None)
            tick_whisker(ax, i + off, lo, hi)
            ax.text(i + off, max(m, hi) + 2, f'{m:.1f}%', ha='center', va='bottom', color=INK, fontsize=9, fontweight='bold')
    ax.set_xticks(range(3)); ax.set_xticklabels(gates, color=INK)
    ax.set_ylim(0, 112); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_ylabel('Able local pupils (%)')
    ax.yaxis.grid(True, color=GRID, linewidth=0.6); ax.set_axisbelow(True)
    h, l = ax.get_legend_handles_labels()
    ax.legend(handles=h + [RANGE342], frameon=False, fontsize=8.5, ncol=3, loc='upper center', bbox_to_anchor=(0.5, -0.16))
    fig.savefig(OUT / 'fig2_gates.png'); plt.close(fig)


def fig3():
    s = json.loads((R / 'guangzhou-final/final_stages.json').read_text())
    cats = [('Kindergarten', 'nokg', 'nokg'), ('Home\n(to 15)', 'nohome', 'nohome'), ('Junior\nteachers', 'nozone', 'nozone'),
            ('Pre-15\ntutoring', 'nopre', 'nopre'), ('SH school\n& peers', None, 'noschool'), ('Home in\nSH', None, 'nohomehs'),
            ('SH\ntutoring', None, 'nopost'), ('Full-time\nprep', None, 'noft'), ('Art & HK\nroutes', None, 'noroutes'),
            ('Total\ngap', 'TOTAL', 'TOTAL')]
    fig, ax = plt.subplots(figsize=(9.4, 4.8))
    w = 0.26

    def bar(x, q, col, hollow=False, label=None, bold=False):
        v, lo, hi = q['median'], q['p05'], q['p95']
        if hollow:
            ax.bar(x, v, w, color='white', edgecolor=DARK, linewidth=1.2, hatch='///', label=label)
        else:
            ax.bar(x, v, w, color=col, edgecolor='white', linewidth=0.8, label=label)
        tick_whisker(ax, x, lo, hi, cap=0.06)
        if v >= 0.05:  # rotated, just above the whisker, so neighbouring labels never collide
            ax.text(x, hi + 0.012, f'{v:.2f}', ha='center', va='bottom', rotation=90, fontsize=8, color=INK,
                    fontweight='bold' if bold else None)

    seen = set()
    def once(k, lab):
        if k in seen: return None
        seen.add(k); return lab
    L15, L18, LNB = 'At age 15 (zhongkao)', 'At age 18 (gaokao, before exam-day luck)', 'At age 15, without the 2021 tutoring restriction'
    for i, (lab, a15, a18) in enumerate(cats):
        if a15 == 'TOTAL':
            bar(i - w - 0.02, s['gap15_before_restriction'], None, hollow=True, label=once('nb', LNB), bold=True)
            bar(i, s['gap15'], TEAL, label=once('15', L15), bold=True)
            bar(i + w + 0.02, s['gap18'], GREY, label=once('18', L18), bold=True)
            continue
        if a15:
            if a15 == 'nopre':
                bar(i - w - 0.02, s['pre_tutoring_before_restriction_g15'], None, hollow=True, label=once('nb', LNB))
            bar(i, s['by15'][a15], TEAL, label=once('15', L15))
        bar(i + w + 0.02 if a15 else i, s['by18'][a18], GREY, label=once('18', L18))
    ax.axvline(4.5 - 1.0 + 0.05, color=GRID, linewidth=1.2, linestyle='--')
    ax.text(1.5, 0.95, 'Built before the zhongkao', ha='center', color=INK2, fontsize=10, style='italic')
    ax.text(6.5, 0.95, 'Added in senior high', ha='center', color=INK2, fontsize=10, style='italic')
    ax.set_xticks(range(len(cats))); ax.set_xticklabels([c[0] for c in cats], color=INK, fontsize=9)
    ax.set_ylim(0, 1.0); ax.set_ylabel('Richer minus poorer able pupils (SD of score)')
    ax.yaxis.grid(True, color=GRID, linewidth=0.6); ax.set_axisbelow(True)
    h, l = ax.get_legend_handles_labels()
    order = [l.index(L15), l.index(L18), l.index(LNB)]
    ax.legend(handles=[h[k] for k in order] + [RANGE342], frameon=False, fontsize=8.5, ncol=2, loc='upper center',
              bbox_to_anchor=(0.5, -0.16))
    fig.savefig(OUT / 'fig3_stages.png'); plt.close(fig)


def fig4():
    rk = json.loads((R / 'guangzhou-final/final_sobol_summary.json').read_text())['outcomes']['S']['ranking']
    top = list(rk.items())[:10][::-1]
    fig, ax = plt.subplots(figsize=(7.3, 4.3))
    for i, (k, v) in enumerate(top):
        unmeasured = k in OPEN
        ax.barh(i, 100 * v['total'], 0.6, color=GREY if unmeasured else TEAL, hatch='///' if unmeasured else None,
                edgecolor='white', linewidth=0.8)
        lo, hi = 100 * v['total_p05'], 100 * v['total_p95']
        ax.plot([lo, hi], [i, i], **WHISK)
        for x in (lo, hi):
            ax.plot([x, x], [i - 0.12, i + 0.12], **WHISK)
        ax.text(hi + 0.6, i, f"{100 * v['total']:.1f}%", va='center', fontsize=9, color=INK)
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels([LABEL.get(k, k) + (' *' if k in OPEN else '') for k, _ in top], color=INK)
    ax.set_xlim(0, 30)
    ax.set_xlabel('Share of variation in equal-score parity S (Sobol total-effect index, %)')
    ax.xaxis.grid(True, color=GRID, linewidth=0.6); ax.set_axisbelow(True)
    ax.legend(handles=[Patch(facecolor=GREY, hatch='///', edgecolor='white', label='* Unmeasured in China (swept across a wide prior)'),
                       Patch(facecolor=TEAL, label='Partially anchored in published literature'),
                       Line2D([], [], color=INK, linewidth=1.1, marker='|', markersize=9, label='Line: 5th–95th percentile bootstrap interval')],
              frameon=False, fontsize=8.5, loc='lower right')
    fig.savefig(OUT / 'fig4_sobol.png'); plt.close(fig)


def fig5():
    rows = list(csv.DictReader((R / 'guangzhou-decile-destinations/decile_destinations.csv').open()))
    ts = sorted({float(k[3:8]) for k in rows[0] if k.startswith('cum')})
    fig, ax = plt.subplots(figsize=(7.1, 4.2))
    for g, col, name, lab_dy in (('rich10', GREY, 'Richest tenth of local families (median)', 0), ('poor10', TEAL, 'Poorest tenth of local families (median)', 0)):
        a = 100 * np.array([[float(r[f'cum{t:.3f}_{g}']) for t in ts] for r in rows])
        med, lo, hi = np.median(a, 0), np.quantile(a, .05, 0), np.quantile(a, .95, 0)
        x = 100 * np.array(ts)
        ax.fill_between(x, lo, hi, color=col, alpha=0.22, linewidth=0)
        ax.plot(x, med, color=DARK if g == 'rich10' else col, linewidth=2.2, label=name, solid_capstyle='round')
        for t in (10, 20, 40):
            k = ts.index(t / 100)
            ax.plot(t, med[k], 'o', ms=6.5, color=DARK if g == 'rich10' else col, mec='white', mew=1.5, zorder=5)
            if g == 'rich10':
                if t == 10:
                    ax.text(t - 1.0, med[k] + 3, f'{med[k]:.0f}%', fontsize=9, color=INK, fontweight='bold', ha='right', va='center')
                continue
            ax.text(t + 0.8, med[k] - 9, f'{med[k]:.0f}%', fontsize=9, color=INK, fontweight='bold', va='center')
    for t, lab in ((10, 'Selective\nuniversity\n(top 10%)'), (20, 'One rung down\n(top 20%)'), (40, 'Top 40%')):
        ax.axvline(t, color=GRID, linewidth=1, zorder=0)
        ax.text(t, 106, lab, ha='center', va='bottom', fontsize=8, color=INK2, clip_on=False)
    ax.set_xlim(0, 60); ax.set_ylim(0, 102); ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_xlabel('Gaokao cut-off: top t% of the whole cohort')
    ax.set_ylabel('Able local pupils ranking within the cut-off (%)')
    ax.yaxis.grid(True, color=GRID, linewidth=0.6); ax.set_axisbelow(True)
    h, l = ax.get_legend_handles_labels()
    ax.legend(handles=h[::-1] + [Patch(facecolor=GREY, alpha=0.35, label='Band: 5th–95th percentile across the 342 settings')],
              frameon=False, fontsize=8.5, loc='lower right')
    fig.savefig(OUT / 'fig5_rungs.png'); plt.close(fig)


if __name__ == '__main__':
    fig2(); fig3(); fig4(); fig5(); print('figures written to', OUT)
