#!/usr/bin/env python3
"""Paired secondary analysis; imports but never edits frozen model."""
import sys,csv,math,statistics,time
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
P=Path(__file__).resolve().parents[2]/'work/atlas-social/research/guangzhou-final'
sys.path.insert(0,str(P))
from final_common import gz_v5,metrics,N_PUPILS,kept_rows,main_setting
import numpy as np

MODS={'base':{}, 'day_tutoring_only':{'BOARD_LINK':False,'BOARD':False},
      'day_home_only':{'BOARD_HOME':1.0}, 'all_day':{'BOARD_SHARE':0.0}}
KEYS=('S','Sstar','T','poor40','rich40')
def one(ref):
 i=int(ref['draw']);seed,kw=main_setting(i); out={'draw':i}; data={}
 for label,mod in MODS.items():
  d=gz_v5.run(n=N_PUPILS,seed=seed,**{**kw,**mod});data[label]=d
  m=metrics(d,label)
  for k in KEYS:out[label+'_'+k]=float(m[label+'_'+k])
 for k in KEYS:
  if abs(out['base_'+k]-float(ref['rev26_'+k]))>1e-12: raise AssertionError('baseline replay mismatch '+str(i)+' '+k)
 if not np.array_equal(data['base']['home_hs'],data['day_tutoring_only']['home_hs']):raise AssertionError('tutoring-only altered home support')
 if not np.array_equal(data['base']['boarder_hs'],data['day_home_only']['boarder_hs']):raise AssertionError('home-only altered boarding status')
 if not np.array_equal(data['base']['p_hol'],data['day_tutoring_only']['p_hol']):raise AssertionError('tutoring-only altered holiday access probabilities')
 for tag in list(MODS)[1:]:
  out[tag+'_gap_change_pp']=100*((out[tag+'_rich40']-out[tag+'_poor40'])-(out['base_rich40']-out['base_poor40']))
 out['interaction_pp']=out['all_day_gap_change_pp']-out['day_tutoring_only_gap_change_pp']-out['day_home_only_gap_change_pp']
 return out
if __name__=='__main__':
 start=time.time();refs=kept_rows()
 with ProcessPoolExecutor(max_workers=4) as pool:rows=list(pool.map(one,refs,chunksize=2))
 out=Path(__file__).with_name('results.csv')
 with out.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 print('All gates passed:',len(rows),'/',len(refs),'elapsed',round(time.time()-start,1),'s',flush=True)
 for k in ('day_tutoring_only_gap_change_pp','day_home_only_gap_change_pp','all_day_gap_change_pp','interaction_pp'):
  a=np.array([r[k] for r in rows]); print(k,'mean',round(float(a.mean()),4),'median',round(float(np.median(a)),4),'p05',round(float(np.quantile(a,.05)),4),'p95',round(float(np.quantile(a,.95)),4),'positive',int((a>0).sum()),flush=True)
 print('Output',out)
