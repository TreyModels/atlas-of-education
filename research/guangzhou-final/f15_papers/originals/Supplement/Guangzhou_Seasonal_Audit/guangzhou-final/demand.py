import seasonal as s
from pathlib import Path
import types, numpy as np,pandas as pd,multiprocessing as mp
s.quick=True
source=Path(s.gz_v5.__file__).read_text()
old='tail = np.where((sr < .2) | (sr > .8), 2.0, 0.5)'
assert source.count(old)==1
flat=types.ModuleType('flat')
exec(compile(source.replace(old,'tail = np.ones(n)'),'flat','exec'),flat.__dict__)
main=s.main_setting; regular=s.gz_v5
def ablate(i):
 seed,p=main(i)
 if arm in ['both','no_rank']:p['INSURE']=0
 return seed,p
if __name__=='__main__':
 # baseline assertion belongs only to the unmodified model
 import inspect
 src=inspect.getsource(s.one).replace('if j==0:', 'if False:')
 exec(src,s.__dict__)
 s.main_setting=ablate
 frames=[]
 for arm in ['both','no_rank','no_tail']:
  s.gz_v5=regular if arm=='no_rank' else flat
  with mp.Pool(3) as pool:rows=pool.map(s.one,s.ref.index)
  df=pd.DataFrame(sum(rows,[]));df['arm']=arm;frames.append(df)
 df=pd.concat(frames);df.to_csv('demand.csv',index=False)
 a=df.groupby(['arm','scenario']).agg(shortfall=('shortfall','median'),nonpositive=('beta',lambda x:sum(x<=0)),below=('shortfall',lambda x:sum(x>0)))
 a.to_csv('demand_summary.csv');print(a.loc[(slice(None),['base','half','double','cap','same_t0']),:])
