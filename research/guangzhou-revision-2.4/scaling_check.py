"""Explore the SD-proxy discrepancy in 64 accepted Revision 2.3 settings."""
import csv, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent/'guangzhou-revision-1.6-home-input'
sys.path.insert(0, str(SOURCE))
import fit_reality_v4 as v4
import gz_v5

def one(i):
    _, _, _, _, seed, kw = v4.setting(i)
    a = gz_v5.run(n=40000, seed=seed, **kw)
    b = gz_v5.run(n=40000, seed=seed, **{**kw, 'PRE_EFF':0., 'POST_EFF':0., 'FT_EFF':0.})
    return {'draw':i, 'seed':seed, 'baseline_sd_proxy':a['sd_gk0'],
            'zero_effect_sd':b['sd_gk0'], 'difference':a['sd_gk0']-b['sd_gk0'],
            'fraction_academic_membership_changed':float(np.mean(a['acad'] != b['acad']))}

if __name__ == '__main__':
    with (SOURCE/'draws_fit4.csv').open() as f:
        ids = [int(r['draw']) for r in csv.DictReader(f) if r['accepted']=='1'][:64]
    with ProcessPoolExecutor(2) as pool:
        results = list(pool.map(one, ids, chunksize=4))
    with (ROOT/'scaling_check.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=results[0]); w.writeheader(); w.writerows(results)
    print('completed',len(results), 'median SD proxy minus zero-effect SD',np.median([r['difference'] for r in results]))
