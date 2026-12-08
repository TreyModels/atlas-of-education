#!/usr/bin/env python3
"""Revision 2.5 results plots (CPU only; never edits repo code, no GPU).

Reads, read-only, from the Revision 2.5 working directory:
  rev25_results.csv                  (one row per setting/draw, five paired arms)
  summary_rev25.json                 (summarize_rev25.py output; every headline number)
  sorting_losses_rev25_summary.json  (sorting_losses_rev25.py output)
and writes PNG figures plus manifest.json into --out (default /root/autodl-tmp/r25_plots).

The only heavy step is a bootstrap of the median paired change (multiprocessing,
one BLAS thread per worker); plotting itself is light and runs on one thread.
"""
import os

# One BLAS/OpenMP thread per worker: we parallelise across settings, not inside BLAS.
for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ.setdefault(_k, '1')

import argparse
import datetime as dt
import hashlib
import json
import platform
import sys
import traceback
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ARMS = ('baseline', 'income', 'kg', 'kg_poor', 'rev25')
ARMS_NONBASE = ('income', 'kg', 'kg_poor', 'rev25')
LABEL = {
    'baseline': 'baseline (2.4 inputs)',
    'income': 'income recalibrated',
    'kg': 'kindergarten head start',
    'kg_poor': 'kindergarten, poor channel',
    'rev25': 'rev25 (income + kindergarten)',
}
SHORT = {'baseline': 'baseline', 'income': 'income', 'kg': 'kg',
         'kg_poor': 'kg_poor', 'rev25': 'rev25'}
COLOR = {
    'baseline': '#4d4d4d', 'income': '#1f77b4', 'kg': '#2ca02c',
    'kg_poor': '#9467bd', 'rev25': '#d62728',
}
METRICS = ('S', 'Sstar')
METRIC_LABEL = {
    'S': 'S  (rich:poor university-attendance ratio at equal zhongkao score)',
    'Sstar': 'Sstar  (same ratio holding zhongkao score *and* latent ability)',
}
METRIC_TITLE = {'S': 'S', 'Sstar': 'Sstar'}


# ---------------------------------------------------------------- utilities
def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def qstats(x):
    """median, p05, p95, n for a finite-only sample."""
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    if x.size == 0:
        return {'median': None, 'p05': None, 'p95': None, 'n': 0}
    return {'median': float(np.median(x)),
            'p05': float(np.quantile(x, 0.05)),
            'p95': float(np.quantile(x, 0.95)),
            'n': int(x.size)}


def screen_block(summary, thr):
    """summary_rev25.json keys screens by str(float) (e.g. '0.9'); match numerically."""
    for k, v in summary['by_screen'].items():
        if abs(float(k) - thr) < 1e-9:
            return v
    raise KeyError(f'screen {thr} not in {list(summary["by_screen"])}')


def accepted_rows(df, arm, thr):
    m = (df['local_demand'] < thr) & (df[f'{arm}_accepted'] == 1)
    return df[m]


def deltas(df, arm, metric):
    x = df[f'{arm}_{metric}'].to_numpy(float) - df[f'baseline_{metric}'].to_numpy(float)
    return x[np.isfinite(x)]


def _boot_median_ci(task):
    """One bootstrap task: resample settings with replacement, return median CI."""
    vals, n_boot, seed = task
    rng = np.random.default_rng(seed)
    n = vals.size
    meds = np.empty(n_boot)
    for b in range(n_boot):
        meds[b] = np.median(vals[rng.integers(0, n, n)])
    return float(np.quantile(meds, 0.025)), float(np.quantile(meds, 0.975))


def _style():
    plt.rcParams.update({
        'figure.dpi': 130, 'savefig.dpi': 130, 'savefig.bbox': 'tight',
        'axes.titlesize': 10.5, 'axes.labelsize': 9.5,
        'xtick.labelsize': 8.5, 'ytick.labelsize': 8.5,
        'legend.fontsize': 8.5, 'axes.grid': True, 'grid.alpha': 0.25,
        'axes.axisbelow': True, 'figure.facecolor': 'white',
    })


def save(fig, out_dir, name):
    p = Path(out_dir) / name
    fig.savefig(p)
    plt.close(fig)
    return p


