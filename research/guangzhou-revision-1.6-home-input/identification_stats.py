"""Revision 2.3 text-only statistics from existing CSVs (no model rerun): identification of inputs by the fit, induced correlations,
all-draws thirds, edge-case counts. Writes identification_stats.json."""
import json
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent
D = pd.read_csv(ROOT / 'draws_fit4.csv'); IQ = pd.read_csv(ROOT / 'inequality_indices_v4.csv')
acc = D.accepted.values == 1
inputs = list(D.columns[2:list(D.columns).index('fit_T')])
r = lambda v, n=4: round(float(v), n)

def ks(a, b):
    a, b = np.sort(a), np.sort(b); g = np.concatenate([a, b])
    return float(np.max(np.abs(np.searchsorted(a, g, 'right') / len(a) - np.searchsorted(b, g, 'right') / len(b))))
ident = []
for k in inputs:
    x = D[k].values
    if np.std(x) == 0: continue
    ident.append({'input': k, 'sd_accepted': r(x[acc].std(ddof=1)), 'sd_all': r(x.std(ddof=1)), 'sd_ratio': r(x[acc].std(ddof=1) / x.std(ddof=1)),
                  'ks_accepted_vs_all': r(ks(x[acc], x)), 'median_all': r(np.median(x)), 'median_accepted': r(np.median(x[acc]))})
ident.sort(key=lambda d: -d['ks_accepted_vs_all'])

vary = [d['input'] for d in ident]
Ca, Cb = D.loc[acc, vary].corr(), D[vary].corr()
pairs = []
for i, a in enumerate(vary):
    for b in vary[i + 1:]:
        pairs.append({'a': a, 'b': b, 'corr_accepted': r(Ca.loc[a, b], 3), 'corr_all': r(Cb.loc[a, b], 3), 'abs_change': r(abs(Ca.loc[a, b] - Cb.loc[a, b]), 3)})
pairs.sort(key=lambda d: -d['abs_change'])

def thirds(x, m):
    e = np.quantile(x[m], [1 / 3, 2 / 3]); return np.searchsorted(e, x, side='right')
def trow(k, m):
    x = D[k].values; t = thirds(x, m); out = []
    for g in (0, 2):
        mm = m & (t == g)
        out.append({'poor40_pct': r(100 * D.fit_poor40[mm].median(), 1), 'rich40_pct': r(100 * D.fit_rich40[mm].median(), 1),
                    'S': r(D.fit_S[mm].median(), 2), 'T': r(D.fit_T[mm].median(), 2), 'n': int(mm.sum())})
    return {'low': out[0], 'high': out[1]}
allm = np.ones(len(D), bool)
th = {k: {'accepted': trow(k, acc), 'all_draws': trow(k, allm)} for k in ('TAL_WEALTH', 'HOME')}

gap = lambda p, m: D[f'{p}_rich40'][m] - D[f'{p}_poor40'][m]
teff = (gap('fit', acc) - gap('notut', acc)).values
sup = D.fit_support[acc]
# inequality edge case
A = IQ.copy()
ncols = [c for c in ('acad_excessn_loc', 'acad_Cn_loc', 'acad_Cmeritn_loc', 'acad_Cabilityn_loc') if c in A]
nanrows = {c: int(A[c].isna().sum()) for c in A.columns if A[c].isna().any()}
med_all = A[[c for c in A.columns if c not in ('draw', 'seed')]].median()
med_valid = {c: r(med_all[c], 4) for c in ncols}
med_drop = {c: r(A[c].dropna().median(), 4) for c in ncols}
cols_nan = [c for c in nanrows]
mask = A[cols_nan].isna().any(axis=1) if cols_nan else pd.Series(False, index=A.index)
ineq = {'n': len(A), 'nan_columns': nanrows, 'n_rows_with_nan': int(mask.sum()),
        'medians_all_rows_nanmedian': {c: r(np.nanmedian(A[c]), 4) for c in A.columns if c in nanrows},
        'medians_complete_rows_only': {c: r(A.loc[~mask, c].median(), 4) for c in A.columns if c in nanrows}}
ac = D.loc[acc, ['draw', 'fit_S']]
res = {'n_all': len(D), 'n_accepted': int(acc.sum()), 'identification': ident, 'induced_correlations_top': pairs[:15],
       'key_pairs': {f'{a}x{b}': next((p for p in pairs if {p['a'], p['b']} == {a, b}), None) for a, b in
                     (('HOME', 'TAL_WEALTH'), ('PRE_SHARE', 'BAN_RED'), ('HOL_SHARE', 'RHO_DEMAND'), ('TERM_SHARE', 'RHO_DEMAND'))},
       'thirds': th,
       'tutoring_effect_gap_negative_share_accepted': r(np.mean(teff < 0), 4), 'tutoring_effect_gap_negative_n': int((teff < 0).sum()),
       'fit_support_accepted': {'median': r(sup.median(), 4), 'min': r(sup.min(), 4), 'p05': r(sup.quantile(.05), 4)},
       'inequality_edge': ineq}
(ROOT / 'identification_stats.json').write_text(json.dumps(res, indent=1))
print(json.dumps({k: v for k, v in res.items() if k not in ('identification',)}, indent=1))
for d in ident: print(d)
