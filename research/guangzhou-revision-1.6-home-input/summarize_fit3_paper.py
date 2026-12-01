"""Revision 2.2: the extra numbers quoted in the working paper that summary_fit3.json does not hold.

Reads draws_fit3.csv (accepted settings; same definitions as summarize_fit2.py), fitted_contrasts_v3.csv
(boarding contrasts and switch-offs on the accepted settings, from fitted_contrasts_v3.py) and
inequality_indices_v3.csv. Writes summary_fit3_paper.json. Usage: python3 summarize_fit3_paper.py [draws.csv] [contrasts.csv]
(the same script on draws_fit2.csv reproduces the Revision 2.1 paper's figures).
"""
import csv, json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent
DRAWS = sys.argv[1] if len(sys.argv) > 1 else 'draws_fit3.csv'
CONT = sys.argv[2] if len(sys.argv) > 2 else 'fitted_contrasts_v3.csv'
R = list(csv.DictReader((ROOT / DRAWS).open()))
c = lambda k, m=None: (lambda x: x if m is None else x[m])(np.array([float(r[k]) for r in R]))
acc = c('accepted') == 1
r4 = lambda v: round(float(v), 4)
q = lambda x: [r4(v) for v in np.quantile(x, [.5, .05, .95])]
gap = lambda arm, m=None: c(f'{arm}_rich40', m) - c(f'{arm}_poor40', m)
out = {'draws': DRAWS, 'accepted': int(acc.sum())}

def thirds(x, m):
    e = np.quantile(x[m], [1 / 3, 2 / 3]); return np.searchsorted(e, x, side='right')
def block(mm):
    return {'n': int(mm.sum()), 'poor40': q(c('fit_poor40', mm)), 'rich40': q(c('fit_rich40', mm)), 'gap_pp': q(100 * gap('fit', mm)),
            'S': q(c('fit_S', mm)), 'Sstar': q(c('fit_Sstar', mm)), 'T': q(c('fit_T', mm)),
            'tut_gap_pp': q(100 * (gap('fit', mm) - gap('notut', mm))), 'tut_share': q((gap('fit', mm) - gap('notut', mm)) / gap('fit', mm))}

# targets and take-up
out['fitted_takeup'] = {k: q(c('fit_' + k, acc)) for k in ('pre_share', 'post_share', 'R2zk', 'R2gk')}
out['R2gk_below_R2zk'] = int((c('fit_R2gk', acc) < c('fit_R2zk', acc)).sum())
out['DECAY_HOME_median_fitted'] = r4(np.median(c('DECAY_HOME', acc))); out['DECAY_median_fitted'] = r4(np.median(c('DECAY', acc)))
out['gap_all_20480_median_pp'] = r4(100 * np.median(gap('fit')))
out['difference_of_median_rates_pp'] = r4(100 * (np.median(c('fit_rich40', acc)) - np.median(c('fit_poor40', acc))))

# one-way thirds
ONE = ['DECAY', 'HOME_FADE_RATIO', 'HOME', 'TEACH_SD', 'TEACH_ZONE', 'TAL_WEALTH', 'NOISE', 'NONHUKOU', 'TUT_TAL_SLOPE', 'PRE_EFF',
       'POST_EFF', 'HOME_HS', 'BOARD_HOME', 'SCHOOL_VA', 'ART_SHARE', 'REBAND_PERF', 'PEER', 'TOP_TEACH']
tab = {}
for k in ONE:
    x = c(k); t = thirds(x, acc); rows = []
    for g in range(3):
        mm = acc & (t == g)
        rows.append({'range': [r4(x[mm].min()), r4(x[mm].max())], 'n': int(mm.sum()),
                     **{m_: r4(np.median(c('fit_' + m_, mm))) for m_ in ('poor40', 'rich40', 'S', 'T')}})
    tab[k] = rows
out['one_way_thirds'] = tab

