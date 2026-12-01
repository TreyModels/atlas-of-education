"""Revision 2.3: summarize draws_fit4.csv, contrasts_v4*.csv, fitted_contrasts_v4.csv, second_gate_v4.csv, inequality_indices_v4.csv and
bugfix_effects_v4.csv into summary_fit4.json: the summary_fit3.json structure at top level, the summary_fit3_paper.json structure under
'paper', GROW and DYN_COMP results under 'grow_dyncomp', the model-fix effects under 'fix_effects' and a side by side with v3."""
import csv, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent
rd = lambda f: list(csv.DictReader((ROOT / f).open()))
R, C, SD, IQ = rd('draws_fit4.csv'), rd('contrasts_v4.csv'), rd('contrasts_v4_seeds.csv'), rd('inequality_indices_v4.csv')
col = lambda rows, k: np.array([float(r[k]) for r in rows])
c = lambda k, m=None: (lambda x: x if m is None else x[m])(col(R, k))
acc = c('accepted') == 1
r4 = lambda v: round(float(v), 4)
q = lambda x, s=1.0: [r4(s * v) for v in np.nanquantile(x, [.5, .05, .95])]   # [median, p05, p95]
out = {'settings': len(R), 'accepted': int(acc.sum()), 'format': '[median, p05, p95] across settings (5th-95th are not confidence intervals)',
       'targets': {'pre_share': [0.15, 0.30], 'post_share': [0.20, 0.40], 'R2zk': [0.08, 0.17]},
       'design': 'fit_reality_v4.py: fit_reality_v3 draws plus BOARD_LINK=True, ROUTE_STD=True, GROW ~ U(0.25,0.75), DYN_COMP ~ U(0,1) (separate RNG stream)'}
gap = lambda arm, m=None: c(f'{arm}_rich40', m) - c(f'{arm}_poor40', m)

for name, m in (('all', np.ones(len(R), bool)), ('fitted', acc)):
    d = {k: q(c('fit_' + k, m)) for k in ['poor40', 'rich40', 'poor10', 'rich10', 'S', 'Sstar', 'T', 'support', 'pre_share', 'post_share', 'R2zk', 'R2gk']}
    d['gap'] = q(gap('fit', m))
    d['S_below_1'] = r4((c('fit_S', m) < 1).mean())
    d['Sstar_above_1'] = r4((c('fit_Sstar', m) > 1).mean())
    d['tutoring_effect_gap_pp'] = q(gap('fit', m) - gap('notut', m), 100)
    d['tutoring_effect_poor_pp'] = q(c('fit_poor40', m) - c('notut_poor40', m), 100)
    d['tutoring_share_of_gap'] = q((gap('fit', m) - gap('notut', m)) / gap('fit', m))
    d['scaling_SD_zk_no_tutoring'] = q(c('sd_zk0', m)); d['scaling_SD_gk_no_tutoring_academic'] = q(c('sd_gk0', m))
    out[name] = d

dd = {}
for k, f, s in (('S', c('fit_S'), c('same_S')), ('poor40', c('fit_poor40'), c('same_poor40')),
                ('rich40', c('fit_rich40'), c('same_rich40')), ('gap', gap('fit'), gap('same'))):
    dd[k + '_fit_minus_same'] = q((f - s)[acc])
dd['share_S_rises'] = r4((c('fit_S')[acc] > c('same_S')[acc]).mean())
dd['same_arm_S'] = q(c('same_S', acc)); dd['same_arm_gap'] = q(gap('same', acc))
out['differential_decay'] = dd

