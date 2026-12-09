"""Big server, part 4: inputs and ranges for the formal importance ranking (variance-based, Saltelli/Jansen).

Every swept input of the full model (Revision 2.3 ranges, 2.4 changes, the three new ideas): 42 inputs.
POST_EFF uses the 2.4 range (-0.05 to 0.10). DECAY_HOME = DECAY x HOME_FADE_RATIO, as in Revision 2.3.
"""
import numpy as np
from common import v4

import fit_reality_v2 as v2  # noqa: E402  (path set up by common)

RANGES = {k: tuple(b) for k, b in v2.RANGES.items()}
RANGES['POST_EFF'] = (-0.05, 0.10)
RANGES.update({k: tuple(b) for k, b in v2.NEW.items()})
RANGES.update({k: tuple(b) for k, b in v2.NEW2.items()})
RANGES.update({k: tuple(b) for k, b in v4.NEW4.items()})
RANGES['N_WEIGHT'] = (0.0, 0.2)
RANGES.update({'TUT_FLOOR': (0.25, 1.0), 'BOARD_TAL': (0.0, 0.15), 'COMP_INV': (0.0, 0.25)})
NAMES = list(RANGES)
D = len(NAMES)
COHORT_SEED = int(np.random.SeedSequence([v4.SEED, 777]).generate_state(1)[0])   # one fixed group of pupils for every run


def to_kw(x):
    """Turn one row of input values (in NAMES order) into model keyword arguments, built exactly as fit_reality_v4.setting does."""
    v = dict(zip(NAMES, map(float, x)))
    kw = {k: v[k] for k in v2.RANGES}
    kw['HS_TEACH_SD'] = kw['TEACH_SD']
    kw.update({k: v[k] for k in v2.NEW})
    kw.update({'TUT_TAL_SLOPE': v['TUT_TAL_SLOPE'], 'NH_TALENT': False, 'DECAY_HOME': v['DECAY'] * v['HOME_FADE_RATIO']})
    kw.update(v4.FIX4)
    kw.update({k: v[k] for k in v4.NEW4})
    kw.update({k: v[k] for k in ('N_WEIGHT', 'TUT_FLOOR', 'BOARD_TAL', 'COMP_INV')})
    return kw


def matrices(n_base):
    """A and B: n_base x D uniform draws within RANGES. Deterministic for a given n_base."""
    rng = np.random.default_rng(np.random.SeedSequence([v4.SEED, 778, n_base]))
    lo = np.array([RANGES[k][0] for k in NAMES]); hi = np.array([RANGES[k][1] for k in NAMES])
    A = lo + (hi - lo) * rng.random((n_base, D))
    B = lo + (hi - lo) * rng.random((n_base, D))
    return A, B


def row(n_base, j):
    """Run number j of n_base * (D + 2): block 0 = A, block 1 = B, block 2 + d = A with column d taken from B."""
    A, B = matrices(n_base)
    block, b = divmod(j, n_base)
    if block == 0:
        return A[b]
    if block == 1:
        return B[b]
    x = A[b].copy(); x[block - 2] = B[b, block - 2]
    return x
