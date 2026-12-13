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


def admission(kappa, q1, q2):
    sig = lambda z: 1.0 / (1.0 + np.exp(-z))
    s1, s2 = sig((kappa - q1) / b_smooth), sig((kappa - q2) / b_smooth)
    pi2 = s2; pi1 = np.maximum(s1 - s2, 0.0); pi0 = np.maximum(1.0 - s1, 0.0)
    tot = pi0 + pi1 + pi2 + 1e-12
    return pi0 / tot, pi1 / tot, pi2 / tot


def choose(p, *, tal, jteach, kg_term, head_home, eps_zk, wr, eff_mult, s_pre, sd_zk0, n):
    Y = p['YANG']; regime, tech = Y['regime'], Y['tech']
    pg = grid(regime)
    # income and parent tier from wealth rank
    rng = np.random.default_rng(np.random.SeedSequence(p['seed']).spawn(12)[11])
    k_ss = np.minimum((wr * SS_HP.size).astype(int), SS_HP.size - 1)   # wealth rank -> his steady-state quantile
    hp = SS_HP[k_ss]
    xi = np.exp(rng.normal(-0.5 * sigma_y ** 2, sigma_y, size=n))
    y = w * hp * xi
    jp = SS_JP[k_ss]
    phi = Y.get('phi', 3.5) if regime == 'bm' else 0.0
    cost = (1.0 + p0 + phi * a_j_bm[jp])[:, None] * pg[None, :]
    B = y[:, None] - es - cost
    feas = B > 0
    Bp = np.maximum(B, 1e-8)
    c_t = Bp / (1.0 + _Xi); c_tt = (1.0 + r - deltaK) * (Bp - c_t)
    u_par = crra(c_t) + beta * crra(c_tt)
    del B, Bp, c_t, c_tt, cost
    # tutoring effect on our zhongkao score
    dT = T(pg) - T(0.0)
    if tech == 'Y':
        eff = np.broadcast_to((sd_zk0 * dT / SD_HEXAM0)[None, :], (n, pg.size))
    else:
        eff = (p['PRE_EFF'] * eff_mult * s_pre)[:, None] * (dT / (T(PBAR) - T(0.0)))[None, :]
    zk_det = tal + jteach + kg_term + head_home
    noise = p['NOISE'] * eps_zk
    q1, q2 = 1.0 - p['ACAD'], 1.0 - p['ELITE']
    hprep = theta * hp[:, None] + T(omega * pg)[None, :]
    X = (zk_det[:, None] + eff).astype(np.float32)
    R = np.sort(zk_det + noise)
    tol = tol_yang * sd_zk0 / SD_HEXAM0
    rows = np.arange(n); it = 0; conv = False; dist = np.nan; prev = None; changed = np.nan
    while it < max_iter:
        kappa = np.searchsorted(R, X, side='right').astype(np.float32) / n
        pi0, pi1, pi2 = admission(kappa, q1, q2)
        mult = pi0 * (1 + delta_j[0]) + pi1 * (1 + delta_j[1]) + pi2 * (1 + delta_j[2])
        h_exp = A_u * hprep * mult
        cc = np.interp(h_exp, HP_S, CT_S) + beta * np.interp(h_exp, HP_S, CTT_S)
        U = np.where(feas, u_par + gamma * crra(np.maximum(cc, 1e-8)), -np.inf)
        k = np.argmax(U, axis=1)
        e_star = eff[rows, k]
        Rnew = np.sort(zk_det + e_star + noise)
        dist = float(np.mean(np.abs(Rnew - R)))
        changed = np.nan if prev is None else float(np.mean(k != prev))
        R = alpha_ref * Rnew + (1.0 - alpha_ref) * R
        prev = k; it += 1
        if dist < tol:
            conv = True
            break
    p_star = pg[k]
    pre = p_star > 0
    info = {'p_star': p_star, 'iters': it, 'converged': conv, 'dist': dist, 'changed_last': changed,
            'effect': e_star, 'y': y}
    return e_star, pre, pre.astype(float), info
