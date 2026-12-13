"""v2 ensemble runs (adapted mechanically from guangzhou-cfps-recal/scripts/cfps_runs.py by spec): arms incl. v1s
(same draw, v2 switches at frozen values), cut-off, six-mechanism Shapley, Paper C shortfall.
Usage: python3 runs_v2.py v2_kept_B.csv B WORKERS
"""

import csv
import json
import math
import statistics as st
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import v2_common as V
from v2_common import C, metrics

ARMS = ('noban', 'ban_obs', 'notut', 'nohome', 'nozone', 'nopre', 'allday', 'nopost', 'nokg',
        'routesoff', 'omega0', 'omega308', 'omega1', 'v1s')
KEEP = ('T', 'S', 'Sstar', 'support', 'poor40', 'rich40', 'poor10', 'rich10',
        'pre_share', 'post_share', 'R2zk')
CUTS = (5, 10, 15, 20)
MECHS = ('home', 'zone', 'tutoring', 'boarding', 'routes', 'kindergarten')
MECH_SWITCH = {
    'home': {'HOME': 0.0}, 'zone': {'TEACH_ZONE': 0.0},
    'tutoring': {'PRE_EFF': 0.0, 'POST_EFF': 0.0}, 'boarding': {'BOARD_SHARE': 0.0},
    'routes': {'ART_BONUS': 0.0, 'HK_BONUS': 0.0}, 'kindergarten': {'KG_EFF': 0.0, 'KG_ACC_GAP': 0.0},
}
SHAP_OUTS = ('gap', 'T', 'S', 'Sstar')
FACT = [math.factorial(k) for k in range(7)]


def out(m, tag, keys=KEEP):
    return {k: m[tag + '_' + k] for k in keys}


def shap_out(m, tag):
    return {'gap': 100.0 * (m[tag + '_rich40'] - m[tag + '_poor40']),
            'T': m[tag + '_T'], 'S': m[tag + '_S'], 'Sstar': m[tag + '_Sstar']}


def one(i):
    p, q, r, s, seed, kw = V.setting(i)
    d0 = V.run(seed, **kw)
    row = {'draw': i, 'arms': {}, 'cut': {}, 'shap': {}, 'HOME_WSHARE': kw['HOME_WSHARE'], 'BOARD_SEL': kw['BOARD_SEL']}
    row['beta_obs'], row['gain_true'] = V.shortfall(d0, kw)
    row['arms']['base'] = out(metrics(d0, 'base'), 'base')
    for arm in ARMS:
        kw2 = {**kw, 'HOME_WSHARE': 1.0, 'BOARD_SEL': 0.0} if arm == 'v1s' else C.scen_kw(kw, arm)
        row['arms'][arm] = out(metrics(V.run(seed, **kw2), arm), arm)
    # selective cut-off: recompute uni on the same base cohort
    gk_acad = np.where(d0['acad'], d0['gk_eff'], -np.inf)
    order = np.sort(gk_acad)[::-1]
    n = gk_acad.size
    for pct in CUTS:
        thr = order[int(pct / 100.0 * n) - 1]
        uni = gk_acad >= thr
        d2 = dict(d0)
        d2['uni'] = uni
        row['cut'][str(pct)] = out(metrics(d2, f'cut{pct}'), f'cut{pct}')
        if pct == 10:
            row['cut_uni10_equal'] = int(np.array_equal(uni, d0['uni']))
    # Shapley over the six mechanisms (mask 0 is the base run)
    vals = {0: shap_out(metrics(d0, 'c0'), 'c0')}
    for mask in range(1, 64):
        mod = {}
        for b, name in enumerate(MECHS):
            if mask & (1 << b):
                mod.update(MECH_SWITCH[name])
        dd = V.run(seed, **{**kw, **mod})
        vals[mask] = shap_out(metrics(dd, f'c{mask}'), f'c{mask}')
    for o in SHAP_OUTS:
        v = {mask: vals[mask][o] for mask in range(64)}
        tot = 0.0
        for b, name in enumerate(MECHS):
            t = 0.0
            for mask in range(64):
                if mask & (1 << b):
                    continue
                size = bin(mask).count('1')
                t += FACT[size] * FACT[5 - size] / FACT[6] * (v[mask] - v[mask | (1 << b)])
            row['shap'].setdefault(name, {})[o] = t
            tot += t
        row['shap'].setdefault('_totals', {})[o] = float(v[0] - v[63])
        row['shap'].setdefault('_sums', {})[o] = tot
        row['shap'].setdefault('_coals', {})[o] = [v[mask] for mask in range(64)]
    return row


