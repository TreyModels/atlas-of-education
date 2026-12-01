"""Summarize draws_fit3.csv, contrasts_v3*.csv and inequality_indices_v3.csv into summary_fit3.json (compare summary_fit2.json)."""
import csv, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent
rd = lambda f: list(csv.DictReader((ROOT / f).open()))
R, C, SD, IQ = rd('draws_fit3.csv'), rd('contrasts_v3.csv'), rd('contrasts_v3_seeds.csv'), rd('inequality_indices_v3.csv')
col = lambda rows, k: np.array([float(r[k]) for r in rows])
c = lambda k, m=None: (lambda x: x if m is None else x[m])(col(R, k))
acc = c('accepted') == 1
r4 = lambda v: round(float(v), 4)
q = lambda x, s=1.0: [r4(s * v) for v in np.nanquantile(x, [.5, .05, .95])]   # [median, p05, p95]
out = {'settings': len(R), 'accepted': int(acc.sum()), 'format': '[median, p05, p95] across settings (5th-95th are not confidence intervals)',
       'targets': {'pre_share': [0.15, 0.30], 'post_share': [0.20, 0.40], 'R2zk': [0.08, 0.17]},
       'design': 'fit_reality_v3.py: fit_reality_v2 draws with TUT_STD=True (effects in SD of zk pre-gate, SD of gk among academic pupils post-gate)'}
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
                        for a in ('base', 'nored', 'grad0', 'grad1', 'ra_on', 'ra_off', 'eff50', 'eff75', 'notut')}
# (a) Double Reduction
con['restriction_as_drawn_minus_BAN_RED0'] = diff('base', 'nored')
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

# ---- side by side with v2
old = json.loads((ROOT / 'summary_fit2.json').read_text())
sb = {}
for k in ['poor40', 'rich40', 'poor10', 'rich10', 'gap', 'S', 'Sstar', 'T', 'R2zk', 'R2gk', 'pre_share', 'post_share', 'support',
          'tutoring_effect_gap_pp', 'tutoring_effect_poor_pp', 'tutoring_share_of_gap']:
    sb[k] = {'v2': old['fitted'][k], 'v3': out['fitted'][k]}
sb['S_below_1'] = {'v2': old['fitted']['S_below_1'], 'v3': out['fitted']['S_below_1']}
sb['accepted'] = {'v2': old['accepted'], 'v3': out['accepted']}
sb['differential_decay_S_fit_minus_same'] = {'v2': old['differential_decay']['S_fit_minus_same'], 'v3': dd['S_fit_minus_same']}
out['side_by_side_v2_vs_v3_fitted'] = sb
(ROOT / 'summary_fit3.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps({k: out[k] for k in out if k not in ('input_median_all_vs_fitted',)}, indent=None)[:12000])
