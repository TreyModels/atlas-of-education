from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sys,csv,time
import numpy as np
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];sys.path.insert(0,str(ROOT/'work/atlas-social/research/guangzhou-final'))
from final_common import gz_v5,metrics,N_PUPILS,kept_rows,main_setting
rates=[.846,.7924,.6739,.7101,.5648]
def one(ref):
 i=int(ref['draw']);seed,kw=main_setting(i);rows=[]
 for r in rates:
  d=gz_v5.run(n=N_PUPILS,seed=seed,**{**kw,'BOARD_SHARE':r});m=metrics(d,'x')
  if r==.846:
   for k in ('T','S','Sstar','poor40','rich40'):assert abs(m['x_'+k]-float(ref['rev26_'+k]))<1e-12,(i,k)
  rows.append({'draw':i,'boarding':r,'T':m['x_T'],'S':m['x_S'],'gap':100*(m['x_rich40']-m['x_poor40'])})
 return rows
if __name__=='__main__':
 t=time.time();rows=[]
 with ProcessPoolExecutor(max_workers=4) as pool:
  for i,r in enumerate(pool.map(one,kept_rows(),chunksize=2),1):
   rows+=r
   if i%100==0:print(i,'of 342',round(time.time()-t,1),'s',flush=True)
 with (HERE/'boarding_per_setting.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 for r in rates:
  a=[x for x in rows if x['boarding']==r];base={x['draw']:x for x in rows if x['boarding']==.846}
  print(r,'T',round(float(np.median([x['T'] for x in a])),4),'gap',round(float(np.median([x['gap'] for x in a])),3),'paired_gap_change',round(float(np.median([x['gap']-base[x['draw']]['gap'] for x in a])),3),'S',round(float(np.median([x['S'] for x in a])),4),flush=True)
 print('done',round(time.time()-t,1))
