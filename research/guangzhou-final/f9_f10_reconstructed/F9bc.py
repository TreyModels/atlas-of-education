from F10 import *
import inspect
src=inspect.getsource(gz.run)
old='tail = np.where((sr < .2) | (sr > .8), 2.0, 0.5)'
assert src.count(old)==1
env=dict(np=np,P=gz.P)
exec(src.replace(old,'tail = np.ones(n)'),env)
def check(i):
 p=params(i)
 results=[]
 for k in range(4):
  d=(gz.run if k<2 else env['run'])(**{**p,**({'INSURE':0} if k%2 else {})})
  a=d['acad']
  tr=(np.argsort(np.argsort(d['tal']))+.5)/40000
  gain=p['POST_EFF']*(d['term'].astype(float)+d['hol'])*(1+p['TUT_TAL_SLOPE']*(2*tr-1))
  t=(d['term']|d['hol'])[a]
  y=d['gk'][a]/d['sd_gk0']
  x=np.column_stack([np.ones(len(t)),t,d['logw'][a],d['zk'][a]/d['sd_zk0']])
  est,res,wt=np.linalg.lstsq(x,np.column_stack([y,y-gain[a],gain[a]]),rcond=None)[0][1]
  avg=gain[a][t].mean()
  if k==0:
   assert abs(est-float(ref[i]['reg_est_i']))<1e-11
   assert abs(avg-float(ref[i]['reg_true_post']))<1e-11
  results.append([i,k,avg,est,avg-est,-res,avg-wt])
 return results
if __name__=='__main__':
 import multiprocessing as mp
 with ProcessPoolExecutor(3,mp_context=mp.get_context('fork')) as pool,open('f9_replay.csv','w') as f:
  c=csv.writer(f);c.writerow('i k avg est short residual weight'.split())
  for out in pool.map(check,sorted(ref)): c.writerows(out)