def violin(ax, samples, positions, colors, widths=0.8):
    clean = [np.asarray(s, float)[np.isfinite(np.asarray(s, float))] for s in samples]
    keep = [(k, c) for k, (c, s) in enumerate(zip(clean, samples)) if np.size(s) > 1]
    if not keep:
        return []
    parts = ax.violinplot([clean[k] for k, _ in keep], positions=[positions[k] for k, _ in keep],
                          widths=widths, showmedians=True, showextrema=False)
    for body, (k, _) in zip(parts['bodies'], keep):
        body.set_facecolor(colors[k])
        body.set_edgecolor('black')
        body.set_linewidth(0.5)
        body.set_alpha(0.75)
    if 'cmedians' in parts:
        parts['cmedians'].set_color('crimson')
        parts['cmedians'].set_linewidth(1.4)
    return parts


# ---------------------------------------------------------------- figures
def fig_accepted(df, summary, thr, out_dir, boot):
    """01: accepted counts per arm at the main screen."""
    d = screen_block(summary, thr)
    counts = [int(d['accepted'][a]) for a in ARMS]
    screened = int(d['screened_in'])
    n_draws = int(summary['n_draws'])
    fig, ax = plt.subplots(figsize=(8.6, 5.0))
    bars = ax.bar(range(len(ARMS)), counts, color=[COLOR[a] for a in ARMS],
                  edgecolor='black', linewidth=0.7, width=0.66)
    for b, c in zip(bars, counts):
        ax.text(b.get_x() + b.get_width() / 2, c, f'{c}\n({100 * c / screened:.1f}% of screened-in)',
                ha='center', va='bottom', fontsize=8.5)
    ax.set_xticks(range(len(ARMS)), [LABEL[a] for a in ARMS], rotation=12, ha='right')
    ax.set_ylabel('settings accepted')
    ax.set_ylim(0, max(counts) * 1.30 + 1)
    ax.set_title(f'Accepted settings per arm at the {thr:.2f} local-admission screen\n'
                 f'{screened:,} of {n_draws:,} settings screened in; acceptance is '
                 f'recomputed per arm against the same eight targets')
    return save(fig, out_dir, 'fig01_accepted_counts_090.png'), {
        'title': 'Accepted settings per arm at the 0.90 screen',
        'shows': ['bar chart: number of accepted settings for baseline, income, kg, kg_poor, rev25',
                  'labels give count and % of screened-in settings'],
        'inputs': ['summary_rev25.json'],
        'data': {'screened_in': screened, 'accepted': dict(zip(ARMS, counts)),
                 'n_draws': n_draws},
    }


def fig_paired(df, summary, thr, out_dir):
    """02: paired change in S and Sstar among baseline-accepted settings."""
    base = accepted_rows(df, 'baseline', thr)
    fig, axes = plt.subplots(2, len(ARMS_NONBASE), figsize=(16.0, 7.4), sharey='row')
    per_arm = {}
    for j, arm in enumerate(ARMS_NONBASE):
        for i, m in enumerate(METRICS):
            ax = axes[i, j]
            x = deltas(base, arm, m)
            st = qstats(x)
            ax.hist(x, bins=36, color=COLOR[arm], alpha=0.85, edgecolor='white', linewidth=0.3)
            ax.axvline(st['median'], color='crimson', linewidth=1.6)
            ax.axvline(st['p05'], color='crimson', linewidth=0.8, linestyle='--')
            ax.axvline(st['p95'], color='crimson', linewidth=0.8, linestyle='--')
            ax.axvline(0.0, color='black', linewidth=0.9)
            ax.text(0.02, 0.97,
                    f"median {st['median']:+.4f}\np05 {st['p05']:+.4f}  p95 {st['p95']:+.4f}\nn={st['n']}",
                    transform=ax.transAxes, va='top', ha='left', fontsize=7.8,
                    bbox=dict(boxstyle='round,pad=0.25', fc='white', ec='0.7', lw=0.5))
            ax.set_title(f'{SHORT[arm]}  |  Δ{METRIC_TITLE[m]}')
            if j == 0:
                ax.set_ylabel('settings')
            if i == 1:
                ax.set_xlabel(f'change in {m} vs baseline (paired, same draw/seed)')
            per_arm.setdefault(arm, {})[m] = st
    fig.suptitle(f'Distribution of paired changes in S and Sstar ({thr:.2f} screen)\n'
                 f'among the {len(base):,} settings the BASELINE accepts; dashed = p05/p95, red = median, black = no change',
                 fontsize=11.5)
    fig.tight_layout(rect=(0, 0, 1, 0.90))
    return save(fig, out_dir, 'fig02_paired_changes_S_Sstar.png'), {
        'title': 'Distribution of paired changes in S and Sstar among baseline-accepted settings',
        'shows': ['2x4 panel of histograms: rows = S / Sstar; columns = income, kg, kg_poor, rev25',
                  'each panel annotates median, p05, p95, n; red line = median, black = zero change'],
        'inputs': ['rev25_results.csv', 'summary_rev25.json'],
        'data': per_arm,
    }


