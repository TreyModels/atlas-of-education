"""Summarize the Revision 2.5 sweep into summary_rev25.json. Every reported number comes from here.

Usage: python3 summarize_rev25.py
Two views per screen: (1) paired change among settings the 2.4 baseline accepts; (2) levels among the settings each arm accepts
(the refit view: income recalibration can move the fit, so the accepted set can change).
"""
import csv, json
import numpy as np
from rev25_common import HERE, OUTCOMES

ARMS = ('baseline', 'income', 'kg', 'kg_poor', 'rev25')
rows = list(csv.DictReader((HERE / 'rev25_results.csv').open()))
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
         'accepted_both_baseline_and_rev25': sum(r['baseline_accepted'] == '1' and r['rev25_accepted'] == '1' for r in sc),
         'baseline_accepted_levels': {m: q(np.array([f(r, 'baseline_' + m) for r in base_acc])) for m in OUTCOMES},
         'levels_among_own_accepted': {}, 'paired_change_among_baseline_accepted': {}}
    for a in ARMS:
        acc = [r for r in sc if r[a + '_accepted'] == '1']
        d['levels_among_own_accepted'][a] = {m: q(np.array([f(r, f'{a}_{m}') for r in acc])) for m in OUTCOMES}
    for a in ARMS[1:]:
        d['paired_change_among_baseline_accepted'][a] = {m: q(np.array([f(r, f'{a}_{m}') - f(r, 'baseline_' + m) for r in base_acc])) for m in OUTCOMES}
    out['by_screen'][str(thr)] = d
json.dump(out, open(HERE / 'summary_rev25.json', 'w'), indent=1)
print('wrote summary_rev25.json;', 'nonfinite total', sum(out['nonfinite'].values()))
