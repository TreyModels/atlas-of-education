"""Paired social scenarios, corrected slope ensemble. Experimental, not causal."""
import csv,json,sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import cfps_common as c
import social_model
ARMS={'base':{},'access':{'SOC_ACCESS':.5},'quality':{'SOC_QUALITY':.5},'time':{'SOC_BOARD_TIME':.25},'combined':{'SOC_ACCESS':.5,'SOC_QUALITY':.5,'SOC_BOARD_TIME':.25}}
def one(i):
 c.set_ranges('cfps');*_,seed,kw=c.setting(i); kw.update(n=40000,seed=seed)
 old=c.gz_v5.run(**kw);base=social_model.run(**kw)
 for k,v in old.items():
  if isinstance(v,np.ndarray) and not np.array_equal(v,base[k],equal_nan=True):raise AssertionError((i,k))
 result=[]
 for name,options in ARMS.items():
  d=base if name=='base' else social_model.run(**kw,**options);m=c.metrics(d,'m');mid=d['hukou']&(d['wr']>=.45)&(d['wr']<.55); high=mid&(d['social_center']>=0);low=mid&(d['social_center']<0)
  result.append({'draw':i,'arm':name,'T':float(m['m_T']),'poor40':float(m['m_poor40']),'rich40':float(m['m_rich40']),'pre_uptake':float(d['pre'].mean()),'mid_low':float(d['pre'][low].mean()) if low.any() else None,'mid_high':float(d['pre'][high].mean()) if high.any() else None})
 return result
if __name__=='__main__':
 tag=sys.argv[1];workers=int(sys.argv[2]);p=c.HERE/f'cfps_kept_{tag}.csv'
 with p.open() as f: ids=[int(x['draw']) for x in csv.DictReader(f)]
 out=c.HERE/f'social_{tag}.jsonl';done=set()
 if out.exists():
  with out.open() as f: done={json.loads(l)['draw'] for l in f if l.strip()}
 todo=[i for i in ids if i not in done];print(tag,'todo',len(todo),'done',len(done),flush=True)
 with ProcessPoolExecutor(workers) as ex,out.open('a') as f:
  for j,res in enumerate(ex.map(one,todo,chunksize=1),1):
   f.write(json.dumps({'draw':res[0]['draw'],'records':res})+'\n');f.flush()
   if j%50==0 or j==len(todo):print(tag,j,'/',len(todo),flush=True)