# ---- contrasts (all paired on the same cohort seed; pp = percentage points)
cc = lambda k: col(C, k)
g = lambda a: cc(a + '_rich40') - cc(a + '_poor40')
def diff(a, b):
    return {'poor40_pp': q(cc(a + '_poor40') - cc(b + '_poor40'), 100), 'rich40_pp': q(cc(a + '_rich40') - cc(b + '_rich40'), 100),
            'gap_pp': q(g(a) - g(b), 100), 'S': q(cc(a + '_S') - cc(b + '_S')), 'T': q(cc(a + '_T') - cc(b + '_T')),
            'share_poor40_negative': r4(((cc(a + '_poor40') - cc(b + '_poor40')) < 0).mean()),
            'share_gap_negative': r4(((g(a) - g(b)) < 0).mean())}
con = {'n': len(C), 'format': '[median, p05, p95] paired differences A minus B; poor40/rich40/gap in percentage points; S, T in ratio units'}
con['level_medians'] = {a: {'poor40': r4(np.median(cc(a + '_poor40'))), 'rich40': r4(np.median(cc(a + '_rich40'))), 'gap': r4(np.median(g(a))),
                            'S': r4(np.median(cc(a + '_S'))), 'T': r4(np.median(cc(a + '_T')))}
                        for a in ('base', 'nored', 'eff50', 'eff50_nored', 'grad0', 'grad1', 'ra_on', 'ra_off', 'eff75', 'notut')}
# (a) Double Reduction
con['restriction_as_drawn_minus_BAN_RED0'] = diff('base', 'nored')
con['restriction_as_drawn_minus_BAN_RED0_at_EFF_SLOPE_0.5'] = diff('eff50', 'eff50_nored')
con['BAN_GRAD1_minus_BAN_GRAD0_at_BAN_RED_0.4'] = diff('grad1', 'grad0')
con['BAN_RED0.4_grad0_minus_BAN_RED0'] = diff('grad0', 'nored')
con['BAN_RED0.4_grad1_minus_BAN_RED0'] = diff('grad1', 'nored')
# seed robustness
S = {}
by = {}
for r in SD: by.setdefault(int(r['draw']), []).append(r)
draws = sorted(by)
main = {int(r['draw']): r for r in C}
rob = {'settings': len(draws), 'cohort_seeds_per_setting': 1 + len(by[draws[0]]), 'definition': 'effect = as drawn minus BAN_RED=0; sign flip = the 9 cohort seeds (setting seed + 8 extra) do not all share one sign'}
for key, f in (('poor40', lambda r: float(r['base_poor40']) - float(r['nored_poor40'])),
               ('gap', lambda r: (float(r['base_rich40']) - float(r['base_poor40'])) - (float(r['nored_rich40']) - float(r['nored_poor40']))),
               ('S', lambda r: float(r['base_S']) - float(r['nored_S'])), ('T', lambda r: float(r['base_T']) - float(r['nored_T']))):
    flips = 0; main_vs_mean = 0; sds = []; means = []
    for i in draws:
        r0 = main[i]
        m0 = f({k.replace('base_', 'base_'): v for k, v in r0.items()})
        v = np.array([m0] + [f(r) for r in by[i]])
        flips += int(not (np.all(v > 0) or np.all(v < 0))); main_vs_mean += int(np.sign(m0) != np.sign(v.mean()))
        sds.append(v.std(ddof=1)); means.append(v.mean())
    rob[key] = {'settings_with_sign_flip': flips, 'main_seed_sign_differs_from_9seed_mean_sign': main_vs_mean,
                'median_across_seed_SD': r4(np.median(sds)), 'median_of_9seed_mean_effect': r4(np.median(means)),
                'mean_effect_negative_settings': int(sum(m < 0 for m in means))}