# partial rank correlations
rk = lambda x: np.argsort(np.argsort(x)).astype(float)
inputs = [k for k in R[0] if k not in ('draw', 'seed', 'HS_TEACH_SD', 'DECAY_HOME', 'accepted', 'sd_zk0', 'sd_gk0') and k.split('_')[0] not in ('fit', 'same', 'notut')]
X = np.column_stack([rk(c(k, acc)) for k in inputs]); X = (X - X.mean(0)) / X.std(0)
def prcc(y):
    y = rk(y); res = {}
    for j, k in enumerate(inputs):
        Z = np.column_stack([np.ones(len(y)), np.delete(X, j, axis=1)])
        rx = X[:, j] - Z @ np.linalg.lstsq(Z, X[:, j], rcond=None)[0]
        ry = y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]
        res[k] = float(np.corrcoef(rx, ry)[0, 1])
    return {k: r4(v) for k, v in sorted(res.items(), key=lambda kv: -abs(kv[1]))[:10]}
out['partial_rank_correlations_top10'] = {m_: prcc(c('fit_' + m_, acc)) for m_ in ('poor40', 'S', 'T')}

# DECAY subsets and bands
D = c('DECAY')
out['DECAY_ge_0.5'] = block(acc & (D >= .5))
out['DECAY_bands_fig3'] = {lab: block(acc & m) for lab, m in (('lt0.3', D < .3), ('0.3-0.6', (D >= .3) & (D < .6)), ('ge0.6', D >= .6))}

# differential decay
dd = {}
for k, f, s in (('poor40', c('fit_poor40'), c('same_poor40')), ('rich40', c('fit_rich40'), c('same_rich40')), ('gap_pp', 100 * gap('fit'), 100 * gap('same')),
                ('S', c('fit_S'), c('same_S')), ('Sstar', c('fit_Sstar'), c('same_Sstar')), ('T', c('fit_T'), c('same_T'))):
    dd[k + '_fit_minus_same'] = q((f - s)[acc]) if k != 'poor40' and k != 'rich40' else q(100 * (f - s)[acc])
dd['same_arm_S'] = q(c('same_S', acc)); dd['same_arm_gap_pp'] = q(100 * gap('same', acc)); dd['same_arm_S_below_1'] = r4((c('same_S', acc) < 1).mean())
dd['fit_arm_S_below_1'] = r4((c('fit_S', acc) < 1).mean()); dd['median_gap_fit_pp'] = r4(100 * np.median(gap('fit', acc)))
hf = c('HOME_FADE_RATIO'); t = thirds(hf, acc); dd['by_HOME_FADE_RATIO_thirds'] = []
for g in range(3):
    mm = acc & (t == g)
    dd['by_HOME_FADE_RATIO_thirds'].append({'range': [r4(hf[mm].min()), r4(hf[mm].max())], 'n': int(mm.sum()),
        'S_fit_median': r4(np.median(c('fit_S', mm))), 'S_same_median': r4(np.median(c('same_S', mm))),
        'S_diff_median': r4(np.median(c('fit_S', mm) - c('same_S', mm))), 'gap_diff_median_pp': r4(100 * np.median(gap('fit', mm) - gap('same', mm)))})
out['differential_decay'] = dd
out['HOME_FADE_RATIO_below_third'] = block(acc & (hf < 1 / 3))

# complementarity
ts = c('TUT_TAL_SLOPE'); t = thirds(ts, acc); comp = []
for g in range(3):
    mm = acc & (t == g)
    comp.append({'range': [r4(ts[mm].min()), r4(ts[mm].max())], 'n': int(mm.sum()),
                 'poor40': r4(np.median(c('fit_poor40', mm))), 'rich40': r4(np.median(c('fit_rich40', mm))), 'gap_pp': r4(100 * np.median(gap('fit', mm))),
                 'tut_gap_pp': r4(np.median(100 * (gap('fit', mm) - gap('notut', mm)))),
                 'tut_poor_pp': r4(np.median(100 * (c('fit_poor40', mm) - c('notut_poor40', mm)))),
                 'tut_rich_pp': r4(np.median(100 * (c('fit_rich40', mm) - c('notut_rich40', mm))))})
