"""Resumeable paired arms and exact Shapley on retained B; A is its subset."""
import csv,sys,json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import cfps_common as C
from cfps_runs import one
if __name__=='__main__':
 workers=int(sys.argv[1]); source=Path(sys.argv[2]); out=C.HERE/'battery_B.jsonl'; done=set()
 if out.exists():
  with out.open() as f:done={json.loads(x)['draw'] for x in f if x.strip()}
 with source.open() as f: ids=[int(x['draw']) for x in csv.DictReader(f) if x.get('acc_B')=='1']
 ids=[i for i in ids if i not in done];print('battery B pending',len(ids),'already done',len(done),flush=True)
 with ProcessPoolExecutor(workers) as pool,out.open('a') as f:
  for j,row in enumerate(pool.map(one,ids,chunksize=1),1):
   f.write(json.dumps(row)+'\n');f.flush()
   if j%10==0 or j==len(ids):print('battery',j,'/',len(ids),flush=True)