con['restriction_seed_robustness'] = rob
# (b) reassignment
con['reassignment_on_minus_off_TEACHER_PERSIST_False'] = diff('ra_on', 'ra_off')
# (c) intensive margin
im = {}
for tag, a in (('EFF_SLOPE_0', 'base'), ('EFF_SLOPE_0.5', 'eff50'), ('EFF_SLOPE_0.75', 'eff75')):
    contrib = g(a) - g('notut'); share = contrib / g(a)
    im[tag] = {'gap': q(g(a), 100), 'gap_without_tutoring_effect': q(g('notut'), 100), 'tutoring_contribution_pp': q(contrib, 100),
               'tutoring_share_of_gap': q(share), 'share_of_gap_ratio_of_medians': r4(np.median(contrib) / np.median(g(a))),
               'poor40_effect_pp': q(cc(a + '_poor40') - cc('notut_poor40'), 100), 'rich40_effect_pp': q(cc(a + '_rich40') - cc('notut_rich40'), 100),
               'S': q(cc(a + '_S')), 'share_contribution_negative': r4((contrib < 0).mean())}
con['intensive_margin'] = im
out['contrasts_accepted'] = con

# (d) non-local
nl = {'format': '[median, p05, p95] across accepted settings; capture = share of cohort-wide top-10% ability pupils reaching university'}
for k in ('local', 'nonlocal', 'nl_poorhalf', 'nl_richhalf', 'local_poorhalf', 'local_richhalf'):
    nl['capture_' + k] = q(cc('nlcap_' + k)); nl['n_able_' + k] = q(cc('nlcap_n_' + k))
nl['capture_nonlocal_over_local'] = q(cc('nlcap_nonlocal') / cc('nlcap_local'))
nl['hukou_gap_local_over_nonlocal_admission_ratio'] = q(cc('hukou_gap'))
for k in ('nh_public', 'nh_private', 'nh_exit', 'nh_vocational'): nl[k] = q(cc(k))
out['nonlocal'] = nl

# (e) inequality
iq = lambda k: col(IQ, k)
ineq = {'n_settings': len(IQ), 'format': '[median, p05, p95]', 'conventions': 'concentration index C by local wealth rank (loc) or whole-cohort wealth rank (all); Cmerit = same positions awarded by talent; excess = C - Cmerit'}
for o in ('acad', 'elite', 'uni'):
    for t in ('loc', 'all'):
        ineq[f'{o}_{t}'] = {m: q(iq(f'{o}_{m}_{t}')) for m in ('mean', 'C', 'Cmerit', 'excess', 'Cn', 'Cmeritn', 'excessn', 'Cability')}
ineq['share_uni_excess_gt0_local'] = r4((iq('uni_excess_loc') > 0).mean()); ineq['share_elite_excess_gt0_local'] = r4((iq('elite_excess_loc') > 0).mean())
ineq['share_uni_excess_gt0_all'] = r4((iq('uni_excess_all') > 0).mean()); ineq['share_elite_excess_gt0_all'] = r4((iq('elite_excess_all') > 0).mean())
for k in ('slope_zk_wealth', 'slope_gk_wealth', 'gini_uni', 'gini_elite', 'capture_all_local'): ineq[k] = q(iq(k))
out['inequality_indices'] = ineq

# ---- inputs
skip = ('draw', 'seed', 'HS_TEACH_SD', 'DECAY_HOME', 'accepted', 'sd_zk0', 'sd_gk0')
inputs = [k for k in R[0] if k not in skip and k.split('_')[0] not in ('fit', 'same', 'notut')]
rngs = {k: (np.ptp(c(k)) or 1) for k in inputs}
shift = {k: [r4(np.median(c(k))), r4(np.median(c(k, acc)))] for k in inputs}
out['input_median_all_vs_fitted'] = dict(sorted(shift.items(), key=lambda kv: -abs(kv[1][1] - kv[1][0]) / rngs[kv[0]]))

# ---- side by side with v3
old = json.loads((ROOT / 'summary_fit3.json').read_text())
sb = {}
for k in ['poor40', 'rich40', 'poor10', 'rich10', 'gap', 'S', 'Sstar', 'T', 'R2zk', 'R2gk', 'pre_share', 'post_share', 'support',
          'tutoring_effect_gap_pp', 'tutoring_effect_poor_pp', 'tutoring_share_of_gap']:
    sb[k] = {'v3': old['fitted'][k], 'v4': out['fitted'][k]}
