from seasonal import *
import types
d=pd.read_csv('full.csv')
source=Path(gz_v5.__file__).read_text()
token='(term.astype(float) + hol)'
assert source.count(token)==1
rows=[]
for key,expression in [('cap','(term | hol).astype(float)'),('zero','0.0'),('t0','hol.astype(float)'),('double','(2.0*(term.astype(float)+hol))')]:
 m=types.ModuleType('test')
 exec(compile(source.replace(token,expression),'test','exec'),m.__dict__)
 for i in ref.index[::57]:
  seed,kw=main_setting(int(i));v=m.run(n=40000,seed=seed,**kw)
  z=metrics(v,'x');gap=100*(z['x_rich40']-z['x_poor40'])
  a=v['acad'];X=np.column_stack([np.ones(a.sum()),(v['term']|v['hol'])[a],v['logw'][a],v['zk'][a]/v['sd_zk0']])
  beta=np.linalg.lstsq(X,v['gk'][a]/v['sd_gk0'],rcond=None)[0][1]
  r=d[(d.draw==i)&(d.scenario==key)].iloc[0]
  rows.append([i,key,abs(beta-r.beta),abs(gap-r.gap)])
v=pd.DataFrame(rows,columns=['draw','scenario','beta_error','gap_error'])
print(v.max(numeric_only=True));assert v[['beta_error','gap_error']].max().max()<1e-11
v.to_csv('validation.csv',index=False)
for arm,x,n in [('both',.002,14),('no_rank',.030,69),('no_tail',.046,140)]:
 r=pd.read_csv('demand_summary.csv').set_index(['arm','scenario']).loc[(arm,'base'),:], 
 assert abs(r[0].shortfall-x)<.0005 and r[0].nonpositive==n
assert len(d)==342*15
