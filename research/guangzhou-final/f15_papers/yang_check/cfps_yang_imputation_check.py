"""Aggregate-only: does Yang's total-minus-school imputation of tutoring spend reproduce his 2020 participation (0.678)?
Mimics his code: -8/-1 -> missing (data_processing L418); school = wd501b, imputed total-tutor if missing (R L137-143);
tutor = wd503r, imputed max(total - school, 0) if missing (R L144-150); tutor_any = tutor > 0 | class == 1 (R L431-435).
Population: ages 12-18, household income > 0 (our build). Prints rates and rounded counts only (min cell 30)."""
import importlib.util, json, os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cc', os.path.join(HERE, '..', '..', '..', 'guangzhou-v1.2', 'cfps', 'cfps_calibration.py'))
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
data = os.path.expanduser('~/Downloads/CFPS')
out = {}
for year in (2020, 2022):
    D, _ = cc.build(data, year)
    raw = None
    for part, pre in (('proxy', 'w'), ('person', 'p')):
        P = cc.find(data, year, part)
        with pd.read_stata(P, iterator=True) as r:
            cols = list(r.variable_labels().keys())
        m = {}
        for k, names in (('total', ('wd5total', 'pd5total')), ('school', ('wd501b', 'pd501b')), ('tutor', ('wd503r', 'pd503r'))):
            c = next((n for n in names if n in cols), None)
            if c: m[c] = k
        if not m: continue
        df = pd.read_stata(P, columns=['pid'] + list(m), convert_categoricals=False).apply(pd.to_numeric, errors='coerce')
        df = df.rename(columns=m).dropna(subset=['pid']).drop_duplicates('pid').set_index('pid')
        df = df.replace({-8: np.nan, -1: np.nan})
        raw = df if raw is None else raw.combine_first(df)
    for c in ('total', 'school', 'tutor'):
        D[c] = raw[c].reindex(D.index) if c in raw else np.nan
    pop = D['age'].between(12, 18) & D['linc'].notna()
    X = D[pop].copy()
    school = np.where(X.school.isna() & X.tutor.notna() & X.total.notna(), np.maximum(X.total - X.tutor, 0), X.school)
    imputed = X.tutor.isna() & ~np.isnan(school) & X.total.notna()
    tutor = np.where(imputed, np.maximum(X.total - school, 0), X.tutor)
    cls = X['any']
    ours = np.where((cls == 1) | (X.tutor > 0), 1.0, np.where(cls.notna() | X.tutor.notna(), 0.0, np.nan))
    yang = ((tutor > 0) | (cls == 1)).astype(float)          # R as.integer(): NA|FALSE -> NA in R; here NA counted 0 (see note)
    yang_na = np.where((tutor > 0) | (cls == 1), 1.0, np.where(np.isnan(tutor) | cls.isna(), np.nan, 0.0))
    w = X['w'].to_numpy(float)
    def rate(y, weighted):
        ok = np.isfinite(y) & (w > 0 if weighted else True)
        if ok.sum() < cc.MIN_N: return None
        return round(float(np.average(y[ok], weights=w[ok] if weighted else None)), 3)
    nonatt = (cls == 0).to_numpy()
    out[year] = {
        'n_population': cc.rn(int(len(X))),
        'n_tutor_spend_imputed': cc.rn(int(imputed.sum())),
        'share_imputed_among_non_attenders': round(float(imputed[nonatt].mean()), 3) if nonatt.sum() >= 30 else None,
        'share_imputed_positive_among_imputed': round(float((tutor[imputed.to_numpy()] > 0).mean()), 3) if imputed.sum() >= 30 else None,
        'ours_class_or_reported_spend': {'weighted': rate(ours, True), 'unweighted': rate(ours, False)},
        'yang_rule_NA_as_0': {'weighted': rate(yang, True), 'unweighted': rate(yang, False)},
        'yang_rule_R_NA_dropped': {'weighted': rate(yang_na, True), 'unweighted': rate(yang_na, False)},
    }
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, 'cfps_yang_imputation_check.json'), 'w'), indent=1)
