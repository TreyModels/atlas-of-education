"""Revision 2.3, analysis A: analytic benchmark of the two-gate model (see ANALYTIC.md).

Linear-Gaussian toy:  S15 = tau + h*w;  zk = S15 + eps;  S18 = (1+g)*tau + (1-delta)*h*w + gamma*S15 + eta,
tau = rho*w + sqrt(1-rho^2)*u (talent, unit variance), eps ~ N(0, sig^2); lambda = Var(tau|w)/(Var(tau|w)+sig^2).
  dE[S18|zk,w]/dw      = h[(1-delta) + gamma(1-lambda) - (1+g)lambda] + rho(1-lambda)(1+g+gamma + ... ) (see ANALYTIC.md)
  dE[S18|zk,tau,w]/dw  = h[(1-delta) + gamma]
Part 1 checks both against a minimal linear simulator over a grid (OLS slope and the sign of S-1 under the same rate
estimator as the full model). Part 2 maps each of the 735 accepted settings to (h, delta, g, gamma, lambda, rho) by
a reduced form and compares the predicted sign with the sign of S-1 of the full model (run once per setting with
gz_v5, fit arm, identical inputs to draws_fit4.csv). Writes analytic_grid.csv, analytic_settings.csv, analytic_summary.json.
"""
import itertools, json, sys
from pathlib import Path
import numpy as np, pandas as pd


def sp(x, y):
    """Spearman rank correlation (no scipy)."""
    return float(np.corrcoef(pd.Series(x).rank(), pd.Series(y).rank())[0, 1])

import gz_v5, sweep
from fit_reality_v4 import setting

ROOT = Path(__file__).resolve().parent


def deriv(h, delta, g, gamma, lam, rho=0.0):
    """dE[S18|zk,w]/dw. lam is the reliability given wealth. rho = slope of talent on w."""
    return h * ((1 - delta) + gamma * (1 - lam) - (1 + g) * lam) + rho * (1 - lam) * (1 + g + gamma)


def deriv_tau(h, delta, gamma):
    return h * ((1 - delta) + gamma)


def rate_ratio(w, zk, s18, rich_q=.6, poor_q=.4):
    """Same estimator as sweep.rates: top 20% by zk, deciles of zk inside the top, rich (w>=q60) over poor (w<=q40);
    outcome = top 10% of the cohort on s18 among the top-20% pass group."""
    n = len(w); top = zk >= np.quantile(zk, .8)
    cut = np.sort(np.where(top, s18, -np.inf))[::-1][int(.10 * n) - 1]
    uni = top & (s18 >= cut)
    bins = np.searchsorted(np.quantile(zk[top], np.arange(1, 10) / 10), zk)
    lo, hi = np.quantile(w, [poor_q, rich_q])
    r = lambda grp: np.mean([uni[top & grp & (bins == i)].mean() for i in range(10)])
    return r(w >= hi) / r(w <= lo)


def toy(h, delta, g, gamma, sig, rho, n=400_000, seed=1):
    rng = np.random.default_rng(seed)
    w = rng.normal(size=n); tau = rho * w + np.sqrt(1 - rho ** 2) * rng.normal(size=n)
    s15 = tau + h * w; zk = s15 + sig * rng.normal(size=n)
    s18 = (1 + g) * tau + (1 - delta) * h * w + gamma * s15 + 0.3 * rng.normal(size=n)
    X = np.column_stack([np.ones(n), zk, w]); b = np.linalg.lstsq(X, s18, rcond=None)[0][2]
    X2 = np.column_stack([np.ones(n), zk, tau, w]); b2 = np.linalg.lstsq(X2, s18, rcond=None)[0][3]
    return b, b2, rate_ratio(w, zk, s18)