sb['S_below_1'] = {'v3': old['fitted']['S_below_1'], 'v4': out['fitted']['S_below_1']}
sb['accepted'] = {'v3': old['accepted'], 'v4': out['accepted']}
sb['differential_decay_S_fit_minus_same'] = {'v3': old['differential_decay']['S_fit_minus_same'], 'v4': dd['S_fit_minus_same']}
for k in ('restriction_as_drawn_minus_BAN_RED0', 'BAN_GRAD1_minus_BAN_GRAD0_at_BAN_RED_0.4', 'reassignment_on_minus_off_TEACHER_PERSIST_False'):
    sb['contrast_' + k] = {'v3': old['contrasts_accepted'][k], 'v4': con[k]}
sb['restriction_seed_robustness'] = {'v3': old['contrasts_accepted']['restriction_seed_robustness'], 'v4': con['restriction_seed_robustness']}
sb['intensive_margin_tutoring_share_of_gap'] = {t: {'v3': old['contrasts_accepted']['intensive_margin'][t]['tutoring_share_of_gap'],
                                                   'v4': im[t]['tutoring_share_of_gap']} for t in im}
sb['nonlocal_capture_ratio'] = {'v3': old['nonlocal']['capture_nonlocal_over_local'], 'v4': nl['capture_nonlocal_over_local']}
sb['inequality_uni_excess_loc'] = {'v3': old['inequality_indices']['uni_loc']['excess'], 'v4': ineq['uni_loc']['excess']}
out['side_by_side_v3_vs_v4_fitted'] = sb

# ================= paper-structure block (summarize_fit3_paper.py) =================

CONT = 'fitted_contrasts_v4.csv'
P = {'draws': 'draws_fit4.csv', 'accepted': int(acc.sum())}
def thirds(x, m):
    e = np.quantile(x[m], [1 / 3, 2 / 3]); return np.searchsorted(e, x, side='right')
def block(mm):
    return {'n': int(mm.sum()), 'poor40': q(c('fit_poor40', mm)), 'rich40': q(c('fit_rich40', mm)), 'gap_pp': q(100 * gap('fit', mm)),
            'S': q(c('fit_S', mm)), 'Sstar': q(c('fit_Sstar', mm)), 'T': q(c('fit_T', mm)),
            'tut_gap_pp': q(100 * (gap('fit', mm) - gap('notut', mm))), 'tut_share': q((gap('fit', mm) - gap('notut', mm)) / gap('fit', mm))}

# targets and take-up
P['fitted_takeup'] = {k: q(c('fit_' + k, acc)) for k in ('pre_share', 'post_share', 'R2zk', 'R2gk')}
P['R2gk_below_R2zk'] = int((c('fit_R2gk', acc) < c('fit_R2zk', acc)).sum())
P['DECAY_HOME_median_fitted'] = r4(np.median(c('DECAY_HOME', acc))); P['DECAY_median_fitted'] = r4(np.median(c('DECAY', acc)))
P['gap_all_20480_median_pp'] = r4(100 * np.median(gap('fit')))
P['difference_of_median_rates_pp'] = r4(100 * (np.median(c('fit_rich40', acc)) - np.median(c('fit_poor40', acc))))

# one-way thirds
ONE = ['GROW', 'DYN_COMP', 'DECAY', 'HOME_FADE_RATIO', 'HOME', 'TEACH_SD', 'TEACH_ZONE', 'TAL_WEALTH', 'NOISE', 'NONHUKOU', 'TUT_TAL_SLOPE', 'PRE_EFF',
       'POST_EFF', 'HOME_HS', 'BOARD_HOME', 'SCHOOL_VA', 'ART_SHARE', 'REBAND_PERF', 'PEER', 'TOP_TEACH']