def fig_income(df, summary, thr, out_dir):
    """03: income recalibration - levels and distribution shift."""
    base = accepted_rows(df, 'baseline', thr)
    inc = accepted_rows(df, 'income', thr)
    d = screen_block(summary, thr)
    fig, axes = plt.subplots(2, 2, figsize=(12.4, 8.2))
    lv = {}
    for i, m in enumerate(METRICS):
        ax = axes[i, 0]
        samples = [base[f'baseline_{m}'].to_numpy(float), inc[f'income_{m}'].to_numpy(float)]
        colors = [COLOR['baseline'], COLOR['income']]
        violin(ax, samples, [1, 2], colors)
        for k, (arm, col) in enumerate(zip(('baseline', 'income'),
                                           (f'baseline_{m}', f'income_{m}'))):
            st = qstats(df.loc[accepted_rows(df, arm, thr).index, col])
            ax.errorbar([k + 1], [st['median']], yerr=[[st['median'] - st['p05']], [st['p95'] - st['median']]],
                        fmt='o', color='black', ms=4, lw=1, capsize=3, zorder=5)
            ax.text(k + 1, st['p95'], f"n={st['n']}\nmed {st['median']:.3f}",
                    ha='center', va='bottom', fontsize=7.8)
            lv.setdefault(m, {})[arm] = st
        ax.set_xticks([1, 2], ['baseline-accepted\nsettings', 'income-accepted\nsettings'])
        ax.set_ylabel(m)
        ax.set_title(f'{m} levels, each arm among its own accepted settings (refit view)')
        ax.margins(y=0.18)
    for i, m in enumerate(METRICS):
        ax = axes[i, 1]
        x = deltas(base, 'income', m)
        st = qstats(x)
        ax.hist(x, bins=34, color=COLOR['income'], alpha=0.85, edgecolor='white', linewidth=0.3)
        ax.axvline(st['median'], color='crimson', linewidth=1.6)
        ax.axvline(0.0, color='black', linewidth=0.9)
        ax.text(0.02, 0.97,
                f"median {st['median']:+.4f}\np05 {st['p05']:+.4f}  p95 {st['p95']:+.4f}\nn={st['n']}",
                transform=ax.transAxes, va='top', ha='left', fontsize=8,
                bbox=dict(boxstyle='round,pad=0.25', fc='white', ec='0.7', lw=0.5))
        ax.set_xlabel(f'change in {m} vs baseline (paired)')
        ax.set_ylabel('settings')
        ax.set_title(f'Distribution shift: income − baseline, Δ{m}')
    fig.suptitle('Income recalibration arm (MED_INCOME 200,000 → 163,000; INC_SIGMA 0.7 → U(0.48,0.58)) — '
                 f'{thr:.2f} screen', fontsize=11.5)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    return save(fig, out_dir, 'fig03_income_recalibration.png'), {
        'title': 'Income-recalibration comparison: baseline vs income arm levels and distribution shift',
        'shows': ['violin + median/p05-p95: S and Sstar levels among each arm\'s own accepted settings',
                  'histograms: paired change (income − baseline) among baseline-accepted settings'],
        'inputs': ['rev25_results.csv', 'summary_rev25.json'],
        'data': {'levels_among_own_accepted': lv,
                 'paired_change_income_minus_baseline': {m: qstats(deltas(base, 'income', m)) for m in METRICS},
                 'summary_own_accepted_medians': {m: {arm: d['levels_among_own_accepted'][arm][m]
                                                      for arm in ('baseline', 'income')} for m in METRICS}},
    }


