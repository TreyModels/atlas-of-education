import csv,json,statistics as st
from pathlib import Path
import numpy as np
import cfps_common as C
p=C.HERE
with (p/'cfps_results_0_20480.csv').open() as f: rows=list(csv.DictReader(f))
with (p/'battery_B.jsonl').open() as f: battery={z['draw']:z for z in map(json.loads,f) if z}
out={'design':{'slope_range':[.1,1.0],'draws':len(rows),'pupils_per_draw':40000,'note':'The national equal-width income-bin moment and model wealth-ranked any-stage gap are proxies, not identical; tolerances are not confidence intervals.'},'ensembles':{}}
for tag in 'AB':
 v=[x for x in rows if x['acc_'+tag]=='1']; ids={int(x['draw']) for x in v}; q=lambda k:[float(x[k]) for x in v]
 d={'n':len(v),'slope_median':float(np.median(q('in_PRE_SLOPE'))),'slope_p90':float(np.percentile(q('in_PRE_SLOPE'),90)), 'slope_max':max(q('in_PRE_SLOPE')),'above_old_cap':sum(x>.3 for x in q('in_PRE_SLOPE')),'at_least_95pct_upper':sum(x>=.95 for x in q('in_PRE_SLOPE')),'gap_median':float(np.median(q('m_noban_gap40'))),'gap_p10':float(np.percentile(q('m_noban_gap40'),10)),'gap_p90':float(np.percentile(q('m_noban_gap40'),90)), 'T_median':float(np.median(q('base_T'))),'poor40_median':float(np.median(q('base_poor40'))),'rich40_median':float(np.median(q('base_rich40')))}
 b=[battery[i] for i in ids if i in battery];d['decomposition_completed']=len(b)
 if b:
  d['contributions_mean_pp']={k:st.mean(x['shap'][k]['gap'] for x in b) for k in ('home','zone','routes','tutoring','kindergarten','boarding')}
  d['shapley_max_error_pp']=max(abs(x['shap']['_totals']['gap']-x['shap']['_sums']['gap']) for x in b)
 d['decomposition_complete']=len(b)==len(ids);out['ensembles'][tag]=d
(p/'summary_corrected.json').write_text(json.dumps(out,indent=2)+'\n'); print(json.dumps(out,indent=2))