out['complementarity_thirds'] = comp
out['TUT_TAL_SLOPE_gt_2_3'] = block(acc & (ts > 2 / 3))
out['strong_effects'] = block(acc & (c('PRE_EFF') >= .1) & (c('POST_EFF') >= 0.066))
if 'sd_zk0' in R[0]: out['scaling_factors_pct_too_small'] = {'zk': q(100 * (1 - 1 / c('sd_zk0', acc))), 'gk': q(100 * (1 - 1 / c('sd_gk0', acc))),
                                       'zk_factor': q(c('sd_zk0', acc)), 'gk_factor': q(c('sd_gk0', acc)),
                                       'zk_all': q(100 * (1 - 1 / c('sd_zk0'))), 'gk_all': q(100 * (1 - 1 / c('sd_gk0')))}

# fitted contrasts (boarding and switch-offs)
if (ROOT / CONT).exists():
    C = list(csv.DictReader((ROOT / CONT).open()))
    cc = lambda k: np.array([float(r[k]) for r in C]); cg = lambda a: cc(a + '_rich40') - cc(a + '_poor40')
    qq = lambda x: [r4(100 * v) for v in np.quantile(x, [.5, .05, .95])]
    def diff(a, b):
        return {'poor40_pp': qq(cc(a + '_poor40') - cc(b + '_poor40')), 'rich40_pp': qq(cc(a + '_rich40') - cc(b + '_rich40')), 'gap_pp': qq(cg(a) - cg(b)),
                'S': [r4(v) for v in np.quantile(cc(a + '_S') - cc(b + '_S'), [.5, .05, .95])]}
    out['contrasts'] = {'n': len(C), 'level_medians': {a: {'poor40': r4(np.median(cc(a + '_poor40'))), 'rich40': r4(np.median(cc(a + '_rich40'))),
                        'gap_pp': r4(100 * np.median(cg(a))), 'S': r4(np.median(cc(a + '_S')))} for a in ('base', 'boarding', 'allday', 'nohome', 'nozone', 'nopre')},
        'boarding_vs_base': diff('boarding', 'base'), 'allday_vs_base': diff('allday', 'base'), 'allday_minus_boarding': diff('allday', 'boarding'),
        'HOME0_minus_base': diff('nohome', 'base'), 'TEACH_ZONE0_minus_base': diff('nozone', 'base'), 'PRE_EFF0_minus_base': diff('nopre', 'base')}

# second-gate bundle (second_gate_v3.py)
if DRAWS == 'draws_fit3.csv' and (ROOT / 'second_gate_v3.csv').exists():
    G = list(csv.DictReader((ROOT / 'second_gate_v3.csv').open())); gc = lambda k: np.array([float(r[k]) for r in G])
    out['second_gate_bundle'] = {'n': len(G), **{k + '_excess_removed': q((gc('base_' + k) - gc('nopost_' + k)) / (gc('base_' + k) - 1)) for k in ('Sstar', 'T')},
                                 **{k + '_level_medians': [r4(np.median(gc('base_' + k))), r4(np.median(gc('nopost_' + k)))] for k in ('Sstar', 'T')}}

# inequality extras
IQ = list(csv.DictReader((ROOT / 'inequality_indices_v3.csv').open())) if DRAWS == 'draws_fit3.csv' else []
if IQ:
    iq = lambda k: np.array([float(r[k]) for r in IQ])
    out['inequality_extra'] = {o + '_' + t: {'Cabilityn': [r4(v) for v in np.nanquantile(iq(f'{o}_Cabilityn_{t}'), [.5, .05, .95])], 'n_nan': int(np.isnan(iq(f'{o}_Cabilityn_{t}')).sum()), 'share_excess_gt0': r4((iq(f'{o}_excess_{t}') > 0).mean()),
                               'n_excess_gt0': int((iq(f'{o}_excess_{t}') > 0).sum())} for o in ('acad', 'elite', 'uni') for t in ('loc', 'all')}
(ROOT / ('summary_fit3_paper.json' if DRAWS == 'draws_fit3.csv' else 'summary_check_' + DRAWS + '.json')).write_text(json.dumps(out, indent=1) + '\n')
print('ok')