def fig_kindergarten(df, summary, thr, out_dir):
    """04: kindergarten arms (kg, kg_poor, rev25) vs baseline on S and Sstar."""
    arms = ('baseline', 'kg', 'kg_poor', 'rev25')
    base = accepted_rows(df, 'baseline', thr)
    fig, axes = plt.subplots(2, 2, figsize=(13.0, 8.2))
    lv = {}
    for i, m in enumerate(METRICS):
        ax = axes[i, 0]
        samples = [accepted_rows(df, a, thr)[f'{a}_{m}'].to_numpy(float) for a in arms]
        violin(ax, samples, [1, 2, 3, 4], [COLOR[a] for a in arms])
        for k, a in enumerate(arms):
            st = qstats(samples[k])
            ax.errorbar([k + 1], [st['median']],
                        yerr=[[st['median'] - st['p05']], [st['p95'] - st['median']]],
                        fmt='o', color='black', ms=4, lw=1, capsize=3, zorder=5)
            ax.text(k + 1, st['p95'], f"n={st['n']}\nmed {st['median']:.3f}",
                    ha='center', va='bottom', fontsize=7.6)
            lv.setdefault(m, {})[a] = st
        ax.set_xticks([1, 2, 3, 4], [LABEL[a].replace(' (', '\n(') for a in arms], rotation=10, ha='right')
        ax.set_ylabel(m)
        ax.set_title(f'{m} levels, each arm among its own accepted settings (refit view)')
        ax.margins(y=0.18)
    for i, m in enumerate(METRICS):
        ax = axes[i, 1]
        samples = [deltas(base, a, m) for a in ('kg', 'kg_poor', 'rev25')]
        violin(ax, samples, [1, 2, 3], [COLOR[a] for a in ('kg', 'kg_poor', 'rev25')])
        ds = {}
        for k, a in enumerate(('kg', 'kg_poor', 'rev25')):
            st = qstats(samples[k])
            ds.setdefault(a, st)
            ax.errorbar([k + 1], [st['median']],
                        yerr=[[st['median'] - st['p05']], [st['p95'] - st['median']]],
                        fmt='o', color='black', ms=4, lw=1, capsize=3, zorder=5)
            ax.text(k + 1, st['p95'], f"n={st['n']}\nmed {st['median']:+.4f}",
                    ha='center', va='bottom', fontsize=7.6)
        ax.axhline(0.0, color='black', linewidth=0.9)
        ax.set_xticks([1, 2, 3], [LABEL[a].replace(' (', '\n(') for a in ('kg', 'kg_poor', 'rev25')],
                      rotation=10, ha='right')
        ax.set_ylabel(f'change in {m} vs baseline')
        ax.set_title(f'Paired change in {m} vs baseline (baseline-accepted settings)')
        ax.margins(y=0.20)
        lv.setdefault('paired_change', {})[m] = ds
    fig.suptitle(f'Kindergarten head-start arms at the {thr:.2f} screen: kg, kg_poor and rev25 vs baseline',
                 fontsize=11.5)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    return save(fig, out_dir, 'fig04_kindergarten_arms.png'), {
        'title': 'Kindergarten arms comparison (kg vs kg_poor vs rev25) on S and Sstar',
        'shows': ['violin + median/p05-p95: S and Sstar levels among each arm\'s own accepted settings',
                  'violin: paired change vs baseline among baseline-accepted settings for kg, kg_poor, rev25'],
        'inputs': ['rev25_results.csv', 'summary_rev25.json'],
        'data': lv,
    }


