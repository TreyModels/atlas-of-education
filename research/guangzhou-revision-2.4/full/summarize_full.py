"""Task D: summarize everything into summary_full.json. Reads full_results.csv, repeat_results.csv, scaling_check_all.csv."""
import hashlib, json
import numpy as np
import pandas as pd
from common import HERE, V24, SOURCE, SCREEN

d = pd.read_csv(HERE / 'full_results.csv')
arch = pd.read_csv(SOURCE / 'draws_fit4.csv')
expl = pd.read_csv(V24 / 'exploratory_results.csv')
ARMS = ['v24', 'floor_only', 'boardtal_only', 'compinv_only', 'full']
MET = ['S', 'Sstar', 'T', 'poor40', 'rich40']
out = {}

def q(x):
    x = pd.Series(x).replace([np.inf, -np.inf], np.nan).dropna()
    return {'n': int(len(x)), 'median': float(x.median()), 'p05': float(x.quantile(.05)), 'p95': float(x.quantile(.95))} if len(x) else None

# 1. Checks against earlier runs
m = d.merge(arch, on='draw', suffixes=('', '_arch'))
out['check_baseline_vs_2.3_max_abs_diff'] = {k: float((m['baseline_' + k] - m['fit_' + k]).abs().max()) for k in ['S', 'Sstar', 'T', 'pre_share', 'post_share']}
m2 = d.merge(expl, on='draw', suffixes=('', '_expl'))
out['check_v24_vs_exploratory_max_abs_diff'] = {k: float((m2['v24_' + k] - m2['v24_' + k + '_expl']).abs().max()) for k in ['S', 'Sstar', 'T']}
out['nonfinite'] = {f'{a}_{k}': int((~np.isfinite(d[f'{a}_{k}'])).sum()) for a in ['baseline'] + ARMS for k in MET}

# 2. Every arm at every admission-screen threshold
out['by_screen'] = {}
for thr in [0.80, 0.85, 0.90, 0.95, None]:
    sub = d if thr is None else d[d.local_demand < thr]
    acc = sub[sub.baseline_accepted == 1]
    block = {'simulated': int(len(sub)), 'accepted': {a: int(sub[a + '_accepted'].sum()) for a in ['baseline'] + ARMS}, 'paired_change_among_baseline_accepted': {}}
    for a in ARMS:
        block['paired_change_among_baseline_accepted'][a] = {k: q(acc[f'{a}_{k}'] - acc[f'baseline_{k}']) for k in MET}
    block['levels_among_own_accepted'] = {a: {k: q(sub[sub[a + '_accepted'] == 1][f'{a}_{k}']) for k in MET} for a in ['baseline'] + ARMS}
    out['by_screen']['none' if thr is None else str(thr)] = block

# 3. Repeated cohorts: is each change bigger than the chance variation between groups of pupils?
rep = pd.read_csv(HERE / 'repeat_results.csv')
orig = d[['draw'] + [f'{a}_{k}' for a in ['baseline', 'v24', 'full'] for k in MET]].assign(k=0)
allc = pd.concat([orig, rep[orig.columns]], ignore_index=True)
out['repeat_cohorts'] = {'settings': int(rep.draw.nunique()), 'cohorts_per_setting': int(allc.groupby('draw').size().max())}
for a in ['v24', 'full']:
    for k in ['S', 'Sstar']:
        ch = allc.assign(c=allc[f'{a}_{k}'] - allc[f'baseline_{k}']).query('draw in @rep.draw.unique()')
        g = ch.groupby('draw').c
        out['repeat_cohorts'][f'{a}_{k}'] = {
            'median_of_setting_mean_change': float(g.mean().median()),
            'median_within_setting_sd_of_change': float(g.std().median()),
            'share_settings_all_cohorts_same_sign': float(g.apply(lambda x: (x > 0).all() or (x < 0).all()).mean()),
            'baseline_level_within_setting_sd_median': float(allc.query('draw in @rep.draw.unique()').groupby('draw')[f'baseline_{k}'].std().median())}

# 4. Scaling check on all 735
sc = pd.read_csv(HERE / 'scaling_check_all.csv')
out['scaling_check_all'] = {'difference': q(sc.difference), 'relative_difference': q(sc.relative_difference), 'track_changed': q(sc.fraction_academic_membership_changed)}

# 5. Which assumptions matter most: binned first-order index, var(E[Y|X]) / var(Y), 20 equal-count bins, 200 bootstraps
rng = np.random.default_rng(20261204)
sub = d[d.local_demand < SCREEN].copy()
sub['change_S_full'] = sub.full_S - sub.baseline_S
inputs = [c for c in d.columns if c.startswith('in_')]
def index(x, y):
    bins = pd.qcut(x.rank(method='first'), 20, labels=False)
    return float(y.groupby(bins).mean().var(ddof=0) / y.var(ddof=0))
out['importance'] = {}
for y in ['full_S', 'full_Sstar', 'change_S_full', 'baseline_S']:
    ok = sub[np.isfinite(sub[y])]
    res = {}
    for x in inputs:
        boots = []
        for _ in range(200):
            b = ok.sample(len(ok), replace=True, random_state=int(rng.integers(1 << 31)))
            boots.append(index(b[x].reset_index(drop=True), b[y].reset_index(drop=True)))
        res[x[3:]] = {'index': index(ok[x], ok[y]), 'p05': float(np.quantile(boots, .05)), 'p95': float(np.quantile(boots, .95))}
    out['importance'][y] = dict(sorted(res.items(), key=lambda kv: -kv[1]['index']))

out['sha256'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(HERE.glob('*')) if p.suffix in ('.py', '.csv') and p.name != 'summary_full.json'}
(HERE / 'summary_full.json').write_text(json.dumps(out, indent=2, allow_nan=False) + '\n')
print(json.dumps({k: out[k] for k in ['check_baseline_vs_2.3_max_abs_diff', 'check_v24_vs_exploratory_max_abs_diff', 'repeat_cohorts']}, indent=2))