tab = {}
for k in ONE:
    x = c(k); t = thirds(x, acc); rows = []
    for g in range(3):
        mm = acc & (t == g)
        rows.append({'range': [r4(x[mm].min()), r4(x[mm].max())], 'n': int(mm.sum()),
                     **{m_: r4(np.median(c('fit_' + m_, mm))) for m_ in ('poor40', 'rich40', 'S', 'T')}})
    tab[k] = rows
P['one_way_thirds'] = tab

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
P['partial_rank_correlations_top10'] = {m_: prcc(c('fit_' + m_, acc)) for m_ in ('poor40', 'S', 'T')}

# DECAY subsets and bands
D = c('DECAY')
P['DECAY_ge_0.5'] = block(acc & (D >= .5))
P['DECAY_bands_fig3'] = {lab: block(acc & m) for lab, m in (('lt0.3', D < .3), ('0.3-0.6', (D >= .3) & (D < .6)), ('ge0.6', D >= .6))}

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
P['differential_decay'] = dd
P['HOME_FADE_RATIO_below_third'] = block(acc & (hf < 1 / 3))

# complementarity
ts = c('TUT_TAL_SLOPE'); t = thirds(ts, acc); comp = []
for g in range(3):
    mm = acc & (t == g)
    comp.append({'range': [r4(ts[mm].min()), r4(ts[mm].max())], 'n': int(mm.sum()),
                 'poor40': r4(np.median(c('fit_poor40', mm))), 'rich40': r4(np.median(c('fit_rich40', mm))), 'gap_pp': r4(100 * np.median(gap('fit', mm))),
                 'tut_gap_pp': r4(np.median(100 * (gap('fit', mm) - gap('notut', mm)))),
                 'tut_poor_pp': r4(np.median(100 * (c('fit_poor40', mm) - c('notut_poor40', mm)))),
                 'tut_rich_pp': r4(np.median(100 * (c('fit_rich40', mm) - c('notut_rich40', mm))))})
