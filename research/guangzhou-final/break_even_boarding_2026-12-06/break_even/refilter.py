#!/usr/bin/env python3
"""Re-evaluate calibration screens on modified all-mechanisms-on settings."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import csv,sys,time
import numpy as np
P=Path(__file__).resolve().parents[2]/'work/atlas-social/research/guangzhou-final'
sys.path.insert(0,str(P))
from final_common import gz_v5,metrics,N_PUPILS,kept_rows,main_setting,v4,local_demand
from rev26_common import quartile_ratios, GRAD_TARGET
CELLS=[(.05,.5,2.),(.05,1.,1.),(.05,1.,2.),(.05,1.,4.),(.05,1.5,2.),(.15,.5,2.),(.15,1.,2.),(.15,1.5,2.)]
ROOT=Path(__file__).resolve().parent

def one(ref):
 i=int(ref['draw']);seed,kw=main_setting(i);out=[]
 # verify unchanged baseline matches both reported outcomes and all original screens
 d=gz_v5.run(n=N_PUPILS,seed=seed,**kw);m=metrics(d,'x');q=quartile_ratios(d)
 for k in ['S','Sstar','T','poor40','rich40','pre_share','post_share','R2zk']:
  if abs(m['x_'+k]-float(ref['rev26_'+k]))>1e-12:raise AssertionError((i,k))
 if not (all(lo<=m['x_'+k]<=hi for k,(lo,hi) in v4.TARGETS.items()) and GRAD_TARGET[0]<=q['pre_ratio']<=GRAD_TARGET[1] and local_demand(kw)<.9):raise AssertionError(('baseline filter',i))
 for home,fade,mult in CELLS:
  kk={**kw,'HOME':home,'DECAY_HOME':min(1.,kw['DECAY']*fade),'PRE_EFF':kw['PRE_EFF']*mult,'POST_EFF':kw['POST_EFF']*mult}
  d=gz_v5.run(n=N_PUPILS,seed=seed,**kk);m=metrics(d,'x');q=quartile_ratios(d)
  flags={f'pass_{k}':int(lo<=m['x_'+k]<=hi) for k,(lo,hi) in v4.TARGETS.items()}
  flags['pass_pre_ratio']=int(GRAD_TARGET[0]<=q['pre_ratio']<=GRAD_TARGET[1]);flags['pass_local_demand']=int(local_demand(kk)<.9)
  out.append(dict(draw=i,home=home,fade_ratio_requested=fade,tutoring_multiplier=mult,pre_share=m['x_pre_share'],post_share=m['x_post_share'],R2zk=m['x_R2zk'],pre_ratio=q['pre_ratio'],**flags,pass_all=int(all(flags.values()))))
 return out

if __name__=='__main__':
 start=time.time();refs=kept_rows();rows=[]
 print('Targets',v4.TARGETS,'pre_ratio',GRAD_TARGET,'local demand < .90',flush=True)
 with ProcessPoolExecutor(max_workers=4) as pool:
  for n,r in enumerate(pool.map(one,refs,chunksize=2),1):
   rows.extend(r)
   if n%50==0:print('completed',n,'/',len(refs),'elapsed',round(time.time()-start,1),flush=True)
 paired={}
 with (ROOT/'per_setting.csv').open() as f:
  for r in csv.DictReader(f):paired[(int(r['draw']),float(r['home']),float(r['fade_ratio_requested']),float(r['tutoring_multiplier']))]=float(r['home_minus_tutoring_pp'])
 for r in rows:r['conditional_home_minus_tutoring_pp']=paired[(r['draw'],r['home'],r['fade_ratio_requested'],r['tutoring_multiplier'])]
 with (ROOT/'refilter_per_setting.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 summary=[]
 for h,fade,mult in CELLS:
  v=[r for r in rows if (r['home'],r['fade_ratio_requested'],r['tutoring_multiplier'])==(h,fade,mult)]
  a=[r for r in v if r['pass_all']]; dom=sum(r['conditional_home_minus_tutoring_pp']< -1e-12 for r in a)
  summary.append(dict(home=h,fade_ratio_requested=fade,tutoring_multiplier=mult,starting_n=len(v),pass_all_n=len(a),fail_R2zk=sum(not r['pass_R2zk'] for r in v),fail_pre_share=sum(not r['pass_pre_share'] for r in v),fail_post_share=sum(not r['pass_post_share'] for r in v),fail_pre_ratio=sum(not r['pass_pre_ratio'] for r in v),tutoring_dominates_n=dom,tutoring_dominates_pct=round(100*dom/len(a),2) if a else None,median_home_minus_tutoring_pp=float(np.median([r['conditional_home_minus_tutoring_pp'] for r in a])) if a else None))
 with (ROOT/'refilter_summary.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=summary[0]);w.writeheader();w.writerows(summary)
 print('All baseline gates passed',len(refs),'elapsed',round(time.time()-start,1),flush=True)
 for r in summary:print(r,flush=True)
