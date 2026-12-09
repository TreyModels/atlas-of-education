"""Unified final run, part 5: every number the paper reports that is not already in a 2.6/2.7 summary file.

Quantiles use the same convention as the 2.6 summaries: sorted list, element int(p * (n - 1)).
Reads final_arms.csv, final_repeat_ban.csv, final_repeat_full.csv, final_campus.csv (if present), the 2.6 results CSV.
Writes final_numbers.json.
"""
import csv, json, math, statistics as st
from collections import defaultdict
from pathlib import Path
from final_common import HERE, SRC26

f = float


def q(v):
    v = sorted(x for x in v if x == x and abs(x) != math.inf)
    if not v:
        return None
    return {'median': st.median(v), 'p05': v[int(.05 * (len(v) - 1))], 'p95': v[int(.95 * (len(v) - 1))], 'n': len(v)}


def gap(r, t):
    return 100 * (f(r[f'{t}_rich40']) - f(r[f'{t}_poor40']))


out = {}
A = list(csv.DictReader((HERE / 'final_arms.csv').open()))
out['n_settings'] = len(A)

# where the gap is built: narrowing (points) when one source is switched off
out['gap_base_pts'] = q([gap(r, 'base') for r in A])
out['narrowing_pts'] = {t: q([gap(r, 'base') - gap(r, t) for r in A]) for t in ('nohome', 'nozone', 'nopre', 'notut', 'nopost', 'nokg', 'nored')}

# tutoring share of the gap; with richer families buying more effective tutoring
out['tutoring_share_of_gap'] = q([(gap(r, 'base') - gap(r, 'notut')) / gap(r, 'base') for r in A])
for t in ('eff50', 'eff75'):
    out[f'tutoring_share_of_gap_{t}'] = q([(gap(r, t) - gap(r, 'notut')) / gap(r, t) for r in A])
    out[f'tutoring_narrowing_pts_{t}'] = q([gap(r, t) - gap(r, 'notut') for r in A])
out['poor40_change_if_tutoring_taught_nothing_pts'] = q([100 * (f(r['notut_poor40']) - f(r['base_poor40'])) for r in A])

# boarding removed: gap change (positive = wider without boarding)
out['allday_gap_change_pts'] = q([gap(r, 'allday') - gap(r, 'base') for r in A])

# second gate: share of S* excess over 1 removed by switching off senior-high tutoring, full-time route, art and HK routes
out['Sstar_base'] = q([f(r['base_Sstar']) for r in A]); out['Sstar_nopost'] = q([f(r['nopost_Sstar']) for r in A])
out['Sstar_excess_removed_by_nopost'] = q([(f(r['base_Sstar']) - f(r['nopost_Sstar'])) / (f(r['base_Sstar']) - 1) for r in A])

# 2021 restriction: effect on the gap = gap with restriction - gap without (negative = restriction narrows it)
out['ban_effect_on_gap_pts'] = q([gap(r, 'base') - gap(r, 'nored') for r in A])
out['ban_effect_on_S'] = q([f(r['base_S']) - f(r['nored_S']) for r in A])

# kindergarten terms
out['kg'] = {m: {'with': q([f(r[f'base_{m}']) for r in A]), 'without': q([f(r[f'nokg_{m}']) for r in A]),
                 'change': q([f(r[f'base_{m}']) - f(r[f'nokg_{m}']) for r in A])} for m in ('poor40', 'rich40', 'S', 'Sstar')}

# mechanism extensions: change from base (arm - base)
out['extensions'] = {t: {'gap_pts': q([gap(r, t) - gap(r, 'base') for r in A]),
                         'S': q([f(r[f'{t}_S']) - f(r['base_S']) for r in A]),
                         'Sstar': q([f(r[f'{t}_Sstar']) - f(r['base_Sstar']) for r in A]),
                         'poor40_pts': q([100 * (f(r[f'{t}_poor40']) - f(r['base_poor40'])) for r in A]),
                         'share_no_change_S': sum(abs(f(r[f'{t}_S']) - f(r['base_S'])) < 1e-12 for r in A) / len(A)}
                     for t in ('qf_wealth', 'qf_talent', 'boardlag', 'compinv', 'ncog')}

# observational regressions on synthetic pupils
tp = [r for r in A if f(r['naive_true_post']) > 0]
out['naive'] = {'true_post': q([f(r['naive_true_post']) for r in A]), 'est_with_zk': q([f(r['naive_est_i']) for r in A]),
                'est_without_zk': q([f(r['naive_est_ii']) for r in A]),
                'share_true_positive': len(tp) / len(A),
                'share_est_with_zk_le0_given_true_pos': sum(f(r['naive_est_i']) <= 0 for r in tp) / len(tp),
                'true_pre': q([f(r['naive_true_pre']) for r in A]), 'est_pre': q([f(r['naive_est_iii']) for r in A])}