def grid():
    rows = []
    for h, delta, g, gamma, sig, rho in itertools.product((.1, .2, .3), (0, .3, .6, .9), (.25, .5, .75), (0, .25, .5, .75),
                                                           (.25, .4, .6), (0, .2)):
        lam = (1 - rho ** 2) / ((1 - rho ** 2) + sig ** 2)
        b, b2, S = toy(h, delta, g, gamma, sig, rho)
        rows.append(dict(h=h, delta=delta, g=g, gamma=gamma, sig=sig, rho=rho, lam=lam,
                         d_formula=deriv(h, delta, g, gamma, lam, rho), d_ols=b, dtau_formula=deriv_tau(h, delta, gamma),
                         dtau_ols=b2, S=S))
    G = pd.DataFrame(rows); G.to_csv(ROOT / 'analytic_grid.csv', index=False); return G


STRIP_ROUTE = dict(PRE_EFF=0.0, POST_EFF=0.0, FT_SHARE=0.0, FT_EFF=0.0, ART_SHARE=0.0, HK_SHARE=0.0)
STRIP_PLAIN = dict(STRIP_ROUTE, SCHOOL_VA=0.0, TOP_TEACH=0.0, PEER=0.0, HS_TEACH_SD=0.0, QUOTA=1.0, NONHUKOU=0.0, NH_WEALTH=0.0, MINBAN_PEN=0.0)


def one(i):
    p, q, r, s, seed, kw = setting(i)
    d = gz_v5.run(n=sweep.N, seed=seed, **kw)
    S_arms = {}
    for k, v in (('noroute', STRIP_ROUTE), ('plain', STRIP_PLAIN)):
        e = gz_v5.run(n=sweep.N, seed=seed, **{**kw, **v}); S_arms[f'S_{k}'] = sweep.rates(e, e['uni'], 'zk')
    loc = d['hukou']; lw = d['logw'][loc]; vw = lw.var()
    cov = lambda x: float(np.cov(x[loc], lw)[0, 1] / vw)
    head_other = d['head'] - kw['HOME'] * d['logw']
    h_home = kw['HOME']; h_oth = cov(head_other); h = h_home + h_oth
    s15 = d['skill15']; slope15 = cov(s15)
    V = float(np.var(s15[loc] - slope15 * lw))                 # Var(skill at 15 | wealth), local pupils
    sig = kw['NOISE']; lam = V / (V + sig ** 2)
    f = 0.846 * kw['BOARD_HOME'] + (1 - 0.846)                 # mean continuing-input factor over boarders and day pupils
    dh = kw['DECAY_HOME']; dh_eff = dh * (1 - kw['HOME_HS'] * f)
    delta_eff = (h_home * dh_eff + h_oth * kw['DECAY']) / h
    k = float(d['tal'].std() / s15.std())                      # z15 is standardised to the SD of talent
    return dict(**S_arms, draw=i, h=h, h_home=h_home, h_other=h_oth, V=V, lam=lam, rho=cov(d['tal']), delta_eff=delta_eff, k=k, sd15=float(s15.std()))


