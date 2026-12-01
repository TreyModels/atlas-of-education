"""Summarize draws_fit2.csv and fitted_contrasts_v2.csv into summary_fit2.json (compare summary_fit.json)."""
import csv, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent
R = list(csv.DictReader((ROOT / 'draws_fit2.csv').open()))
C = list(csv.DictReader((ROOT / 'fitted_contrasts_v2.csv').open()))
c = lambda k, m=None: (lambda x: x if m is None else x[m])(np.array([float(r[k]) for r in R]))
acc = c('accepted') == 1
r4 = lambda v: round(float(v), 4)
q = lambda x: [r4(v) for v in np.quantile(x, [.5, .05, .95])]
out = {'settings': len(R), 'accepted': int(acc.sum()),
       'targets': {'pre_share': [0.15, 0.30], 'post_share': [0.20, 0.40], 'R2zk': [0.08, 0.17]}}
gap = lambda arm, m=None: c(f'{arm}_rich40', m) - c(f'{arm}_poor40', m)

for name, m in (('all', np.ones(len(R), bool)), ('fitted', acc)):
    d = {k: q(c('fit_' + k, m)) for k in ['poor40', 'rich40', 'poor10', 'rich10', 'S', 'Sstar', 'T', 'support',
                                          'pre_share', 'post_share', 'R2zk', 'R2gk']}
    d['gap'] = q(gap('fit', m))
    d['S_below_1'] = r4((c('fit_S', m) < 1).mean())
    d['Sstar_above_1'] = r4((c('fit_Sstar', m) > 1).mean())
    d['tutoring_effect_gap_pp'] = q(100 * (gap('fit', m) - gap('notut', m)))
    d['tutoring_effect_poor_pp'] = q(100 * (c('fit_poor40', m) - c('notut_poor40', m)))
    d['tutoring_share_of_gap'] = q((gap('fit', m) - gap('notut', m)) / gap('fit', m))
    out[name] = d

# differential decay: fit (home fades slower) minus same (single decay)
def paired(f, s, m=acc): return q(f[m] - s[m])
dd = {}
for k, f, s in (('S', c('fit_S'), c('same_S')), ('poor40', c('fit_poor40'), c('same_poor40')),
                ('rich40', c('fit_rich40'), c('same_rich40')), ('gap', gap('fit'), gap('same'))):
    dd[k + '_fit_minus_same'] = paired(f, s)
dd['share_S_rises'] = r4((c('fit_S')[acc] > c('same_S')[acc]).mean())
dd['same_arm_S'] = q(c('same_S', acc)); dd['same_arm_gap'] = q(gap('same', acc))
hf = c('HOME_FADE_RATIO')
def thirds(x, m):
    """Tercile labels 0/1/2 of x defined on mask m."""
    e = np.quantile(x[m], [1/3, 2/3]); return np.searchsorted(e, x, side='right')
t = thirds(hf, acc); dd['by_HOME_FADE_RATIO_thirds'] = []
for g in range(3):
    mm = acc & (t == g)
    dd['by_HOME_FADE_RATIO_thirds'].append({'range': [r4(hf[mm].min()), r4(hf[mm].max())], 'n': int(mm.sum()),
        'S_fit_median': r4(np.median(c('fit_S', mm))), 'S_same_median': r4(np.median(c('same_S', mm))),
        'S_diff_median': r4(np.median(c('fit_S', mm) - c('same_S', mm))),
        'gap_diff_median': r4(np.median(gap('fit', mm) - gap('same', mm)))})
out['differential_decay'] = dd

# complementarity
ts = c('TUT_TAL_SLOPE'); t = thirds(ts, acc); comp = []
for g in range(3):
    mm = acc & (t == g)
    comp.append({'range': [r4(ts[mm].min()), r4(ts[mm].max())], 'n': int(mm.sum()),
                 'poor40': r4(np.median(c('fit_poor40', mm))), 'rich40': r4(np.median(c('fit_rich40', mm))),
                 'gap': r4(np.median(gap('fit', mm))),
                 'tutoring_effect_gap_pp': r4(np.median(100 * (gap('fit', mm) - gap('notut', mm)))),
                 'tutoring_effect_poor_pp': r4(np.median(100 * (c('fit_poor40', mm) - c('notut_poor40', mm)))),
                 'tutoring_effect_rich_pp': r4(np.median(100 * (c('fit_rich40', mm) - c('notut_rich40', mm)))),
                 'T': r4(np.median(c('fit_T', mm)))})
out['complementarity_by_TUT_TAL_SLOPE_thirds'] = comp

# one-way thirds among accepted
ONE = ['DECAY', 'HOME_FADE_RATIO', 'HOME', 'TEACH_ZONE', 'TEACH_SD', 'NOISE', 'PRE_EFF', 'POST_EFF',
       'TUT_TAL_SLOPE', 'HOME_HS', 'BOARD_HOME', 'TAL_WEALTH', 'NONHUKOU']