# design-level numbers from the 2.6 results file (kept = accepted4 and local_demand < 0.9)
R = [r for r in csv.DictReader(SRC26.open()) if not r['error'] and float(r['local_demand']) < 0.9]
K = [r for r in R if r['rev26_accepted4'] == '1']
out['fit_narrowing_pct_of_prior_width'] = {}
for k in ('HOL_SHARE', 'TERM_SHARE', 'PRE_SHARE', 'DECAY', 'DYN_COMP', 'NOISE', 'HOME', 'HOME_FADE_RATIO', 'NONHUKOU'):
    a, b = q([f(r['in_' + k]) for r in R]), q([f(r['in_' + k]) for r in K])
    out['fit_narrowing_pct_of_prior_width'][k] = 100 * (b['p95'] - b['p05']) / (a['p95'] - a['p05'])
lvl = lambda rows: {m: q([f(r['rev26_' + m]) for r in rows]) for m in ('poor40', 'rich40', 'S', 'Sstar', 'T')} | {
    'share_S_gt1': sum(f(r['rev26_S']) > 1 for r in rows) / len(rows) if rows else None,
    'share_Sstar_gt1': sum(f(r['rev26_Sstar']) > 1 for r in rows) / len(rows) if rows else None, 'n': len(rows)}
nh = [r for r in K if .16 <= f(r['in_NONHUKOU']) <= .26]
out['nonhukou_16_26'] = lvl(nh)
out['nonhukou_16_26_decay_ge_0.67'] = lvl([r for r in nh if f(r['in_DECAY']) >= .67])
hs = sorted(K, key=lambda r: f(r['in_HOME'])); n5 = len(hs) // 5
out['Sstar_by_HOME_fifth_kept'] = [q([f(r['rev26_Sstar']) for r in hs[i * n5:(i + 1) * n5 if i < 4 else None]])['median'] for i in range(5)]
out['gap_pts_kept'] = q([100 * (f(r['rev26_rich40']) - f(r['rev26_poor40'])) for r in K])

# fresh cohorts
p = HERE / 'final_repeat_ban.csv'
if p.exists():
    B = defaultdict(list)
    for r in csv.DictReader(p.open()):
        B[r['draw']].append(r)
    flips = sum(len({math.copysign(1, gap(r, 'base') - gap(r, 'nored')) for r in rs}) > 1 for rs in B.values())
    sd_gap = [st.stdev([gap(r, 'base') for r in rs]) for rs in B.values()]
    sd_S = [st.stdev([f(r['base_S']) for r in rs]) for rs in B.values()]
    out['ban_repeats'] = {'settings': len(B), 'cohorts': len(next(iter(B.values()))), 'settings_with_sign_change': flips,
                          'cohort_sd_gap_pts_40k': q(sd_gap), 'cohort_sd_S_40k': q(sd_S)}
p = HERE / 'final_repeat_full.csv'
if p.exists():
    F = defaultdict(list)
    for r in csv.DictReader(p.open()):
        F[r['draw']].append(r)
    big2se, eff = 0, []
    for rs in F.values():
        d = [100 * (f(r['base_S']) - f(r['boardlag_S'])) for r in rs]
        m, se = st.mean(d), st.stdev(d) / math.sqrt(len(d))
        eff.append(m); big2se += abs(m) > 2 * se
    out['boardlag_full_size'] = {'settings': len(F), 'cohorts': len(next(iter(F.values()))),
                                 'S_reduction_pts': q(eff), 'share_beyond_2se': big2se / len(F)}
    out['full_size_levels'] = {m: q([st.mean(f(r[f'base_{m}']) for r in rs) for rs in F.values()]) for m in ('poor40', 'rich40', 'S', 'Sstar', 'T')}
    out['full_size_levels']['gap_pts'] = q([st.mean(gap(r, 'base') for r in rs) for rs in F.values()])
p = HERE / 'final_campus.csv'
if p.exists():
    C = [r for r in csv.DictReader(p.open()) if not r['error']]
    out['campus'] = {'settings': len(C), 'all_matched': all(r['matched_within_0.002'] == '1' for r in C),
                     'change_pts': {m: q([100 * (f(r[f'campus_{m}']) - f(r[f'sty_{m}'])) for r in C]) for m in ('poor40', 'rich40')},
                     'change_S': q([f(r['campus_S']) - f(r['sty_S']) for r in C]),
                     'abs_change_poor40_pts': q([abs(100 * (f(r['campus_poor40']) - f(r['sty_poor40']))) for r in C]),
                     'gap_change_pts': q([gap(r, 'campus') - gap(r, 'sty') for r in C])}
(HERE / 'final_numbers.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps(out, indent=1))
