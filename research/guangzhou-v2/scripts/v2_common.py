"""Guangzhou model v2: shared configuration. See ../reports/V2_SPEC.md (written and committed before any v2 run).

v2 = the CFPS/Yang recalibration (corrected PRE_SLOPE range, commit 2a25a0d8) + two structural changes in
gz_v6 (HOME_WSHARE, BOARD_SEL), each drawn from a declared prior on a NEW seed stream so that all 42 earlier
inputs and every cohort random number keep their frozen values. Frozen modules are imported unmodified.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / 'outputs'
RESEARCH = ROOT.parent
sys.path.insert(0, str(RESEARCH / 'guangzhou-cfps-recal' / 'scripts'))
sys.path.insert(0, str(HERE))

import cfps_common as C          # noqa: E402  (imports the frozen modules; patches ranges in memory only)
import gz_v6                     # noqa: E402
from cfps_common import gz_v5, metrics, N_PUPILS, local_demand, quartile_ratios  # noqa: E402,F401

# Corrected PRE_SLOPE range (2a25a0d8). PRE_SHARE and BAN_RED as in the CFPS recalibration.
C.CFPS['PRE_SLOPE'] = (0.10, 1.00)

V2_SALT = 20261213
PRIORS = {'HOME_WSHARE': (0.0, 1.0), 'BOARD_SEL': (-1.0, 1.0)}


def draw_v2(i):
    u = np.random.default_rng([V2_SALT, int(i)]).random(2)
    lo, hi = PRIORS['HOME_WSHARE']; a, b = PRIORS['BOARD_SEL']
    return {'HOME_WSHARE': float(lo + (hi - lo) * u[0]), 'BOARD_SEL': float(a + (b - a) * u[1])}


def setting(i):
    """(p, q, r, s, seed, kw) for v2 draw i: CFPS-recalibrated frozen inputs + the two v2 inputs."""
    C.set_ranges('cfps')
    p, q, r, s, seed, kw = C.setting(i)
    return p, q, r, s, seed, {**kw, **draw_v2(i)}


def run(seed, **kw):
    return gz_v6.run(n=N_PUPILS, seed=seed, **kw)


def accept_B(row):
    """Primary v2 filter = the corrected CFPS filter B (frozen pre/post shares and R2zk windows, local
    demand < 0.9, the three CFPS/Yang moments; the CIEFR pre-ratio window replaced by the CFPS gradient)."""
    return C.accept_B(row)


def accept_A(row):
    return C.accept_A(row)


def shortfall(d, kw):
    """Paper C diagnostic (as in technical section F9c): observational OLS coefficient on any post-gate tutoring
    among academic pupils, controlling log wealth and standardised zhongkao, vs the mean assigned gain."""
    a = d['acad']
    D = (d['term'] | d['hol'])[a]
    X = np.column_stack([np.ones(a.sum()), D, d['logw'][a], d['zk'][a] / d['sd_zk0']])
    beta = float(np.linalg.lstsq(X, d['gk'][a] / d['sd_gk0'], rcond=None)[0][1])
    t = d['tal']; tr = (t.argsort().argsort() + .5) / len(t)
    gain = (kw['POST_EFF'] * (d['term'].astype(float) + d['hol']) * (1 + kw['TUT_TAL_SLOPE'] * (2 * tr - 1)))[a][D]
    g = float(gain.mean()) if gain.size else float('nan')
    return beta, g
