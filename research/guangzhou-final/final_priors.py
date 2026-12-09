"""Revision 2.4 final, part B: robustness of the importance ranking to non-uniform priors (no model runs).

Re-weights the saved 2.6 rows (kept settings only) with two alternative priors on every uniform input:
  tri  = symmetric triangular prior on each input's sampled range (mode at mid-range)
  edge = Beta(0.5, 0.5) prior on each input's sampled range (mass at both edges)
and reports weighted medians of S, S*, T and of the home/tutoring gap narrowing, plus Kish effective
sample size. Inputs, ranges and rows are the main design's; nothing is re-run.

Usage: python3 final_priors.py. Writes final_priors.json.
"""
import csv
import json
import math

import numpy as np

from final_common import HERE, SRC26, v4
import fit_reality_v2 as v2
from rev25_common import SPEC27
from rev26_common import PRE_SLOPE_RANGE

RANGES = {}
for block in (v2.RANGES, v2.NEW, v2.NEW2, v4.NEW4, SPEC27, {'PRE_SLOPE': PRE_SLOPE_RANGE}):
    RANGES.update({k: tuple(b) for k, b in block.items()})
NAMES = list(RANGES)


def tri_ratio(x, a, b):
    """density(symmetric triangular prior) / density(uniform) on [a, b]."""
    w = b - a
    return 4.0 * (x - a) / w if x <= a + w / 2 else 4.0 * (b - x) / w


def edge_ratio(x, a, b):
    """density(Beta(0.5, 0.5) scaled to [a, b]) / density(uniform)."""
    w = b - a
    return w / (math.pi * math.sqrt(max((x - a) * (b - x), 1e-300)))


def wmedian(values, weights):
    v = np.asarray(values, float)
    wt = np.asarray(weights, float)
    order = np.argsort(v)
    v, wt = v[order], wt[order]
    c = np.cumsum(wt)
    c = c / c[-1]
    return float(v[int(np.searchsorted(c, 0.5))])


def summarise(rows, arms, ratio):
    logw = []
    for r in rows:
        s = 0.0
        for name in NAMES:
            a, b = RANGES[name]
            x = float(r['in_' + name])
            s += math.log(max(ratio(x, a, b), 1e-300))
        logw.append(s)
    lw = np.asarray(logw, float)
    w = np.exp(lw - lw.max())
    ess = float(w.sum() ** 2 / (w ** 2).sum())
    draws = [int(r['draw']) for r in rows]

    def col(prefix):
        return [float(arms[d][prefix]) for d in draws]

    base_T = col('base_T')
    narrow_home = [b - h for b, h in zip(base_T, col('nohome_T'))]
    narrow_tut = [b - t for b, t in zip(base_T, col('notut_T'))]
    out = {'n': len(rows), 'kish_ess': ess}
    for key in ('S', 'Sstar', 'T'):
        out[key] = wmedian(col('base_' + key), w)
    out['narrow_home_T'] = wmedian(narrow_home, w)
    out['narrow_tutoring_T'] = wmedian(narrow_tut, w)
    out['share_tutoring_narrowing_gt_home'] = float(
        np.average([a > b for a, b in zip(narrow_tut, narrow_home)], weights=w))
    return out


if __name__ == '__main__':
    rows = [r for r in csv.DictReader(SRC26.open())
            if r['rev26_accepted4'] == '1' and float(r['local_demand']) < 0.9]
    arms = {int(r['draw']): r for r in csv.DictReader((HERE / 'final_arms.csv').open())}
    rows = [r for r in rows if int(r['draw']) in arms]
    missing = [name for name in NAMES if 'in_' + name not in rows[0]]
    assert not missing, 'input columns missing from rev26 results: %s' % missing
    out = {'n': len(rows), 'inputs': len(NAMES), 'source': 'rev26_results_0_20480.csv kept settings',
           'narrowing_definition': 'base_T - arm_T (positive = removing the source narrows the able gap)',
           'priors': {
               'uniform': summarise(rows, arms, lambda x, a, b: 1.0),
               'triangular': summarise(rows, arms, tri_ratio),
               'edge_beta_0.5_0.5': summarise(rows, arms, edge_ratio)}}
    (HERE / 'final_priors.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1))
