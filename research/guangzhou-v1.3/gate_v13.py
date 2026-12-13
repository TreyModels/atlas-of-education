"""Gate: gz_v13 with new switches off reproduces v1 (rev26 kept rows) to 1e-12; calibrated run == fixed-input rerun."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'guangzhou-final')); sys.path.insert(0, str(HERE))
import final_common as F, gz_v13, run_v13 as RV
KEYS = ('S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk')
REF = {int(r['draw']): r for r in F.kept_rows()}
bad = 0
for i in sorted(REF)[:40]:
    seed, kw = F.main_setting(i)
    m = F.metrics(gz_v13.run(n=F.N_PUPILS, seed=seed, **kw), 'g')
    bad += not all(abs(m['g_' + k] - float(REF[i]['rev26_' + k])) <= 1e-12 for k in KEYS)
print('v1 reproduced:', 40 - bad, '/ 40')
for i in sorted(REF)[:5]:
    seed, kw = F.main_setting(i); T, _ = RV.targets(i)
    d = gz_v13.run(n=F.N_PUPILS, seed=seed, **kw, CAL13=T)
    d2 = gz_v13.run(n=F.N_PUPILS, seed=seed, **{**kw, **d['cal13']['fixed'], 'SRK13': d['srk13']})
    d3 = gz_v13.run(n=F.N_PUPILS, seed=seed, **{**kw, **d['cal13']['fixed'], 'SRK13': d['srk13'], 'HOME': 0.0, 'HOME_SEL': kw.get('HOME', gz_v13.P['HOME'])})
    print(i, d['cal13']['status'], {k: round(v, 3) for k, v in d['cal13']['got'].items()}, 'targets', {k: round(v, 3) for k, v in T.items()},
          '| rerun identical:', bool(np.array_equal(d['pre'], d2['pre']) and np.array_equal(d['zk'], d2['zk'])),
          '| same takers with home off:', bool(np.array_equal(d['pre'], d3['pre'])))
