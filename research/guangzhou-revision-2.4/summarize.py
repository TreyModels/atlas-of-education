"""Summarize completed exploratory sweep, including finite-value and baseline checks."""
import hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd

R = Path(__file__).resolve().parent
baseline_file = R.parent / 'guangzhou-revision-1.6-home-input/draws_fit4.csv'
d = pd.read_csv(R / 'exploratory_results.csv')
ex = pd.read_csv(R / 'exploratory_excluded.csv', names=['draw','seed','local_demand'])
arch = pd.read_csv(baseline_file)
merged = d.merge(arch, on='draw', validate='one_to_one')
summary = {'simulated_settings': len(d), 'excluded_settings': len(ex),
           'all_draws_unique': d.draw.is_unique and ex.draw.is_unique and not set(d.draw).intersection(ex.draw),
           'baseline_seed_matches': bool((merged.seed_x == merged.seed_y).all()),
           'baseline_vs_archive_max_abs_difference': {}, 'baseline_archive_nonfinite_mask_matches': {}, 'nonfinite_counts': {}, 'accepted': {}, 'paired_changes': {}}
for metric in ('S','Sstar','T','pre_share','post_share','R2zk'):
    diff = (merged['baseline_'+metric] - merged['fit_'+metric]).abs()
    summary['baseline_vs_archive_max_abs_difference'][metric] = float(diff.max())
    summary['baseline_archive_nonfinite_mask_matches'][metric] = bool((np.isfinite(merged['baseline_'+metric]) == np.isfinite(merged['fit_'+metric])).all())
    summary['nonfinite_counts'][metric] = {'baseline':int((~np.isfinite(d['baseline_'+metric])).sum()), 'v24':int((~np.isfinite(d['v24_'+metric])).sum())}
for arm in ('baseline','v24'):
    summary['accepted'][arm] = int(d[arm+'_accepted'].sum())
for group, subset in [('all_simulated',d), ('baseline_accepted',d[d.baseline_accepted == 1]), ('v24_accepted',d[d.v24_accepted == 1])]:
    summary['paired_changes'][group] = {'n': len(subset)}
    for metric in ('S','Sstar','T','poor40','rich40'):
        delta = (subset['v24_'+metric] - subset['baseline_'+metric]).replace([np.inf,-np.inf],np.nan).dropna()
        summary['paired_changes'][group][metric] = {'n_finite':len(delta), 'median':float(delta.median()) if len(delta) else None,
            'p05':float(delta.quantile(.05)) if len(delta) else None, 'p95':float(delta.quantile(.95)) if len(delta) else None}
for name in ('pilot.py','exploratory_results.csv','exploratory_excluded.csv','exploratory_manifest.json'):
    summary.setdefault('sha256',{})[name] = hashlib.sha256((R/name).read_bytes()).hexdigest()
(R/'exploratory_summary.json').write_text(json.dumps(summary, indent=2, allow_nan=False)+'\n')
print(json.dumps(summary, indent=2, allow_nan=False))
