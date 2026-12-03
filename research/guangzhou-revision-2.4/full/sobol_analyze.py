"""Big server, part 4: compute the importance ranking from sobol_N{N_BASE}_*.csv.

Usage: python3 sobol_analyze.py N_BASE
For each outcome and input: first-order share (the input alone) and total share (the input including all its interactions),
Saltelli (2010) / Jansen estimators, with 5-95% bootstrap ranges over base rows (500 resamples). Writes sobol_summary.json.
Base rows with any non-finite outcome value are dropped for that outcome and counted.
"""
import json, sys
import numpy as np
import pandas as pd
from common import HERE
import sobol_design as sd

n_base = int(sys.argv[1])
df = pd.concat([pd.read_csv(p) for p in sorted(HERE.glob(f'sobol_N{n_base}_*_*.csv'))]).drop_duplicates('run').set_index('run').sort_index()
total = n_base * (sd.D + 2)
assert list(df.index) == list(range(total)), f'missing runs: have {len(df)}, need {total}'
assert not df['error'].fillna('').astype(bool).any(), 'some runs have errors'
rng = np.random.default_rng(20261205)
out = {'n_base': n_base, 'inputs': sd.D, 'runs': total, 'cohort_seed': sd.COHORT_SEED, 'outcomes': {}}
for y in ['S', 'Sstar', 'T', 'poor40', 'rich40', 'pre_share', 'post_share', 'R2zk']:
    v = df[y].to_numpy().reshape(sd.D + 2, n_base)
    fA, fB, fAB = v[0], v[1], v[2:]
    ok = np.isfinite(fA) & np.isfinite(fB) & np.isfinite(fAB).all(axis=0)
    fA, fB, fAB = fA[ok], fB[ok], fAB[:, ok]

    def est(idx):
        a, b, ab = fA[idx], fB[idx], fAB[:, idx]
        var = np.var(np.concatenate([a, b]))
        first = np.mean(b * (ab - a), axis=1) / var
        tot = 0.5 * np.mean((a - ab) ** 2, axis=1) / var
        return first, tot
    first, tot = est(np.arange(ok.sum()))
    boots = [est(rng.integers(0, ok.sum(), ok.sum())) for _ in range(500)]
    bf = np.array([b[0] for b in boots]); bt = np.array([b[1] for b in boots])
    res = {name: {'first_order': float(first[d]), 'first_p05': float(np.quantile(bf[:, d], .05)), 'first_p95': float(np.quantile(bf[:, d], .95)),
                  'total': float(tot[d]), 'total_p05': float(np.quantile(bt[:, d], .05)), 'total_p95': float(np.quantile(bt[:, d], .95))}
           for d, name in enumerate(sd.NAMES)}
    out['outcomes'][y] = {'base_rows_used': int(ok.sum()), 'base_rows_dropped_nonfinite': int((~ok).sum()),
                          'sum_first_order': float(first.sum()),
                          'ranking': dict(sorted(res.items(), key=lambda kv: -kv[1]['total']))}
(HERE / 'sobol_summary.json').write_text(json.dumps(out, indent=2, allow_nan=False) + '\n')
for y in ('S', 'Sstar'):
    top = list(out['outcomes'][y]['ranking'].items())[:8]
    print(y, [(k, round(v['total'], 3)) for k, v in top])
