"""Summarise rerun_342_all.jsonl and rerun_342_analytic.csv into explorer_342_numbers.json (all values traceable to those files)."""
import json, sys
import numpy as np, pandas as pd
jl, ana_csv, rev26, campus, out = sys.argv[1:6]
R = [json.loads(l) for l in open(jl)]
assert len(R) == 342 and all(r['gate_ok'] == 1 for r in R), 'gate'
q = lambda x, s=1: [float(np.median(x) * s), float(np.percentile(x, 5) * s), float(np.percentile(x, 95) * s)]
g = lambda f: np.array([f(r) for r in R], float)
N = {}
# access
for top in (5, 10, 20):
    for grp in ('poor40', 'rich40', 'poor10', 'rich10'):
        N[f'floor{top}_{grp}'] = q(g(lambda r: r['floors'][f'floor{top}_{grp}']), 100)
for k in ('S', 'Sstar', 'T'): N[k] = q(g(lambda r: r[k]))
# inputs: paired changes for poorer pupils
base_p = g(lambda r: r['floors']['floor10_poor40']); base_r = g(lambda r: r['floors']['floor10_rich40'])
N['inputs'] = {'ref': [q(base_p, 100), q(base_r, 100)]}
for a in ('nohome', 'nozone', 'nopre', 'all3', 'nopost', 'noreband'):
    p = g(lambda r: r['inputs'][a]['floor10_poor40']); rr = g(lambda r: r['inputs'][a]['floor10_rich40'])
    N['inputs'][a] = [q(p, 100), q(rr, 100), float(np.median(p - base_p) * 100)]
# boarding-home
N['home'] = {}
for a in ('principal', 'drawn', 'boarders_cut', 'all_home'):
    p = g(lambda r: r['home'][a]['floor10_poor40']); rr = g(lambda r: r['home'][a]['floor10_rich40'])
    s = g(lambda r: r['S'] if a == 'drawn' else r['home'][a + '_S'])
    N['home'][a] = dict(poor=q(p, 100), rich=q(rr, 100), S=float(np.median(s)), S_below_1=float((s < 1).mean()))
gap = lambda a: g(lambda r: r['home'][a]['floor10_rich40'] - r['home'][a]['floor10_poor40'])
N['home']['gap_allhome_minus_boarders_cut_pp'] = [float(x) for x in np.percentile((gap('all_home') - gap('boarders_cut')) * 100, [5, 50, 95])]
# hukou
for k in ('nh_public', 'nh_private', 'nh_exit', 'nh_vocational'): N[k] = q(g(lambda r: r['nh'][k]), 100)
# skills
N['skills'] = {w: {nm: [q(g(lambda r: r['skills'][w][nm][0]), 100), q(g(lambda r: r['skills'][w][nm][1]), 100)] for nm in ('c10', 'both10')} for w in R[0]['skills']}
# restriction: mean across settings (pp), plus 5-95
N['restriction'] = {lev: [[float(np.mean(g(lambda r: r['restriction'][lev][j]))), float(np.percentile(g(lambda r: r['restriction'][lev][j]), 5)), float(np.percentile(g(lambda r: r['restriction'][lev][j]), 95))] for j in (0, 1)] for lev in R[0]['restriction']}
# ranks
N['ranks'] = {lev: dict(all=q(g(lambda r: r['rank'][lev]['all']), 100), tutoring=q(g(lambda r: r['rank'][lev]['tutoring']), 100), n_able=float(np.median(g(lambda r: r['rank'][lev]['n_able'])))) for lev in R[0]['rank']}
# participation
rv = pd.read_csv(rev26); rv = rv[(rv.rev26_accepted4 == 1) & (rv.local_demand < 0.9)].set_index('draw')
ids = [r['draw'] for r in R]; term_in = rv.loc[ids, 'in_TERM_SHARE'].to_numpy(); hol_in = rv.loc[ids, 'in_HOL_SHARE'].to_numpy(); ft_in = rv.loc[ids, 'in_FT_SHARE'].to_numpy()
def part_set(sel, src):
    out = {}
    for k in ('pre', 'post', 'term_board', 'term_day', 'hol_board', 'post_poor', 'post_rich', 'ft', 'ft_cand'):
        v = np.array([ (r['part'] if src == 'base' else r['part_arms'][src])[k] for r in R], float)[sel]
        out[k] = q(v, 100 if k not in ('ft', 'ft_cand') else 1)
    out['n'] = int(sel.sum()); return out
allm = np.ones(len(R), bool)
lo3 = lambda x: x <= np.quantile(x, 1 / 3); hi3 = lambda x: x >= np.quantile(x, 2 / 3)
N['part'] = {'main': part_set(allm, 'base'), 'no_restriction': part_set(allm, 'nored'),
             'term_low': part_set(lo3(term_in), 'base'), 'term_high': part_set(hi3(term_in), 'base'),
             'hol_low': part_set(lo3(hol_in), 'base'), 'hol_high': part_set(hi3(hol_in), 'base'),
             'ft_low': part_set(lo3(ft_in), 'base'), 'ft_mid': part_set(~lo3(ft_in) & ~hi3(ft_in), 'base'), 'ft_high': part_set(hi3(ft_in), 'base'),
             'term_thirds': [float(np.quantile(term_in, 1 / 3)), float(np.quantile(term_in, 2 / 3))], 'hol_thirds': [float(np.quantile(hol_in, 1 / 3)), float(np.quantile(hol_in, 2 / 3))],
             'ft_thirds': [float(np.quantile(ft_in, 1 / 3)), float(np.quantile(ft_in, 2 / 3))]}
# schools (final_campus.csv, matched pairs only)
c = pd.read_csv(campus); c = c[(c.error.isna() | (c.error == '')) & (c['matched_within_0.002'] == 1)]
N['schools'] = dict(n=len(c), campus=[q(c.campus_poor40, 100), q(c.campus_rich40, 100)], stylized=[q(c.sty_poor40, 100), q(c.sty_rich40, 100)])
# analytic benchmark and split decay
M = pd.read_csv(ana_csv)
def deriv(h, delta, g_, gamma, lam, rho=0.0): return h * ((1 - delta) + gamma * (1 - lam) - (1 + g_) * lam) + rho * (1 - lam) * (1 + g_ + gamma)
gam = M.GROW * M.DYN_COMP * M.k; gg = M.GROW * (1 - M.DYN_COMP)
M['D_ref'] = deriv(M.h, M.delta_eff, gg, gam, M.lam, M.rho)
sg = np.sign
N['analytic'] = dict(n=len(M), match_fit_S=float((sg(M.D_ref) == sg(M.S - 1)).mean()), match_plain_S=float((sg(M.D_ref) == sg(M.S_plain - 1)).mean()),
                     match_noroute_S=float((sg(M.D_ref) == sg(M.S_noroute - 1)).mean()))
N['split_decay'] = dict(share_S_rises=float((M.S > M.same_S).mean()), dS_median=float((M.S - M.same_S).median()),
                        gap_change_pp=float((((M.rich40 - M.poor40) - (M.same_rich40 - M.same_poor40)) * 100).median()))
json.dump(N, open(out, 'w'), indent=1)
print(json.dumps({k: N[k] for k in ('analytic', 'split_decay', 'schools')}, indent=1))
