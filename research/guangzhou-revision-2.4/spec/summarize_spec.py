"""Summarize the spec sweep (and repeat runs if present) into summary_spec.json. Every reported number comes from here.

Usage: python3 summarize_spec.py
"""
import csv, json, glob
import numpy as np
from spec_common import HERE, OUTCOMES

ARMS = ('baseline', 'v24', 'qf_wealth', 'qf_talent', 'boardlag', 'compinv', 'spec_full')
rows = list(csv.DictReader((HERE / 'spec_results.csv').open()))
f = lambda r, k: float(r[k]) if r[k] not in ('', 'nan') else np.nan
q = lambda x: ({'median': None, 'p05': None, 'p95': None, 'n': 0} if not np.isfinite(x).any() else
               {'median': float(np.nanmedian(x)), 'p05': float(np.nanpercentile(x, 5)), 'p95': float(np.nanpercentile(x, 95)), 'n': int(np.isfinite(x).sum())})
out = {'n_draws': len(rows), 'nonfinite': {}, 'by_screen': {}}
for a in ARMS:
    for m in OUTCOMES:
        out['nonfinite'][f'{a}_{m}'] = int(sum(not np.isfinite(f(r, f'{a}_{m}')) for r in rows))
for thr in (0.85, 0.90, 0.95, 1.01):
    sc = [r for r in rows if float(r['local_demand']) < thr]
    base_acc = [r for r in sc if r['baseline_accepted'] == '1']
    d = {'screened_in': len(sc), 'accepted': {a: sum(r[a + '_accepted'] == '1' for r in sc) for a in ARMS},
         'baseline_accepted_levels': {m: q(np.array([f(r, 'baseline_' + m) for r in base_acc])) for m in OUTCOMES},
         'paired_change_among_baseline_accepted': {}, 'share_Sstar_above_1': {}}
    for a in ARMS[1:]:
        d['paired_change_among_baseline_accepted'][a] = {m: q(np.array([f(r, f'{a}_{m}') - f(r, 'baseline_' + m) for r in base_acc])) for m in OUTCOMES}
    for a in ARMS:
        acc = [r for r in sc if r[a + '_accepted'] == '1']
        v = np.array([f(r, a + '_Sstar') for r in acc]); v = v[np.isfinite(v)]
        d['share_Sstar_above_1'][a] = float(np.mean(v > 1)) if v.size else None
    out['by_screen'][str(thr)] = d
out['repeat'] = {}
for path in sorted(glob.glob(str(HERE / 'repeat_spec_K*_N*.csv'))):
    rr = list(csv.DictReader(open(path)))
    by = {}
    for r in rr:
        by.setdefault(r['draw'], []).append(r)
    res = {'settings': len(by)}
    for a in ARMS[1:]:
        for m in ('S', 'Sstar', 'poor40', 'rich40'):
            ch = [np.array([f(r, f'{a}_{m}') - f(r, 'baseline_' + m) for r in g]) for g in by.values()]
            mean = np.array([c.mean() for c in ch]); sd = np.array([c.std(ddof=1) if len(c) > 1 else np.nan for c in ch])
            se = sd / np.sqrt([len(c) for c in ch])
            res[f'{a}_{m}'] = {'median_of_setting_mean_change': float(np.nanmedian(mean)),
                               'median_within_setting_sd_of_change': float(np.nanmedian(sd)),
                               'median_standard_error_of_setting_mean': float(np.nanmedian(se)),
                               'share_settings_mean_change_beyond_2_se': float(np.nanmean(np.abs(mean) > 2 * se))}
    out['repeat'][path.rsplit('/', 1)[1][:-4]] = res
json.dump(out, open(HERE / 'summary_spec.json', 'w'), indent=1)
print('wrote summary_spec.json;', 'nonfinite total', sum(out['nonfinite'].values()))