tab = {}
for k in ONE:
    x = c(k); t = thirds(x, acc); rows = []
    for g in range(3):
        mm = acc & (t == g)
        rows.append({'range': [r4(x[mm].min()), r4(x[mm].max())], 'n': int(mm.sum()),
                     **{m_: r4(np.median(c('fit_' + m_, mm))) for m_ in ('poor40', 'rich40', 'S', 'T')}})
    tab[k] = rows
out['one_way_thirds_accepted'] = tab

# partial rank correlations among accepted
rk = lambda x: np.argsort(np.argsort(x)).astype(float)
inputs = [k for k in R[0] if k not in ('draw', 'seed', 'HS_TEACH_SD', 'DECAY_HOME', 'accepted') and not k.split('_')[0] in ('fit', 'same', 'notut')]
X = np.column_stack([rk(c(k, acc)) for k in inputs]); X = (X - X.mean(0)) / X.std(0)
def prcc(y):
    y = rk(y); res = {}
    for j, k in enumerate(inputs):
        Z = np.column_stack([np.ones(len(y)), np.delete(X, j, axis=1)])
        rx = X[:, j] - Z @ np.linalg.lstsq(Z, X[:, j], rcond=None)[0]
        ry = y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]
        res[k] = float(np.corrcoef(rx, ry)[0, 1])
    return {k: r4(v) for k, v in sorted(res.items(), key=lambda kv: -abs(kv[1]))[:10]}
out['partial_rank_correlations_accepted_top10'] = {m_: prcc(c('fit_' + m_, acc)) for m_ in ('poor40', 'S', 'T')}

# input medians all vs fitted
allin = inputs
shift = {k: (r4(np.median(c(k))), r4(np.median(c(k, acc)))) for k in allin}
rngs = {k: (np.ptp(c(k)) or 1) for k in allin}
out['input_median_all_vs_fitted'] = dict(sorted(shift.items(), key=lambda kv: -abs(kv[1][1] - kv[1][0]) / rngs[kv[0]]))

# contrasts
cc = lambda k: np.array([float(r[k]) for r in C])
qq = lambda x: [r4(100 * v) for v in np.quantile(x, [.5, .05, .95])]   # percentage points
cg = lambda a: cc(a + '_rich40') - cc(a + '_poor40')
def diff(a, b):
    return {'poor40_pp': qq(cc(a + '_poor40') - cc(b + '_poor40')), 'rich40_pp': qq(cc(a + '_rich40') - cc(b + '_rich40')),
            'gap_pp': qq(cg(a) - cg(b)), 'S': [r4(v) for v in np.quantile(cc(a + '_S') - cc(b + '_S'), [.5, .05, .95])]}
con = {'n': len(C), 'format': '[median, p05, p95] paired differences; poor40/rich40/gap in percentage points',
       'level_medians': {a: {'poor40': r4(np.median(cc(a + '_poor40'))), 'rich40': r4(np.median(cc(a + '_rich40'))),
                             'S': r4(np.median(cc(a + '_S')))} for a in ('base', 'boarding', 'allday', 'nohome', 'nozone', 'nopre')},
       'boarding_vs_base': diff('boarding', 'base'), 'allday_vs_base': diff('allday', 'base'),
       'allday_minus_boarding': diff('allday', 'boarding'),
       'switch_off_HOME=0_minus_base': diff('nohome', 'base'), 'switch_off_TEACH_ZONE=0_minus_base': diff('nozone', 'base'),
       'switch_off_PRE_EFF=0_minus_base': diff('nopre', 'base')}
out['contrasts_accepted'] = con

# previous fit
old = json.loads((ROOT / 'summary_fit.json').read_text())
prev = old['fitted']; new = out['fitted']
out['previous_fit_fitted'] = {'settings': old['settings'], 'accepted': old['accepted'], 'block': prev}
out['comparison_fitted_median_prev_vs_new'] = {k: [prev[pk][0] if isinstance(prev[pk], list) else prev[pk],
                                                  new[k][0] if isinstance(new[k], list) else new[k]]
                                              for k, pk in (('poor40', 'poor40'), ('rich40', 'rich40'), ('gap', 'gap40'), ('S', 'S'), ('Sstar', 'Sstar'),
                                                            ('T', 'T'), ('S_below_1', 'S_below_1'), ('tutoring_share_of_gap', 'tutoring_share_of_gap'),
                                                            ('tutoring_effect_gap_pp', 'tutoring_effect_gap_pp'))}
(ROOT / 'summary_fit2.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps({k: out[k] for k in ('settings', 'accepted', 'fitted', 'differential_decay', 'complementarity_by_TUT_TAL_SLOPE_thirds',
                  'partial_rank_correlations_accepted_top10', 'contrasts_accepted', 'comparison_fitted_median_prev_vs_new')}, indent=None))
