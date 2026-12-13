"""Diagnostic: academic-track gap by survey income, all pupils vs local-hukou pupils, and with private academic excluded."""
import sys, numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'guangzhou-final')); sys.path.insert(0, str(HERE))
import final_common as F, gz_v13, run_v13 as RV
from concurrent.futures import ProcessPoolExecutor
def g(i):
    seed, kw = F.main_setting(i); T, _ = RV.targets(i)
    if F.local_demand(kw) >= 0.9: return None
    try: d = gz_v13.run(n=F.N_PUPILS, seed=seed, **kw, CAL13=T)
    except ValueError: return None
    si = gz_v13.survey_income(d['logw'], seed, T['rel'])
    def gap(mask, y):
        s = si[mask]; lo, hi = np.quantile(s, [.4, .6]); return float(y[mask][s >= hi].mean() - y[mask][s <= lo].mean())
    h = d['hukou']; a = d['acad']; pub = d['public']
    return (gap(np.ones(len(a), bool), a), gap(h, a), gap(h, pub), float(h.mean()), float(a[h].mean()), float(a[~h].mean()), F.metrics(d,'m')['m_R2zk'])
ids = list(np.random.default_rng(7).permutation(20480)[:120])
with ProcessPoolExecutor(100) as p: res = [r for r in p.map(g, ids) if r]
A = np.array(res)
names = ['all pupils', 'local hukou only', 'local hukou, public academic only', 'hukou share', 'acad share hukou', 'acad share non-hukou', 'R2zk']
for k, n in enumerate(names): print(f'{n:36} median {np.median(A[:,k]):.3f}  q10 {np.quantile(A[:,k],.1):.3f}  q90 {np.quantile(A[:,k],.9):.3f}')
ok = (A[:,6] >= .08) & (A[:,6] <= .17)
print('among R2zk-passing worlds: local-hukou gap within CFPS band:', int(((A[:,1] >= -0.008) & (A[:,1] <= 0.156) & ok).sum()), 'of', int(ok.sum()))
