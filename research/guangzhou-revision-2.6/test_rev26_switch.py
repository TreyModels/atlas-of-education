"""Revision 2.6 gate: PRE_SLOPE = 1.0 reproduces Revision 2.5 exactly; PRE_SLOPE changes only pre-gate demand."""
import sys
import numpy as np
from rev26_common import v4, gz_v5, metrics, N_PUPILS, arms26

COUNT = int(sys.argv[1]) if len(sys.argv) > 1 else 40
bad = 0
for i in range(COUNT):
    *_, seed, kw = v4.setting(i)
    a25 = arms26(kw, i)['rev25']
    x = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **a25), 'b')
    y = metrics(gz_v5.run(n=N_PUPILS, seed=seed, **a25, PRE_SLOPE=1.0), 'b')
    if any(abs(x[m] - y[m]) > 1e-12 for m in x):
        bad += 1; print('FAIL defaults differ at setting', i)
*_, seed, kw = v4.setting(0)
b = gz_v5.run(n=N_PUPILS, seed=seed, **kw)
s = gz_v5.run(n=N_PUPILS, seed=seed, **kw, PRE_SLOPE=0.5)
if not np.array_equal(b['logw'], s['logw']) or not np.array_equal(b['tal'], s['tal']):
    bad += 1; print('FAIL PRE_SLOPE changed the population')
exp = np.clip(kw.get('PRE_SHARE', gz_v5.P['PRE_SHARE']) * (1 + 0.5 * (2 * b['wr'] - 1)), 0, 1)
if not np.allclose(s['pre_base'], exp):
    bad += 1; print('FAIL pre_base does not follow PRE_SHARE*(1+s*(2wr-1))')
if np.array_equal(b['pre'], s['pre']):
    bad += 1; print('FAIL PRE_SLOPE had no effect on take-up')
print('checked', COUNT, 'settings + pupil-level cases;', 'PASS' if bad == 0 else f'FAIL ({bad})')
sys.exit(1 if bad else 0)
