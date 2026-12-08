"""Summarize legacy_rerun.csv into summary_legacy.json, with the Revision 2.3 paper's legacy numbers alongside.

Legacy paper numbers (paper.html, Revision 2.3), 1.4 design:
  216-campus vs stylized 60-school: poorer/richer rates 66.0%/80.0% vs 65.8%/81.8%
  Figure 6 / Table 13 (controlled, fitted design): reassignment raises poorer rate +0.78 pts (-1.44 to +2.92), gap -0.43 (-3.00 to +1.94)
Every new number below is computed from legacy_rerun.csv.
"""
import csv, json
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = [r for r in csv.DictReader((HERE / 'legacy_rerun.csv').open()) if not r['error']]
f = lambda r, k: float(r[k])
def q(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return None if not x.size else {'median': float(np.median(x)), 'p05': float(np.percentile(x, 5)), 'p95': float(np.percentile(x, 95)), 'n': int(x.size)}
out = {'settings': len(rows), 'errors_in_csv': sum(1 for r in csv.DictReader((HERE / 'legacy_rerun.csv').open()) if r['error'])}
for label, sub in (('all_735', rows), ('screen_0.90', [r for r in rows if f(r, 'local_demand') < 0.90])):
    d = {'n': len(sub)}
    gap = lambda r, t: f(r, t + '_rich40') - f(r, t + '_poor40')
    for name, on, off in (('bundled', 'bundled_on', 'bundled_off'), ('controlled', 'ra_on', 'ra_off')):
        d[name] = {'poor40_pts': q([100 * (f(r, on + '_poor40') - f(r, off + '_poor40')) for r in sub]),
                   'rich40_pts': q([100 * (f(r, on + '_rich40') - f(r, off + '_rich40')) for r in sub]),
                   'gap_pts': q([100 * (gap(r, on) - gap(r, off)) for r in sub]),
                   'S': q([f(r, on + '_S') - f(r, off + '_S') for r in sub])}
    d['base_equals_bundled_on'] = bool(all(abs(f(r, 'base_S') - f(r, 'bundled_on_S')) < 1e-12 for r in sub))
    d['campus'] = {t: {m: q([f(r, f'{t}_{m}') for r in sub]) for m in ('poor40', 'rich40', 'S', 'Sstar', 'T')} for t in ('sty151', 'campus151')}
    d['campus']['paired_change'] = {m: q([f(r, 'campus151_' + m) - f(r, 'sty151_' + m) for r in sub]) for m in ('poor40', 'rich40', 'S', 'Sstar', 'T')}
    out[label] = d
mpath = HERE / 'legacy_matched.csv'
if mpath.exists():
    mrows = [r for r in csv.DictReader(mpath.open()) if not r['error']]
    for label, sub in (('all_735', mrows), ('screen_0.90', [r for r in mrows if f(r, 'local_demand') < 0.90])):
        out[label]['campus_vs_matched_seats'] = {
            'n': len(sub), 'all_within_0.002': bool(all(r['matched_within_0.002'] == '1' for r in sub)),
            'acad_share_campus': q([f(r, 'acad_share_campus') for r in sub]),
            'acad_share_sty_matched': q([f(r, 'acad_share_sty_matched') for r in sub]),
            'paired_change': {m: q([f(r, 'campus151_' + m) - f(r, 'sty151_matched_' + m) for r in sub]) for m in ('poor40', 'rich40', 'S', 'Sstar', 'T')},
            'levels': {t: {m: q([f(r, f'{t}_{m}') for r in sub]) for m in ('poor40', 'rich40')} for t in ('campus151', 'sty151_matched')}}
json.dump(out, open(HERE / 'summary_legacy.json', 'w'), indent=1)
print(json.dumps({k: out[k] for k in ('settings', 'errors_in_csv')}), 'wrote summary_legacy.json')
