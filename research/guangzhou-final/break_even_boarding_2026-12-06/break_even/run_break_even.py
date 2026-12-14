#!/usr/bin/env python3
"""Frozen-model paired, conditional two-mechanism break-even diagnostic."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import csv,sys,time,statistics
import numpy as np
P=Path(__file__).resolve().parents[2]/'work/atlas-social/research/guangzhou-final'
sys.path.insert(0,str(P))
from final_common import gz_v5,metrics,N_PUPILS,kept_rows,main_setting
HOMES=[0.05,0.15,0.30]; FADES=[0.5,1.0,1.5]; MULTS=[1.0,2.0,4.0,8.0]
def gap(seed,kw):
 d=gz_v5.run(n=N_PUPILS,seed=seed,**kw);m=metrics(d,'x')
 return 100*(m['x_rich40']-m['x_poor40'])
def one(ref):
 i=int(ref['draw']); seed,kw=main_setting(i)
 base=gz_v5.run(n=N_PUPILS,seed=seed,**kw);m=metrics(base,'b')
 for k in ['S','Sstar','T','poor40','rich40']:
  if abs(float(m['b_'+k])-float(ref['rev26_'+k]))>1e-12:raise ValueError('baseline mismatch '+str(i)+' '+k)
 home={};tut={}
 for h in HOMES:
  for f in FADES:
   z={**kw,'HOME':h,'DECAY_HOME':min(1.0,float(kw['DECAY'])*f),'PRE_EFF':0.0,'POST_EFF':0.0}
   home[h,f]=gap(seed,z)
 for t in MULTS:
  z={**kw,'HOME':0.0,'PRE_EFF':float(kw['PRE_EFF'])*t,'POST_EFF':float(kw['POST_EFF'])*t}
  tut[t]=gap(seed,z)
 return (i,home,tut)
if __name__=='__main__':
 start=time.time();refs=kept_rows(); results=[]
 print('Starting',len(refs),'settings;',len(refs)*14,'model runs; 4 workers',flush=True)
 with ProcessPoolExecutor(max_workers=4) as pool:
  for n,result in enumerate(pool.map(one,refs,chunksize=2),1):
   results.append(result)
   if n%50==0: print('Completed',n,'of',len(refs),'elapsed seconds',round(time.time()-start,1),flush=True)
 base=Path(__file__).parent
 fields=['draw','home','fade_ratio_requested','tutoring_multiplier','gap_home_only','gap_tutoring_only','home_minus_tutoring_pp']
 with (base/'per_setting.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
  for i,home,tut in results:
   for h in HOMES:
    for fade in FADES:
     for mult in MULTS:
      a=home[h,fade];b=tut[mult]
      w.writerow(dict(draw=i,home=h,fade_ratio_requested=fade,tutoring_multiplier=mult,gap_home_only=a,gap_tutoring_only=b,home_minus_tutoring_pp=a-b))
 rows=[]
 for h in HOMES:
  for fade in FADES:
   for mult in MULTS:
    a=np.array([home[h,fade]-tut[mult] for _,home,tut in results]);n=len(a)
    rows.append(dict(home=h,fade_ratio_requested=fade,tutoring_multiplier=mult,n=n,
      home_dominates=int((a>1e-12).sum()),tutoring_dominates=int((a< -1e-12).sum()),ties=int((abs(a)<=1e-12).sum()),
      tutoring_fraction=float((a< -1e-12).mean()),median_home_minus_tutoring_pp=float(np.median(a)),mean_home_minus_tutoring_pp=float(a.mean())))
 with (base/'summary.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print('PASS baseline replay',len(results),'/',len(refs),'elapsed',round(time.time()-start,1),'seconds',flush=True)
 for r in rows:print(r,flush=True)
