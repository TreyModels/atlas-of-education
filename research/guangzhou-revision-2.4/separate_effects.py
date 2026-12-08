"""Separate the two exploratory changes on feasible 2.3-accepted settings."""
import csv, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parent
SOURCE=R.parent/'guangzhou-revision-1.6-home-input'
sys.path.insert(0,str(SOURCE))
import fit_reality_v4 as v4
import gz_v5
from sweep_calibrated import metrics

def run(row):
    i=int(row['draw']); _, _, _, _, seed, kw=v4.setting(i)
    out={'draw':i, 'seed':seed}
    for name, patch in [('noncognitive_only',{'N_WEIGHT':float(row['N_WEIGHT'])}), ('post_only',{'POST_EFF':float(row['POST_EFF_24'])})]:
        d=gz_v5.run(n=40000,seed=seed,**{**kw,**patch})
        out.update(metrics(d,name))
    return out

if __name__=='__main__':
    with (R/'exploratory_results.csv').open() as f:
        inputs=[row for row in csv.DictReader(f) if row['baseline_accepted']=='1']
    with ProcessPoolExecutor(4) as pool:
        rows=list(pool.map(run,inputs,chunksize=4))
    with (R/'separate_effects.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    print('completed',len(rows),'baseline-accepted settings')
