import json,csv,time,sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from gz.run_level import gz_v5r as gz
ranges=json.loads("""{
  "TEACH_SD": [
    0.15,
    0.45
  ],
  "TEACH_ZONE": [
    0,
    0.25
  ],
  "HOME": [
    0,
    0.3
  ],
  "DECAY": [
    0,
    0.9
  ],
  "TAL_WEALTH": [
    0,
    0.3
  ],
  "SCHOOL_VA": [
    0,
    0.5
  ],
  "ZB_FLOOR": [
    0.2,
    0.4
  ],
  "TOP_TEACH": [
    0.1,
    0.35
  ],
  "PEER": [
    0.1,
    0.35
  ],
  "ZHIBIAO": [
    0.3,
    0.6
  ],
  "NONHUKOU": [
    0.1,
    0.4
  ],
  "QUOTA": [
    0.08,
    0.2
  ],
  "MINBAN_PEN": [
    0,
    0.3
  ],
  "NH_WEALTH": [
    -0.6,
    0
  ],
  "NOISE": [
    0.25,
    0.5
  ],
  "ACAD": [
    0.45,
    0.7
  ],
  "PRE_SHARE": [
    0.2,
    0.6
  ],
  "BAN_RED": [
    0,
    0.6
  ],
  "PRE_EFF": [
    0,
    0.15
  ],
  "REBAND_PERF": [
    0,
    0.5
  ],
  "TERM_SHARE": [
    0.02,
    0.15
  ],
  "HOL_SHARE": [
    0.2,
    0.6
  ],
  "POST_EFF": [
    0,
    0.1
  ],
  "FT_SHARE": [
    0,
    0.05
  ],
  "FT_EFF": [
    -0.2,
    0.3
  ],
  "INSURE": [
    0,
    2
  ],
  "RHO_DEMAND": [
    0,
    1
  ],
  "ART_SHARE": [
    0,
    0.06
  ],
  "ART_BONUS": [
    0.3,
    1.2
  ],
  "HK_SHARE": [
    0,
    0.02
  ],
  "HK_BONUS": [
    0.5,
    1.5
  ],
  "BAN_GRAD": [
    0.0,
    1.0
  ]
}
""")
ranges['HOL_SHARE']=[.05,.60]
ref={int(d['draw']):d for d in csv.DictReader(open('gz/run_level/f14_ab.csv')) if d['arm']=='base'}
def params(i):
 a,b=np.random.SeedSequence([1122026,i]).spawn(2)
 g=np.random.default_rng(a)
 p={k:g.uniform(*v) for k,v in ranges.items()}
 p.update(n=40000,seed=int(b.generate_state(1)[0]),HS_TEACH_SD=p['TEACH_SD'],HOME_HS=g.random(),BOARD_HOME=g.uniform(0,.5),DECAY_HOME=p['DECAY']*g.random(),TUT_TAL_SLOPE=g.random(),NH_TALENT=False,TUT_STD=True,BOARD_LINK=True,ROUTE_STD=True,MED_INCOME=163000,KG_ACC_SHARE=.10)
 for j,kvs in [(23,{'GROW':(.25,.75),'DYN_COMP':(0,1)}),(27,{'INC_SIGMA':(.48,.58),'KG_EFF':(0,.1),'KG_ACC_GAP':(0,.05)}),(28,{'PRE_SLOPE':(.2,1.)})]:
  g=np.random.default_rng(np.random.SeedSequence([1122026,i,j]))
  p.update({k:g.uniform(*v) for k,v in kvs.items()})
 assert abs(p['PRE_EFF']-float(ref[i]['PRE_EFF']))<1e-12 and abs(p['POST_EFF']-float(ref[i]['POST_EFF']))<1e-12
 assert p['ACAD']*(1-p['QUOTA'])/(1-p['NONHUKOU'])<.9
 return p
def top(x):return x>=np.quantile(x,.9)
def one(i):
 p=params(i)
 b=gz.run(**p)
 loc=b['hukou']; w=b['logw']
 q=np.quantile(w[loc],[.1,.4,.6,.9])
 poor=loc&(w<=q[0]); rich=loc&(w>=q[3]); low=loc&(w<=q[1]); high=loc&(w>=q[2])
 orig=top(b['tal'])
 def gap(y,m):return 100*np.array([y[high&m].mean()-y[low&m].mean(),y[rich&m].mean()-y[poor&m].mean()])
 assert np.allclose(gap(b['uni'],orig),[float(ref[i][k]) for k in ('gap','gap10')],atol=1e-10,rtol=0)
 base=gap(b['uni'],orig)[0]
 out=[i,base]
 for kw in [dict(RHO_DEMAND=0),dict(INSURE=0),dict(SEG=.3),dict(SEG=.9),dict(TAL_WEALTH=0),dict(NOISE=.25),dict(NOISE=.50),dict(ART_BONUS=0,HK_BONUS=0)]:
  d=gz.run(**{**p,**kw})
  assert np.array_equal(loc,d["hukou"])
  w=d["logw"]; q=np.quantile(w[loc],[.4,.6]); low=loc&(w<=q[0]); high=loc&(w>=q[1])
  out.append(gap(d['uni'],top(d['tal']))[0]-base)
 return out
if __name__=='__main__':
 with ProcessPoolExecutor(8) as pool:
  rows=list(pool.map(one,sorted(ref)))
 assert len(rows)==342
 with open('F9a.csv','w') as f:
  w=csv.writer(f);w.writerow('draw baseline_gap rho0 insure0 seg03 seg09 talwealth0 noise025 noise050 bonuses0'.split());w.writerows(rows)
 print(np.median(rows,axis=0))