P['complementarity_thirds'] = comp
P['TUT_TAL_SLOPE_gt_2_3'] = block(acc & (ts > 2 / 3))
P['strong_effects'] = block(acc & (c('PRE_EFF') >= .1) & (c('POST_EFF') >= 0.066))
if 'sd_zk0' in R[0]: P['scaling_factors_pct_too_small'] = {'zk': q(100 * (1 - 1 / c('sd_zk0', acc))), 'gk': q(100 * (1 - 1 / c('sd_gk0', acc))),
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
    P['contrasts'] = {'n': len(C), 'level_medians': {a: {'poor40': r4(np.median(cc(a + '_poor40'))), 'rich40': r4(np.median(cc(a + '_rich40'))),
                        'gap_pp': r4(100 * np.median(cg(a))), 'S': r4(np.median(cc(a + '_S')))} for a in ('base', 'boarding', 'allday', 'nohome', 'nozone', 'nopre')},
        'post_share_median': {a: r4(np.median(cc(a + '_post'))) for a in ('base', 'boarding', 'allday', 'nohome', 'nozone', 'nopre')},
        'boarding_vs_base': diff('boarding', 'base'), 'allday_vs_base': diff('allday', 'base'), 'allday_minus_boarding': diff('allday', 'boarding'),
        'HOME0_minus_base': diff('nohome', 'base'), 'TEACH_ZONE0_minus_base': diff('nozone', 'base'), 'PRE_EFF0_minus_base': diff('nopre', 'base')}

# second-gate bundle (second_gate_v4.py)
if (ROOT / 'second_gate_v4.csv').exists():
    G = list(csv.DictReader((ROOT / 'second_gate_v4.csv').open())); gc = lambda k: np.array([float(r[k]) for r in G])
    P['second_gate_bundle'] = {'n': len(G), **{k + '_excess_removed': q((gc('base_' + k) - gc('nopost_' + k)) / (gc('base_' + k) - 1)) for k in ('Sstar', 'T')},
                                 **{k + '_level_medians': [r4(np.median(gc('base_' + k))), r4(np.median(gc('nopost_' + k)))] for k in ('Sstar', 'T')}}

# inequality extras
IQ = list(csv.DictReader((ROOT / 'inequality_indices_v4.csv').open())) 
if IQ:
    iq = lambda k: np.array([float(r[k]) for r in IQ])
    P['inequality_extra'] = {o + '_' + t: {'Cabilityn': [r4(v) for v in np.nanquantile(iq(f'{o}_Cabilityn_{t}'), [.5, .05, .95])], 'n_nan': int(np.isnan(iq(f'{o}_Cabilityn_{t}')).sum()), 'share_excess_gt0': r4((iq(f'{o}_excess_{t}') > 0).mean()),
                               'n_excess_gt0': int((iq(f'{o}_excess_{t}') > 0).sum())} for o in ('acad', 'elite', 'uni') for t in ('loc', 'all')}


# ================= GROW and DYN_COMP =================
G = {}
Sv, Ss, Tv = c('fit_S'), c('fit_Sstar'), c('fit_T')
def tblock(x, mm_all):
    t = thirds(x, acc); rows = []
    for g_ in range(3):
        mm = acc & (t == g_)
        rows.append({'range': [r4(x[mm].min()), r4(x[mm].max())], 'n': int(mm.sum()),
                     **{m_: r4(np.median(c('fit_' + m_, mm))) for m_ in ('S', 'Sstar', 'T', 'poor40', 'rich40')},
                     'gap_pp': r4(100 * np.median(gap('fit', mm))), 'share_S_gt_1': r4((Sv[mm] > 1).mean()), 'share_Sstar_gt_1': r4((Ss[mm] > 1).mean()),
                     'tutoring_share_of_gap': r4(np.median((gap('fit', mm) - gap('notut', mm)) / gap('fit', mm)))})
    return rows
for k in ('GROW', 'DYN_COMP'):
    G['thirds_' + k] = tblock(c(k), None)
dc, gr_ = c('DYN_COMP'), c('GROW'); top = thirds(dc, acc) == 2; topg = thirds(gr_, acc) == 2
G['share_S_gt_1_top_third_DYN_COMP'] = r4((Sv[acc & top] > 1).mean()); G['n_S_gt_1_top_third_DYN_COMP'] = int((Sv[acc & top] > 1).sum()); G['n_top_third_DYN_COMP'] = int((acc & top).sum())
G['share_S_gt_1_all_accepted'] = r4((Sv[acc] > 1).mean())
G['share_S_gt_1_DYN_COMP_gt_0.9'] = r4((Sv[acc & (dc > .9)] > 1).mean()); G['n_DYN_COMP_gt_0.9'] = int((acc & (dc > .9)).sum())
G['share_S_gt_1_top_DYN_top_GROW'] = r4((Sv[acc & top & topg] > 1).mean()); G['n_top_DYN_top_GROW'] = int((acc & top & topg).sum())
G['share_S_gt_1_bottom_third_DYN_COMP'] = r4((Sv[acc & (thirds(dc, acc) == 0)] > 1).mean())
G['spearman_S_DYN_COMP'] = r4(np.corrcoef(rk(Sv[acc]), rk(dc[acc]))[0, 1]); G['spearman_S_GROW'] = r4(np.corrcoef(rk(Sv[acc]), rk(gr_[acc]))[0, 1])
G['accepted_share_by_DYN_COMP_thirds_of_all_draws'] = [r4(c('accepted')[thirds(dc, np.ones(len(R), bool)) == g_].mean()) for g_ in range(3)]
G['accepted_share_by_GROW_thirds_of_all_draws'] = [r4(c('accepted')[thirds(gr_, np.ones(len(R), bool)) == g_].mean()) for g_ in range(3)]
G['input_median_all_vs_fitted'] = {k: [r4(np.median(c(k))), r4(np.median(c(k, acc)))] for k in ('GROW', 'DYN_COMP')}
out['grow_dyncomp'] = G

# ================= effect of each model fix (bugfix_effects_v4.py, accepted settings, paired) =================
if (ROOT / 'bugfix_effects_v4.csv').exists():
    B = list(csv.DictReader((ROOT / 'bugfix_effects_v4.csv').open())); bc = lambda k: np.array([float(r[k]) for r in B]); bg = lambda a: bc(a + '_rich40') - bc(a + '_poor40')
    FX = {'n': len(B), 'format': '[median, p05, p95] paired differences; base = v4 as drawn'}
    for tag, lab in (('nolink', 'BOARD_LINK_True_minus_False'), ('noroute', 'ROUTE_STD_True_minus_False'), ('dyn0', 'DYN_COMP_as_drawn_minus_0')):
        FX[lab] = {'S': q(bc('base_S') - bc(tag + '_S')), 'Sstar': q(bc('base_Sstar') - bc(tag + '_Sstar')), 'T': q(bc('base_T') - bc(tag + '_T')),
                   'poor40_pp': q(100 * (bc('base_poor40') - bc(tag + '_poor40'))), 'rich40_pp': q(100 * (bc('base_rich40') - bc(tag + '_rich40'))),
                   'gap_pp': q(100 * (bg('base') - bg(tag))), 'post_share_pp': q(100 * (bc('base_post_share') - bc(tag + '_post_share'))),
                   'term_takeup_pp': q(100 * (bc('base_term') - bc(tag + '_term'))), 'route_share_of_uni_pp': q(100 * (bc('base_routeshare') - bc(tag + '_routeshare')))}
    FX['post_share_level_median'] = {'BOARD_LINK_True': r4(np.median(bc('base_post_share'))), 'BOARD_LINK_False': r4(np.median(bc('nolink_post_share')))}
    FX['route_bonus_ART_BONUS_SD_units_median'] = {'ROUTE_STD_True_(ART_BONUS*sd_gk0)': r4(np.median(bc('base_routeeff'))), 'ROUTE_STD_False_(ART_BONUS)': r4(np.median(bc('noroute_routeeff')))}
    FX['route_share_of_uni_places_median'] = {'ROUTE_STD_True': r4(np.median(bc('base_routeshare'))), 'ROUTE_STD_False': r4(np.median(bc('noroute_routeshare')))}
    FX['sd_gk0_median_accepted'] = q(c('sd_gk0', acc))
    fc = {}
    for lab, a_, b_ in (('boarding_minus_base', 'boarding', 'base'), ('allday_minus_boarding', 'allday', 'boarding')):
        pass
    FX['boarding_contrast_without_BOARD_LINK'] = {'allday_minus_boarding_S': q(bc('nl_allday_S') - bc('nl_boarding_S')),
        'allday_minus_boarding_poor40_pp': q(100 * (bc('nl_allday_poor40') - bc('nl_boarding_poor40'))), 'allday_minus_boarding_rich40_pp': q(100 * (bc('nl_allday_rich40') - bc('nl_boarding_rich40'))),
        'allday_minus_boarding_gap_pp': q(100 * (bg('nl_allday') - bg('nl_boarding'))), 'allday_post_share_median': r4(np.median(bc('nl_allday_post_share'))), 'boarding_post_share_median': r4(np.median(bc('nl_boarding_post_share')))}
    out['fix_effects'] = FX
    old3 = json.loads((ROOT / 'summary_fit3_paper.json').read_text())
    P['boarding_contrast_v3_vs_v4_allday_minus_boarding'] = {'v3': old3['contrasts']['allday_minus_boarding'], 'v4': P['contrasts']['allday_minus_boarding']}
out['paper'] = P
(ROOT / 'summary_fit4.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps({k: out[k] for k in out if k not in ('input_median_all_vs_fitted', 'paper')}, indent=None)[:6000])
