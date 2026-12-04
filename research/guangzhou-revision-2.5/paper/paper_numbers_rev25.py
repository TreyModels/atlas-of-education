"""Numbers for the Revision 2.5 paper that are not already in summary_rev25.json or sorting_losses_rev25_summary.json.
Reads only ../run/rev25_results.csv. Set: rev25 arm accepted AND local-admission screen < 0.90 (732 settings)."""
import csv, json, statistics as st
from pathlib import Path
H = Path(__file__).resolve().parent
R = list(csv.DictReader((H.parent / 'run' / 'rev25_results.csv').open()))
f = lambda x, k: float(x[k])
r = [x for x in R if x['rev25_accepted'] == '1'
     and f(x, 'in_ACAD') * (1 - f(x, 'in_QUOTA')) / (1 - f(x, 'in_NONHUKOU')) < 0.9]
def q(v, p): v = sorted(v); return v[int(p * (len(v) - 1))]
def summ(rows, k):
    v = [f(x, k) for x in rows]
    return dict(median=st.median(v), p05=q(v, .05), p95=q(v, .95), min=min(v), share_above_1=sum(a > 1 for a in v) / len(v), n=len(v))
out = dict(n=len(r), levels={k: summ(r, 'rev25_' + k) for k in ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk')})
out['gap_rich_minus_poor_median'] = st.median([f(x, 'rev25_rich40') - f(x, 'rev25_poor40') for x in r])
d = sorted(r, key=lambda x: f(x, 'in_DYN_COMP')); t = len(d) // 3
out['S_by_DYN_COMP_third'] = [summ(s, 'rev25_S') for s in (d[:t], d[t:2 * t], d[2 * t:])]
out['by_DECAY'] = {lab: {k: summ([x for x in r if c(x)], 'rev25_' + k) for k in ('poor40', 'rich40', 'S', 'Sstar')}
                   for lab, c in (('DECAY_ge_0.67', lambda x: f(x, 'in_DECAY') >= .67), ('DECAY_lt_0.33', lambda x: f(x, 'in_DECAY') < .33))}
(H / 'paper_numbers_rev25.json').write_text(json.dumps(out, indent=1))
print('n', out['n'])