def fig_thresholds(summary, out_dir):
    """05: screen-threshold sensitivity of the paired changes."""
    thrs = (0.85, 0.90, 0.95)
    fig, axes = plt.subplots(1, 3, figsize=(15.6, 5.2))
    data = {}
    for ax, m in zip(axes[:2], METRICS):
        for a in ARMS_NONBASE:
            med, lo, hi = [], [], []
            for t in thrs:
                st = screen_block(summary, t)['paired_change_among_baseline_accepted'][a][m]
                med.append(st['median']); lo.append(st['median'] - st['p05']); hi.append(st['p95'] - st['median'])
            ax.errorbar(thrs, med, yerr=[lo, hi], fmt='o-', color=COLOR[a], label=SHORT[a],
                        lw=1.6, ms=5, capsize=3)
        ax.axhline(0.0, color='black', linewidth=0.9)
        ax.set_xticks(thrs, [f'{t:.2f}' for t in thrs])
        ax.set_xlabel('local-admission screen threshold')
        ax.set_ylabel(f'median Δ{m} vs baseline (p05–p95 whiskers)')
        ax.set_title(f'{m}: paired change among baseline-accepted settings')
        ax.legend(title='arm', loc='best')
        data[m] = {a: {f'{t:.2f}': screen_block(summary, t)['paired_change_among_baseline_accepted'][a][m]
                       for t in thrs} for a in ARMS_NONBASE}
    ax = axes[2]
    for a in ARMS:
        cnt = [screen_block(summary, t)['accepted'][a] for t in thrs]
        ax.plot(thrs, cnt, 'o-', color=COLOR[a], label=SHORT[a], lw=1.6, ms=5)
        for t, c in zip(thrs, cnt):
            ax.annotate(str(c), (t, c), textcoords='offset points', xytext=(0, 4),
                        ha='center', fontsize=7.6, color=COLOR[a])
    ax.set_xticks(thrs, [f'{t:.2f}' for t in thrs])
    ax.set_xlabel('local-admission screen threshold')
    ax.set_ylabel('settings accepted')
    ax.set_title('Accepted settings per arm by screen threshold')
    ax.legend(loc='best')
    fig.suptitle('Screen-threshold sensitivity, 0.85 / 0.90 / 0.95 (paired change among baseline-accepted; '
                 'the baseline-accepted set itself differs by threshold)', fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    return save(fig, out_dir, 'fig05_screen_threshold_sensitivity.png'), {
        'title': 'Screen-threshold sensitivity (0.85/0.90/0.95) of the paired changes',
        'shows': ['line plots with p05-p95 whiskers: median ΔS and ΔSstar for income/kg/kg_poor/rev25 vs threshold',
                  'line plots: accepted settings per arm vs threshold'],
        'inputs': ['summary_rev25.json'],
        'data': data,
    }


def fig_sorting(path, out_dir):
    """06: sorting-losses bars (able poorer vs richer reaching a selective university; luck shares)."""
    s = json.loads(Path(path).read_text())
    st = s['stats']
    def bar(ax, keys, labels, colors, title, ylabel):
        vals, errs_lo, errs_hi, present = [], [], [], []
        for k in keys:
            if k in st:
                vals.append(st[k]['median']); errs_lo.append(st[k]['median'] - st[k]['p05'])
                errs_hi.append(st[k]['p95'] - st[k]['median']); present.append(k)
        if not present:
            ax.text(0.5, 0.5, 'no matching keys in summary', transform=ax.transAxes, ha='center')
            return {}
        idx = np.arange(len(present))
        ax.bar(idx, vals, color=colors[:len(present)], edgecolor='black', linewidth=0.6, width=0.62)
        ax.errorbar(idx, vals, yerr=[errs_lo, errs_hi], fmt='none', ecolor='black', capsize=3, lw=1)
        for i, v in zip(idx, vals):
            ax.text(i, v, f'{v:.3f}', ha='center', va='bottom', fontsize=8.2)
        ax.set_xticks(idx, [labels[keys.index(k)] for k in present], rotation=18, ha='right')
        ax.set_ylabel(ylabel)
        ax.set_title(title)
        ax.margins(y=0.20)
        return {k: st[k] for k in present}

    fig, axes = plt.subplots(1, 3, figsize=(16.4, 5.6))
    d1 = bar(axes[0],
             ['uni_local', 'uni_local_poor', 'uni_local_rich',
              'uni_given_acad_local_poor', 'uni_given_acad_local_rich'],
             ['all able\nlocal', 'able local\npoorer 40%', 'able local\nricher 40%',
              'poorer, on\nacademic track', 'richer, on\nacademic track'],
             ['#4d4d4d', '#9467bd', '#1f77b4', '#9467bd', '#1f77b4'],
             'Able pupils reaching a selective university\n(median over rev25-accepted settings)',
             'share reaching a selective place')
    d2 = bar(axes[1],
             ['gk_noise_lost_share_of_able_local', 'gk_noise_won_share_of_able_local',
              'noise_lost_share_of_able_local', 'noise_lost_share_of_off_local'],
             ['gaokao luck:\nlost despite\nenough skill', 'gaokao luck:\nplaced only\nby luck',
              'zhongkao noise:\nable, no academic\nplace', 'zhongkao noise:\namong able local\noff academic'],
             ['#d62728', '#ff7f0e', '#2ca02c', '#8c564b'],
             'Luck shares among able local pupils\n(GATE 2 machinery; median, p05–p95 whiskers)',
             'share')
    n = s.get('n_settings', 0)
    axes[0].set_title(axes[0].get_title() + f'\n(n={n} rev25-accepted settings)', fontsize=10)
    by = s.get('by_NOISE_thirds', {})
    order = [k for k in ('third0', 'third1', 'third2') if k in by]
    if order:
        x = np.arange(len(order))
        ax = axes[2]
        for k, lab, col in (('offacad_local', 'off the academic track', '#4d4d4d'),
                            ('noise_lost_share_of_able_local', 'lost to zhongkao noise', '#2ca02c'),
                            ('uni_local', 'reaches a selective place', '#1f77b4')):
            vals = [by[t].get(k, np.nan) for t in order]
            ax.plot(x, vals, 'o-', color=col, label=lab, lw=1.6, ms=5)
        ax.set_xticks(x, [f'{by[t]["noise_range"][0]:.2f}–{by[t]["noise_range"][1]:.2f}' for t in order])
        ax.set_xlabel('exam/noise dispersion switch NOISE (thirds of the accepted range)')
        ax.set_ylabel('median share')
        ax.set_title('Where able local pupils are lost, by NOISE third')
        ax.legend(loc='best')
    fig.suptitle('Sorting losses for the rev25 arm, 0.90 screen (sorting_losses_rev25_summary.json)',
                 fontsize=11.5)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    return save(fig, out_dir, 'fig06_sorting_losses_bars.png'), {
        'title': 'Sorting-losses summary bars: able poorer vs richer reaching a selective university; luck shares',
        'shows': ['bars + p05-p95 whiskers: selective-university reach for able local pupils overall, poorer 40%, richer 40%, and by academic track',
                  'bars: gaokao exam-day luck lost/won shares and zhongkao-noise lost shares',
                  'line plots: offacad_local, zhongkao-noise loss and selective reach by NOISE third'],
        'inputs': ['sorting_losses_rev25_summary.json'],
        'data': {'wealth_groups': d1, 'luck_shares': d2, 'by_NOISE_thirds': by, 'n_settings': n},
    }


# ---------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dir', default='/root/autodl-tmp/work/research/guangzhou-revision-2.5',
                    help='Revision 2.5 working directory (inputs)')
    ap.add_argument('--out', default='/root/autodl-tmp/r25_plots', help='output directory')
    ap.add_argument('--thr', type=float, default=0.90, help='main screen threshold')
    ap.add_argument('--workers', type=int, default=22, help='bootstrap workers')
    ap.add_argument('--boot', type=int, default=2000, help='bootstrap replicates per median')
    ap.add_argument('--skip-boot', action='store_true', help='skip the bootstrap (fast mode)')
    args = ap.parse_args(argv)

    _style()
    src = Path(args.dir)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    csv_path = src / 'rev25_results.csv'
    summ_path = src / 'summary_rev25.json'
    sort_path = src / 'sorting_losses_rev25_summary.json'
    for p in (csv_path, summ_path):
        if not p.exists():
            sys.exit(f'ERROR: missing required input {p}')
    print('reading', csv_path, flush=True)
    df = pd.read_csv(csv_path, low_memory=False)
    summary = json.loads(summ_path.read_text())
    print(f'rows={len(df)} cols={len(df.columns)} screen={args.thr}', flush=True)
    if 'error' in df.columns and df['error'].astype(str).str.strip().replace('nan', '').str.len().gt(0).any():
        bad = df.loc[df['error'].astype(str).str.strip().replace('nan', '').str.len().gt(0), 'draw'].tolist()
        print(f'WARNING: {len(bad)} draws carry an error string: {bad[:10]}', flush=True)

    base = accepted_rows(df, 'baseline', args.thr)
    print(f'baseline-accepted at {args.thr}: {len(base)}', flush=True)
    if len(base) == 0:
        sys.exit('ERROR: no baseline-accepted settings; is the CSV the final merged file?')

    # ---- the one heavy step: bootstrap CIs for the median paired change (22 workers)
    boots = {}
    boot_meta = {'B': args.boot, 'workers': args.workers, 'method': 'settings resampled with replacement; median; 95% percentile CI',
                 'env': {k: os.environ.get(k) for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS')}}
    if not args.skip_boot:
        tasks, keys = [], []
        for a in ARMS_NONBASE:
            for m in METRICS:
                vals = deltas(base, a, m)
                if vals.size:
                    tasks.append((vals, args.boot, 12345 + len(tasks)))
                    keys.append((a, m))
        t0 = dt.datetime.now()
        with ProcessPoolExecutor(max_workers=min(args.workers, max(1, len(tasks)))) as pool:
            for (a, m), (lo, hi) in zip(keys, pool.map(_boot_median_ci, tasks, chunksize=1)):
                boots.setdefault(a, {})[m] = {'ci95_lo': lo, 'ci95_hi': hi}
        boot_meta['seconds'] = round((dt.datetime.now() - t0).total_seconds(), 2)
        boot_meta['tasks'] = len(tasks)
        print('bootstrap done in', boot_meta['seconds'], 's', flush=True)

    figures, errors = [], {}
    plan = [
        ('fig01', lambda: fig_accepted(df, summary, args.thr, out, boots)),
        ('fig02', lambda: fig_paired(df, summary, args.thr, out)),
        ('fig03', lambda: fig_income(df, summary, args.thr, out)),
        ('fig04', lambda: fig_kindergarten(df, summary, args.thr, out)),
        ('fig05', lambda: fig_thresholds(summary, out)),
    ]
    if sort_path.exists():
        plan.append(('fig06', lambda: fig_sorting(sort_path, out)))
    else:
        errors['sorting_losses'] = f'missing input {sort_path} (figure 06 skipped)'
        print('WARNING:', errors['sorting_losses'], flush=True)
    for name, fn in plan:
        try:
            p, meta = fn()
            meta['file'] = str(p)
            meta['bytes'] = p.stat().st_size
            if name in ('fig02', 'fig03', 'fig04'):
                meta['bootstrap_ci95_median_paired_change'] = boots
            figures.append(meta)
            print('wrote', p, p.stat().st_size, 'bytes', flush=True)
        except Exception:
            errors[name] = traceback.format_exc()
            print(f'ERROR in {name}:\n{errors[name]}', flush=True)

    d = screen_block(summary, args.thr)
    manifest = {
        'generated_at': dt.datetime.now().astimezone().isoformat(),
        'host': platform.node(),
        'python': sys.version.split()[0],
        'numpy': np.__version__, 'pandas': pd.__version__, 'matplotlib': matplotlib.__version__,
        'mode': 'CPU only (matplotlib Agg + multiprocessing bootstrap); no GPU, no repo edits',
        'threads': {'bootstrap_workers': args.workers, 'omp_threads_per_worker': os.environ.get('OMP_NUM_THREADS')},
        'screen_threshold_main': args.thr,
        'inputs': {
            'rev25_results.csv': {'path': str(csv_path), 'bytes': csv_path.stat().st_size,
                                  'sha256': sha256(csv_path), 'rows': int(len(df)),
                                  'cols': int(len(df.columns))},
            'summary_rev25.json': {'path': str(summ_path), 'bytes': summ_path.stat().st_size,
                                   'sha256': sha256(summ_path)},
        },
        'context': {
            'n_draws': summary.get('n_draws'),
            'screened_in': d['screened_in'],
            'n_baseline_accepted': len(base),
            'accepted_per_arm': d['accepted'],
            'nonfinite_total': int(sum(summary.get('nonfinite', {}).values())),
            'summary_format': 'median, p05, p95 across settings',
        },
        'bootstrap': boot_meta,
        'figures': figures,
        'missing_or_failed': {'inputs': [str(sort_path)] if not sort_path.exists() else [], 'figures': errors},
    }
    if sort_path.exists():
        manifest['inputs']['sorting_losses_rev25_summary.json'] = {
            'path': str(sort_path), 'bytes': sort_path.stat().st_size, 'sha256': sha256(sort_path)}
    mpath = out / 'manifest.json'
    mpath.write_text(json.dumps(manifest, indent=1, default=str) + '\n')
    print(f'wrote {mpath} with {len(figures)} figures; failures: {list(errors)}', flush=True)
    print('R25_PLOT_DONE', flush=True)
    return 0 if not errors else 0  # figures written even if one failed; manifest records it


if __name__ == '__main__':
    raise SystemExit(main())
