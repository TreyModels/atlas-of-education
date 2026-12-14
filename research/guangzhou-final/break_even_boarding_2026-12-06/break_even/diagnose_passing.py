#!/usr/bin/env python3
"""Descriptive comparison, no causal attribution."""
import csv,sys
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
src=root.parents[1]/'work/atlas-social/research/guangzhou-revision-2.6/rev26_results_0_20480.csv'
with src.open() as f: orig={int(r['draw']):r for r in csv.DictReader(f)}
with (root/'refilter_per_setting.csv').open() as f: runs=[r for r in csv.DictReader(f) if float(r['home'])==.05 and float(r['fade_ratio_requested'])==1 and float(r['tutoring_multiplier'])==2]
passed=[r for r in runs if r['pass_all']=='1'];failed=[r for r in runs if r['pass_all']=='0'];miss=[r for r in runs if r['pass_R2zk']=='0']
print('pass',len(passed),'fail_any',len(failed),'fail_r2',len(miss),'both R2 and any',sum(r['pass_R2zk']=='0' for r in failed))
fields=['in_TAL_WEALTH','in_TEACH_ZONE','in_PRE_EFF','in_POST_EFF','in_NOISE','in_TEACH_SD','in_PRE_SLOPE','in_BAN_GRAD','in_KG_EFF','in_HOME','in_DECAY','in_PRE_SHARE','in_TERM_SHARE','in_HOL_SHARE','in_TUT_TAL_SLOPE']
res=[]
for k in fields:
 def get(rr):return np.array([float(orig[int(r['draw'])][k]) for r in rr])
 a,b,c=get(passed),get(failed),get(miss);both=np.r_[a,b]; sd=both.std(ddof=1)
 res.append(dict(parameter=k,pass_n=len(a),fail_any_n=len(b),fail_r2_n=len(c),pass_median=np.median(a),fail_any_median=np.median(b),fail_r2_median=np.median(c),pass_mean=a.mean(),fail_any_mean=b.mean(),standardized_mean_difference=(a.mean()-b.mean())/sd if sd else float('nan'),note='PRE_EFF and POST_EFF original; actual counterfactual doubles both' if k in ('in_PRE_EFF','in_POST_EFF') else 'in_HOME was overwritten by 0.05 in all runs' if k=='in_HOME' else ''))
with (root/'pass_fail_comparison.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=res[0]);w.writeheader();w.writerows(res)
for q in sorted(res,key=lambda r:abs(r['standardized_mean_difference']),reverse=True):
 print(q['parameter'],'median pass/fail',round(float(q['pass_median']),4),round(float(q['fail_any_median']),4),'std diff',round(float(q['standardized_mean_difference']),3),q['note'])

win=[r for r in passed if float(r['conditional_home_minus_tutoring_pp'])< -1e-12]
lose=[r for r in passed if float(r['conditional_home_minus_tutoring_pp'])>1e-12]
print('\nWithin passing set: tutoring wins',len(win),'home wins',len(lose))
with (root/'within_pass_ranking.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['parameter','tutoring_larger_n','home_larger_n','tutoring_larger_median','home_larger_median']); w.writeheader()
 for k in fields:
  a=np.array([float(orig[int(r['draw'])][k]) for r in win]);b=np.array([float(orig[int(r['draw'])][k]) for r in lose])
  w.writerow(dict(parameter=k,tutoring_larger_n=len(a),home_larger_n=len(b),tutoring_larger_median=np.median(a),home_larger_median=np.median(b)))
