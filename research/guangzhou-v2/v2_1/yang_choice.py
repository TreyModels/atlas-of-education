"""v2.1: pre-gate tutoring chosen by families with Yang (2026)'s household decision rule (spec: V2_1_SPEC.md).

Parameter values are copied verbatim from Yang's policy_simulation_submission.py (lines 18-56). Functions mirror his
ces_school_tutoring, admission_probabilities, build_p_grid and the choice block of run_scenario (NumPy, not CuPy).
"""
from pathlib import Path

import numpy as np

beta = 0.84412301; gamma = 0.62733618; rho = 2.38847978
es = 0.1826; p0 = 0.8726899; omega = 0.308160
A = 16.13835442; A_u = 1.0; lam = 0.61297529; mu = 0.51933245
b_smooth = 0.29626305; p_min_pos = 0.07; p_max = 0.60; P = 500
theta = 0.189; w = 1.0; r = 0.05; deltaK = 0.03; sigma_y = 0.25
delta_j = np.array([0.0, 0.714, 0.974]); a_j_bm = np.array([1.0, 0.8, 0.6])
alpha_ref = 0.1; tol_yang = 0.01; max_iter = 100
# Amendment 1 (revised, V2_1_SPEC.md): one income object, hp = y = income / (EQ x U26)
U2010 = 6900.0       # [EST] Yang's unit, 2010 yuan: CFPS 2020 median eq. wage 17,500 / NBS income growth 2010-20 (2.53)
CPI_10_26 = 1.32     # NBS CPI 2010 -> 2026
U26 = U2010 * CPI_10_26
EQ = 3.2             # [GZ] Yang's eq scale as run, Guangdong-urban households with a child 12-18, CFPS 2020/2022
JP_CUTS = (0.808, 0.864)   # [GZ] wealth-rank cuts for parent tier: CFPS Guangdong-urban 2020, 80.8 / 5.6 / 13.6 %
SD_HEXAM0 = 0.6965740041794847     # SD of his exam index, full-ban run, seed 20251001 (computed 13 Dec 2026)
PBAR = 0.10545069693098087         # his mean spend among takers, baseline run, seed 20251001

# Correction after the smoke test (see V2_1_SPEC.md): parents, tiers and the child-consumption policy come from his
# CONVERGED baseline (final generation of his own run, seed 20251001, docking/results/yang_baseline.csv), not his
# initial lognormal(0.05, 0.4), which his code uses only to start the iteration.
_ss = np.load(Path(__file__).resolve().parent / 'yang_steady_baseline.npz')
SS_HP, SS_JP = _ss['hp'], _ss['jp']                        # sorted by parent human capital
HP_S, CT_S, CTT_S = _ss['hp'], _ss['ct'], _ss['ctt']        # the policy his code carries into the next generation
_Xi = float((beta * (1.0 + r - deltaK) ** (1.0 - rho)) ** (1.0 / rho))


def T(x):
    return A * (lam * es ** mu + (1.0 - lam) * x ** mu) ** (1.0 / mu)


def crra(c):
    return c ** (1.0 - rho) / (1.0 - rho)


def grid(regime):
    if regime == 'ban':
        return np.zeros(1)
    return np.concatenate([[0.0], np.linspace(p_min_pos, p_max, P - 1)])


def admission(kappa, q1, q2, xp=np):
    sig = lambda z: 1.0 / (1.0 + xp.exp(-z))
    s1, s2 = sig((kappa - q1) / b_smooth), sig((kappa - q2) / b_smooth)
    pi2 = s2; pi1 = xp.maximum(s1 - s2, 0.0); pi0 = xp.maximum(1.0 - s1, 0.0)
    tot = pi0 + pi1 + pi2 + 1e-12
    return pi0 / tot, pi1 / tot, pi2 / tot


