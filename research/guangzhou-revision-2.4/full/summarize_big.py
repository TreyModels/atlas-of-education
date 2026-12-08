"""Big server: summarize whichever big-server outputs exist into summary_big.json.

Reads (each optional): big_all.csv, repeat_results_K*_N*.csv, sobol_summary.json.
"""
import hashlib, json
import numpy as np
import pandas as pd
from common import HERE, SCREEN

ARMS = ['v24', 'floor_only', 'boardtal_only', 'compinv_only', 'full']
MET = ['S', 'Sstar', 'T', 'poor40', 'rich40']
out = {}

def q(x):
    x = pd.Series(x).replace([np.inf, -np.inf], np.nan).dropna()
    return {'n': int(len(x)), 'median': float(x.median()), 'p05': float(x.quantile(.05)), 'p95': float(x.quantile(.95))} if len(x) else None

# Part 3: many more settings. Does what held in the original 20,480 hold in the fresh ones?
if (HERE / 'big_all.csv').exists():
    d = pd.read_csv(HERE / 'big_all.csv')
    d = d[d.local_demand < SCREEN]
    out['more_settings'] = {}
    for label, sub in [('original_0_20479', d[d.draw < 20480]), ('fresh_20480_up', d[d.draw >= 20480]), ('all', d)]:
        acc = sub[sub.baseline_accepted == 1]
        out['more_settings'][label] = {
            'simulated_after_screen': int(len(sub)),
            'accepted': {a: int(sub[a + '_accepted'].sum()) for a in ['baseline'] + ARMS},
            'baseline_levels_among_accepted': {k: q(acc['baseline_' + k]) for k in MET},
            'full_levels_among_full_accepted': {k: q(sub[sub.full_accepted == 1]['full_' + k]) for k in MET},
            'paired_change_among_baseline_accepted': {a: {k: q(acc[f'{a}_{k}'] - acc[f'baseline_{k}']) for k in MET} for a in ARMS},
            'share_baseline_accepted_with_Sstar_above_1': float((acc.baseline_Sstar > 1).mean()) if len(acc) else None}

# Parts 1 and 2: many fresh groups of pupils, and full-size groups
out['repeat'] = {}
for path in sorted(HERE.glob('repeat_results_K*_N*.csv')):
    r = pd.read_csv(path)
    block = {'settings': int(r.draw.nunique()), 'groups_per_setting': int(r.groupby('draw').size().max()), 'pupils_per_group': int(r.n.iloc[0])}
    for a in ['v24', 'full']:
        for k in ['S', 'Sstar']:
            c = (r[f'{a}_{k}'] - r[f'baseline_{k}']).groupby(r.draw)
            mean, sd, cnt = c.mean(), c.std(), c.count()
            se = sd / np.sqrt(cnt)
            block[f'{a}_{k}_change'] = {
                'median_of_setting_mean_change': float(mean.median()),
                'median_within_setting_sd': float(sd.median()),
                'median_standard_error_of_setting_mean': float(se.median()),
                'share_settings_mean_change_beyond_2_se': float((mean.abs() > 2 * se).mean()),
                'share_settings_positive_mean_change': float((mean > 0).mean())}
    for k in ['S', 'Sstar']:
        lv = r.groupby('draw')[f'baseline_{k}']
        block[f'baseline_{k}_level'] = {'median_of_setting_means': float(lv.mean().median()), 'median_within_setting_sd': float(lv.std().median())}
    out['repeat'][path.stem] = block

if (HERE / 'sobol_summary.json').exists():
    s = json.loads((HERE / 'sobol_summary.json').read_text())
    out['importance_formal'] = {y: {'top10_by_total': {k: round(v['total'], 4) for k, v in list(s['outcomes'][y]['ranking'].items())[:10]},
                                    'sum_first_order': s['outcomes'][y]['sum_first_order'],
                                    'base_rows_dropped_nonfinite': s['outcomes'][y]['base_rows_dropped_nonfinite']}
                                for y in s['outcomes']}

out['sha256'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(HERE.glob('*')) if p.suffix in ('.py', '.json') and p.name != 'summary_big.json'}
(HERE / 'summary_big.json').write_text(json.dumps(out, indent=2, allow_nan=False) + '\n')
print(json.dumps({k: v for k, v in out.items() if k != 'sha256'}, indent=2)[:4000])
