"""Revision 2.5 gate: new switches off reproduce 2.4; each switch does only what it says.

Run from anywhere: python3 test_rev25_switches.py [n_settings]
"""
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'guangzhou-revision-2.4' / 'full'))
from common import v4, gz_v5, metrics, N_PUPILS  # noqa: E402

COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 40
TOL = 1e-12
OFF = dict(INC_SIGMA=0.7, KG_EFF=0.0, KG_ACC_SHARE=0.0, KG_ACC_GAP=0.0)
bad = 0


def fail(msg):
    global bad
    bad += 1
    print('FAIL', msg)


for i in range(COUNT):
    *_, seed, kw = v4.setting(i)
    a = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **kw), 'b')
    b = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **kw, **OFF), 'b')
    for m in a:
        if abs(a[m] - b[m]) > TOL:
            fail(f'defaults differ at setting {i}, {m}')

# Pupil-level checks on one setting.
*_, seed, kw = v4.setting(0)
base = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
kg = gz_v5.run(n=N_PUPILS, seed=seed, **kw, KG_EFF=0.05)
wr = base['wr']
top = wr >= 1 - 0.0874
d = kg['head'] - base['head']
if not np.allclose(d[top], 0.05) or not np.allclose(d[~top], 0.0):
    fail('KG_EFF must add exactly KG_EFF to the head start of the top KG_SHARE by wealth rank, and nothing else')
if not np.array_equal(base['logw'], kg['logw']):
    fail('KG_EFF changed the population draws')
acc = gz_v5.run(n=N_PUPILS, seed=seed, **kw, KG_ACC_SHARE=0.15, KG_ACC_GAP=0.03)
d = acc['head'] - base['head']
low = wr < 0.15
if not np.allclose(d[low], -0.03) or not np.allclose(d[~low], 0.0):
    fail('KG_ACC_GAP must lower the head start of the bottom KG_ACC_SHARE only')
# INC_SIGMA touches affordability only: skill at 15 and the population are identical.
inc = gz_v5.run(n=N_PUPILS, seed=seed, **kw, MED_INCOME=163_000, INC_SIGMA=0.53)
if not np.array_equal(base['skill15'], inc['skill15']):
    fail('INC_SIGMA / MED_INCOME changed skill at 15')
if not (inc['income'] != base['income']).any():
    fail('INC_SIGMA had no effect on income')
print('checked', COUNT, 'settings + pupil-level cases;', 'PASS' if bad == 0 else f'FAIL ({bad})')
sys.exit(1 if bad else 0)
