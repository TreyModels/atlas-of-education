from final_common import *
import pandas as pd,time,math,multiprocessing as mp
ref=pd.read_csv('reference.csv').set_index('draw')
check=pd.read_csv('check.csv').set_index('draw')
assert len(ref)==342
sc=[('base',1,1),('h75',1,.75),('h50',1,.5),('t50',.5,1),('t25',.25,1),('t0',0,1),('half',.5,.5),('double',2,2),('zero',0,0),('cap',1,1)]
names=[k for k,x,y in sc]+['same_'+k for k,x,y in sc[1:6]]
mods=[dict(HOME=0),dict(TEACH_ZONE=0),{},dict(BOARD_SHARE=0),dict(ART_BONUS=0,HK_BONUS=0),dict(KG_EFF=0,KG_ACC_GAP=0)]
def one(i):
 seed,kw=main_setting(int(i));r=ref.loc[i];c=check.loc[i]
 phi=np.zeros(len(names))
 for mask in range(64):
  if mask&4:continue
  p=kw.copy()
  for b,m in enumerate(mods):
   if mask>>b&1:p.update(m)
  d=gz_v5.run(n=N_PUPILS,seed=seed,**p)
  a=d['acad']; t=d['term'][a].astype(float);h=d['hol'][a].astype(float);u=(t+h)>0
  tal=d['tal'];w=d['logw'];loc=d['hukou'];lo,hi=np.quantile(w[loc],[.4,.6])
  able=loc & (tal>=np.quantile(tal,.9));poor=(able&(w<=lo))[a];rich=(able&(w>=hi))[a]
  mult=1+p['TUT_TAL_SLOPE']*(2*((tal.argsort().argsort()[a]+.5)/N_PUPILS)-1)
  unit=p['POST_EFF']*mult;G=unit*(t+h);sg=d['sd_gk0'];eff=d['gk_eff'][a]
  if mask==0:
   X=np.column_stack([np.ones(len(t)),w[a],d['zk'][a]])
   e=u-X@np.linalg.lstsq(X,u,rcond=None)[0]; e/=e@u
   residual=e@(d['gk'][a]/sg-G)
   factors=[G.sum()/(unit*(x*t+y*h)).sum() for k,x,y in sc[1:6]]
   out=[]
  gaps=[]
  for j,key in enumerate(names):
   k,x,y=sc[j if j<len(sc) else j-len(sc)+1]
   g=unit*u if k=='cap' else unit*(x*t+y*h)
   if j>=len(sc):g*=factors[j-len(sc)]
   score=eff+sg*(g-G);cut=np.partition(score,-4000)[-4000];win=score>=cut
   gap=100*(win[rich].sum()/(able&(w>=hi)).sum()-win[poor].sum()/(able&(w<=lo)).sum());gaps.append(gap)
   if mask==0:
    beta=residual+e@g;avg=g[u].mean()
    if j==0:
     assert max(abs(gap-100*(r.base_rich40-r.base_poor40)),abs(beta-r.naive_est_i),abs(avg-r.naive_true_post),abs(u.mean()-r.base_post_share))<1e-11,(i,gap,beta,avg)
    out.append(dict(draw=i,scenario=key,gap=gap,gain=avg,beta=beta,shortfall=avg-beta,residual=residual,delta=gap-gaps[0],term=t.mean(),holiday=h.mean(),both=(t*h).mean(),scale=1 if j<len(sc) else factors[j-len(sc)]))
  phi+=(np.array(gaps)-gaps[0])/(6*math.comb(5,mask.bit_count()))
  if quick:break
 for j,o in enumerate(out):
  if not quick:o.update(tut_shapley=c.shapley_tutoring_gap+phi[j],explained=c.total_gap+o['delta'])
 return out
if __name__=='__main__':
 quick=sys.argv[1]=='quick';start=time.time();rows=[]
 with mp.Pool(6) as pool:
  for n,v in enumerate(pool.imap(one,ref.index),1):
   rows.extend(v)
   if n%30==0 or n in (1,6,342):print(n,time.time()-start,flush=True)
 pd.DataFrame(rows).to_csv(sys.argv[1]+'.csv',index=False)