if __name__ == '__main__':
    G = pd.read_csv(ROOT / 'analytic_grid.csv') if (ROOT / 'analytic_grid.csv').exists() and '--regrid' not in sys.argv else grid()
    big = G[G.d_formula.abs() > 0.02]
    ols_err = (G.d_formula - G.d_ols).abs()
    sgn_ols = (np.sign(big.d_formula) == np.sign(big.d_ols)).mean()
    sgn_S = (np.sign(big.d_formula) == np.sign(big.S - 1)).mean()
    sgn_S_all = (np.sign(G.d_formula) == np.sign(G.S - 1)).mean()
    tau_err = (G.dtau_formula - G.dtau_ols).abs()
    out = dict(grid_n=len(G), grid_abs_err_slope_max=float(ols_err.max()), grid_abs_err_slope_median=float(ols_err.median()),
               grid_tau_abs_err_max=float(tau_err.max()), grid_n_beyond_0_02=int(len(big)),
               grid_sign_match_ols=float(sgn_ols), grid_sign_match_S_beyond_0_02=float(sgn_S), grid_sign_match_S_all=float(sgn_S_all),
               grid_share_formula_positive=float((G.d_formula > 0).mean()), grid_dtau_min=float(G.dtau_formula.min()),
               grid_dtau_ols_min=float(G.dtau_ols.min()))
    R = pd.read_csv(ROOT / 'draws_fit4.csv'); A = R[R.accepted == 1].reset_index(drop=True)
    rows = [one(int(i)) for i in A.draw]
    M = pd.DataFrame(rows); M = M.merge(A[['draw', 'DECAY', 'DYN_COMP', 'GROW', 'HOME', 'NOISE', 'TAL_WEALTH', 'fit_S', 'notut_S', 'same_S',
                                           'fit_Sstar', 'PRE_EFF', 'POST_EFF', 'INSURE', 'ART_SHARE', 'HK_SHARE', 'QUOTA', 'NONHUKOU', 'TUT_TAL_SLOPE']], on='draw')
    gam_spec = M.GROW * M.DYN_COMP
    M['D_spec'] = deriv(M.HOME, M.DECAY, M.GROW, gam_spec, M.lam, 0)                       # delta=DECAY, g=GROW, gamma=GROW*DYN_COMP, h=HOME, rho=0
    gam = M.GROW * M.DYN_COMP * M.k; g = M.GROW * (1 - M.DYN_COMP)
    M['D_ref0'] = deriv(M.h, M.delta_eff, g, gam, M.lam, 0)                                 # exact reduced-form coefficients, rho=0
    M['D_ref'] = deriv(M.h, M.delta_eff, g, gam, M.lam, M.rho)                              # ... with talent-wealth slope
    M['Dtau_ref'] = deriv_tau(M.h, M.delta_eff, gam)
    M.to_csv(ROOT / 'analytic_settings.csv', index=False)
    sg = lambda x: np.sign(x)
    for tag in ('spec', 'ref0', 'ref'):
        for arm in ('fit_S', 'notut_S', 'S_noroute', 'S_plain'):
            ok = sg(M['D_' + tag]) == sg(M[arm] - 1)
            out[f'match_{tag}_{arm}'] = float(ok.mean())
    ok = sg(M.D_ref) == sg(M.fit_S - 1); M['match_ref'] = ok
    out['spearman_Dref_logS'] = sp(M.D_ref, np.log(M.fit_S))
    out['spearman_Dspec_logS'] = sp(M.D_spec, np.log(M.fit_S))
    out['share_D_ref_positive'] = float((M.D_ref > 0).mean()); out['share_S_gt_1'] = float((M.fit_S > 1).mean())
    out['share_Dtau_nonneg'] = float((M.Dtau_ref >= 0).mean())
    # mismatches: near-zero margin and which inputs differ
    M['absD'] = M.D_ref.abs(); M['absLogS'] = np.log(M.fit_S).abs()
    mm = M[~M.match_ref]
    out['n_mismatch_ref'] = int(len(mm))
    out['mismatch_median_absD_vs_match'] = [float(mm.absD.median()), float(M[M.match_ref].absD.median())]
    out['mismatch_median_abs_logS_vs_match'] = [float(mm.absLogS.median()), float(M[M.match_ref].absLogS.median())]
    out['mismatch_share_S_lt_1_pred_gt_1'] = float(((mm.D_ref > 0) & (mm.fit_S < 1)).sum() / max(len(mm), 1))
    marg = M.absD < M.absD.quantile(.25)
    out['match_ref_lowest_quartile_absD'] = float(M.match_ref[marg].mean()); out['match_ref_other_quartiles_absD'] = float(M.match_ref[~marg].mean())
    for c in ('PRE_EFF', 'POST_EFF', 'INSURE', 'ART_SHARE', 'HK_SHARE', 'QUOTA', 'TUT_TAL_SLOPE', 'NONHUKOU'):
        out['corr_mismatch_' + c] = float(np.corrcoef(M[c], (~M.match_ref).astype(float))[0, 1])
    out['median_delta_eff_over_DECAY'] = float((M.delta_eff / M.DECAY.clip(lower=.05)).median())
    out['delta_eff_through_origin_slope'] = float((M.delta_eff * M.DECAY).sum() / (M.DECAY ** 2).sum())
    out['central'] = {k: float(M[k].median()) for k in ('h', 'lam', 'rho', 'k', 'GROW', 'DYN_COMP', 'delta_eff', 'DECAY')}
    # S - 1 predicted by thirds of DYN_COMP
    (ROOT / 'analytic_summary.json').write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