def choose(p, *, tal, jteach, kg_term, head_home, eps_zk, wr, eff_mult, s_pre, sd_zk0, n, income):
    Y = p['YANG']; regime, tech = Y['regime'], Y['tech']
    pg = grid(regime)
    # Amendment 1: Guangzhou income in Yang's units is both the budget and the parent's human capital (no xi)
    y = income / (EQ * U26 * Y.get('u_mult', 1.0))
    hp = y
    jp = np.where(wr < JP_CUTS[0], 0, np.where(wr < JP_CUTS[1], 1, 2))
    pz = Y['p0']                                       # price markup, calibrated to the local participation target
    vt = np.asarray(Y['v_track'], float)              # value of (non-academic, academic, elite) via our college outcomes
    phi = Y.get('phi', 3.5) if regime == 'bm' else 0.0
    # GPU (CuPy) for the n x grid choice block when Y['gpu']; same arithmetic as the NumPy path
    if Y.get('gpu'):
        import cupy as xp
    else:
        xp = np
    f32 = bool(Y.get('f32', False)) and xp is not np   # single precision on GPU (consumer cards run float64 at ~1/64 speed)
    g = (lambda a: xp.asarray(a, dtype=xp.float32)) if f32 else (lambda a: xp.asarray(a))
    pg_h = pg; pg = g(pg); hp_d = g(hp); y_d = g(y)
    cost = (1.0 + pz + phi * g(a_j_bm[jp]))[:, None] * pg[None, :]
    B = y_d[:, None] - es - cost
    feas = B > 0
    Bp = xp.maximum(B, 1e-8)
    c_t = Bp / (1.0 + _Xi); c_tt = (1.0 + r - deltaK) * (Bp - c_t)
    u_par = crra(c_t) + beta * crra(c_tt)
    del B, Bp, c_t, c_tt, cost
    # tutoring effect on our zhongkao score
    dT = T(pg) - T(0.0)
    if tech == 'Y':
        eff = xp.broadcast_to((sd_zk0 * dT / SD_HEXAM0)[None, :], (n, pg.size))
    else:
        eff = g(p['PRE_EFF'] * eff_mult * s_pre)[:, None] * (dT / (T(PBAR) - T(0.0)))[None, :]
    if Y.get('eff_scale', 1.0) != 1.0:          # v2.1 battery: scales Yang's effect with PRE_EFF (ceiling, break-even k)
        eff = eff * Y['eff_scale']
    zk_det = g(tal + jteach + kg_term + head_home)
    noise = g(p['NOISE'] * eps_zk)
    q1, q2 = 1.0 - p['ACAD'], 1.0 - p['ELITE']
    hprep = theta * hp_d[:, None] + T(omega * pg)[None, :]
    X = (zk_det[:, None] + eff).astype(xp.float32)
    R = xp.sort(zk_det + noise)
    HPg, CTg, CTTg = g(HP_S), g(CT_S), g(CTT_S)
    # v1.2: family taste for tutoring, lognormal multiplier on the weight on the child's future (mean 1, log sd
    # Y['taste_sd']; 0 = Yang). Own random stream, independent of ability and wealth.
    sd_t = float(Y.get('taste_sd', 0.0))
    _z = np.random.default_rng(np.random.SeedSequence(p['seed']).spawn(13)[12]).normal(size=n)
    taste = g(np.exp(sd_t * _z - 0.5 * sd_t ** 2))
    tol = tol_yang * sd_zk0 / SD_HEXAM0
    rows = xp.arange(n); it = 0; conv = False; dist = np.nan; prev = None; changed = np.nan
    while it < Y.get('max_iter', max_iter):
        kappa = xp.searchsorted(R, X, side='right').astype(xp.float32) / n
        pi0, pi1, pi2 = admission(kappa, q1, q2, xp)
        mult = pi0 * vt[0] + pi1 * vt[1] + pi2 * vt[2]
        h_exp = A_u * hprep * mult
        cc = xp.interp(h_exp, HPg, CTg) + beta * xp.interp(h_exp, HPg, CTTg)
        U = xp.where(feas, u_par + gamma * taste[:, None] * crra(xp.maximum(cc, 1e-8)), -xp.inf)
        k = xp.argmax(U, axis=1)
        e_star = eff[rows, k]
        Rnew = xp.sort(zk_det + e_star + noise)
        dist = float(xp.mean(xp.abs(Rnew - R)))
        changed = np.nan if prev is None else float(xp.mean(k != prev))
        R = alpha_ref * Rnew + (1.0 - alpha_ref) * R
        prev = k; it += 1
        if dist < tol:
            conv = True
            break
    hx = h_exp[rows, k]
    oos = float(xp.mean((hx < HP_S.min()) | (hx > HP_S.max())))
    inf0 = float(xp.mean(~feas[:, 0]))
    host = (lambda a: a.get()) if xp is not np else (lambda a: a)
    k, e_star = host(k), host(e_star).astype(np.float64)
    del U, cc, h_exp, X, eff, u_par, feas, hprep
    p_star = pg_h[k]
    pre = p_star > 0
    dTs = T(p_star) - T(0.0)
    carry = np.where(pre, (T(omega * p_star) - T(0.0)) / np.where(pre, dTs, 1.0), 0.0)   # CES omega carry-over
    info = {'p_star': p_star, 'iters': it, 'converged': conv, 'dist': dist, 'changed_last': changed,
            'effect': e_star, 'y': y, 'carry': carry, 'jp': jp,
            'share_hexp_outside_support': oos, 'share_infeasible_at_0': inf0}
    return e_star, pre, pre.astype(float), info
