"""Run with: python3 test_social.py --repo /path/to/atlas-of-education"""
import argparse
import sys
from pathlib import Path
import numpy as np
import social_model as s

p = argparse.ArgumentParser()
p.add_argument('--repo', type=Path, required=True)
args = p.parse_args()
sys.path.insert(0, str(args.repo / 'research/guangzhou-cfps-recal/scripts'))
import cfps_common as c

c.set_ranges('cfps')
for draw in (0, 1, 2):
    *_, seed, kw = c.setting(draw)
    baseline = c.gz_v5.run(n=12000, seed=seed, **kw)
    experimental = s.run(n=12000, seed=seed, **kw)
    for name, value in baseline.items():
        if isinstance(value, np.ndarray):
            assert np.array_equal(value, experimental[name], equal_nan=True), (draw, name)

kw = dict(n=12000, seed=77, BAN_RED=0)
a = s.run(**kw)
b = s.run(**kw, SOC_ACCESS=.8)
assert np.array_equal(a['pre'], b['pre']) and np.array_equal(a['uni'], b['uni'])
time = s.run(**kw, SOC_BOARD_TIME=.5)
assert np.all(time['p_term'] <= a['p_term'] + 1e-15)
assert np.array_equal(time['p_term'][~a['boarder_hs']], a['p_term'][~a['boarder_hs']])
target = s.run(**kw, SOC_CORR=0, SOC_ACCESS=.5, BAN_TARGET=.3)
assert abs(np.mean(target['pre_base']-target['pre_p'])/np.mean(target['pre_base'])-.3) < 1e-12
print('PASS: three-draw identity, no-ban access, boarder time, fixed ban target')