def q(v):
    v = sorted(v)
    n = len(v)
    return {'n': n, 'median': st.median(v), 'p10': v[int(.10 * (n - 1))], 'p90': v[int(.90 * (n - 1))]}


def main():
    kept_file, tag, workers = sys.argv[1], sys.argv[2], int(sys.argv[3])
    ids = [int(r['draw']) for r in csv.DictReader((V.OUT / kept_file).open())]
    t = time.time()
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(one, ids, chunksize=2))
    walls = time.time() - t
    # long arms csv
    with (V.OUT / f'v2_arms_{tag}.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['draw', 'arm'] + list(KEEP))
        w.writeheader()
        for r in rows:
            for arm, vals in r['arms'].items():
                w.writerow({'draw': r['draw'], 'arm': arm, **vals})
    with (V.OUT / f'v2_cutoff_{tag}.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['draw', 'cut'] + list(KEEP))
        w.writeheader()
        for r in rows:
            for cut, vals in r['cut'].items():
                w.writerow({'draw': r['draw'], 'cut': cut, **vals})
    with (V.OUT / f'v2_shapley_{tag}.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['draw', 'mechanism'] + [f'{o}' for o in SHAP_OUTS] +
                           ['sum_phi_' + o for o in SHAP_OUTS] + ['total_' + o for o in SHAP_OUTS])
        w.writeheader()
        for r in rows:
            for name in MECHS:
                w.writerow({'draw': r['draw'], 'mechanism': name, **r['shap'][name],
                            **{'sum_phi_' + o: r['shap']['_sums'][o] for o in SHAP_OUTS},
                            **{'total_' + o: r['shap']['_totals'][o] for o in SHAP_OUTS}})
    with (V.OUT / f'v2_draws_{tag}.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['draw', 'HOME_WSHARE', 'BOARD_SEL', 'beta_obs', 'gain_true'])
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in ('draw', 'HOME_WSHARE', 'BOARD_SEL', 'beta_obs', 'gain_true')})
    summary_short = sum(r['beta_obs'] < r['gain_true'] for r in rows)
    max_err = max(abs(r['shap']['_sums'][o] - r['shap']['_totals'][o]) for r in rows for o in SHAP_OUTS)
    med = lambda xs: float(st.median(xs))
    summary = {'tag': tag, 'n_settings': len(rows), 'workers': workers, 'wall_s': walls,
               'n_runs_per_setting': len(ARMS) + 1 + 63,
               'shapley_max_sum_error': float(max_err),
               'paperC_obs_below_true': f'{summary_short}/{len(rows)}',
               'cutoff_gate_uni10_equal': int(sum(r['cut_uni10_equal'] for r in rows)),
               'arms': {}, 'cutoff': {}, 'shapley': {}}
    base = {k: [r['arms']['base'][k] for r in rows] for k in KEEP}
    summary['base_levels'] = {k: q(v) for k, v in base.items()}
    for arm in ARMS:
        summary['arms'][arm] = {}
        for k in KEEP:
            summary['arms'][arm][k] = q([r['arms'][arm][k] - r['arms']['base'][k] for r in rows])
    for cut in CUTS:
        summary['cutoff'][str(cut)] = {k: q([r['cut'][str(cut)][k] for r in rows]) for k in KEEP}
    for o in SHAP_OUTS:
        summary['shapley'][o] = {'median_total': med([r['shap']['_totals'][o] for r in rows])}
        for name in MECHS:
            phi = [r['shap'][name][o] for r in rows]
            share = [p / t if abs(t) > 1e-12 else float('nan')
                     for p, t in zip(phi, [r['shap']['_totals'][o] for r in rows])]
            summary['shapley'][o][name] = {'shapley': q(phi), 'median_share_of_total': med(share)}
    (V.OUT / f'v2_runs_{tag}.json').write_text(json.dumps(summary, indent=1))
    print(json.dumps({k: v for k, v in summary.items() if k not in ('arms',)}, indent=1)[:3000])
    (V.OUT / f'v2_runs_{tag}.txt').write_text(
        f'tag {tag}: {len(rows)} settings, {summary["n_runs_per_setting"]} runs each, '
        f'wall {walls:.0f}s; shapley max |sum(phi)-total| {max_err:.2e}; '
        f'cutoff uni10 gate {summary["cutoff_gate_uni10_equal"]}/{len(rows)}\n')


if __name__ == '__main__':
    main()
