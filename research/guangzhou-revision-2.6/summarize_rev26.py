"""Summarise Revision 2.6. Screen: local_demand < 0.90 (as 2.4/2.5). Writes summary_rev26.json."""
import csv, json, statistics as st
from pathlib import Path
H = Path(__file__).resolve().parent
R = list(csv.DictReader((H / 'rev26_results_0_20480.csv').open()))
err = [r for r in R if r['error']]
R = [r for r in R if not r['error'] and float(r['local_demand']) < 0.90]
f = lambda x, k: float(x[k])
def q(v, p): v = sorted(v); return v[int(p * (len(v) - 1))]
def s(rows, k):
    v = [f(x, k) for x in rows if x[k] not in ('', 'inf')]
    return dict(median=st.median(v), p05=q(v, .05), p95=q(v, .95), min=min(v), share_above_1=sum(a > 1 for a in v) / len(v), n=len(v)) if v else None
M = ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk', 'pre_q1', 'pre_q4', 'pre_ratio', 'post_q1', 'post_q4', 'post_ratio')
sets = {'rev25_acc3': [r for r in R if r['rev25_accepted'] == '1'],
        'rev25_acc4': [r for r in R if r['rev25_accepted4'] == '1'],
        'rev26_acc3': [r for r in R if r['rev26_accepted'] == '1'],
        'rev26_acc4': [r for r in R if r['rev26_accepted4'] == '1']}
out = {'n_rows': len(R) + len(err), 'errors': len(err), 'screened_in': len(R),
       'accepted': {k: len(v) for k, v in sets.items()},
       'levels': {k: {m: s(v, f"{k[:5]}_{m}") for m in M} for k, v in sets.items()}}
acc = sets['rev26_acc4']
out['PRE_SLOPE_accepted'] = s(acc, 'in_PRE_SLOPE')
out['BAN_GRAD_accepted'] = s(acc, 'in_BAN_GRAD')
out['DECAY_filter'] = {lab: {m: s([x for x in acc if c(x)], 'rev26_' + m) for m in ('poor40', 'rich40', 'S', 'Sstar')}
                       for lab, c in (('ge_0.67', lambda x: f(x, 'in_DECAY') >= .67), ('lt_0.33', lambda x: f(x, 'in_DECAY') < .33))}
d = sorted(acc, key=lambda x: f(x, 'in_DYN_COMP')); t = len(d) // 3
out['S_by_DYN_COMP_third'] = [s(z, 'rev26_S') for z in (d[:t], d[t:2 * t], d[2 * t:])]
(H / 'summary_rev26.json').write_text(json.dumps(out, indent=1))
print(json.dumps({k: out[k] for k in ('n_rows', 'errors', 'screened_in', 'accepted')}))
for k in sets: 
    L = out['levels'][k]; print(k, {m: round(L[m]['median'], 3) for m in ('poor40', 'rich40', 'S', 'Sstar', 'pre_share', 'pre_ratio', 'post_ratio') if L[m]})
print('PRE_SLOPE', {k: round(v, 3) for k, v in out['PRE_SLOPE_accepted'].items()})
