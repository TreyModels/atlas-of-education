import os
import time
from pathlib import Path

CUDA_BIN = os.environ.get("CUDA_BIN")
if CUDA_BIN and hasattr(os, "add_dll_directory"):
    os.add_dll_directory(CUDA_BIN)

import numpy as np
import pandas as pd
import cupy as cp
from scipy.optimize import minimize
from scipy.stats import wasserstein_distance

OUTPUT_DIR = Path(os.environ.get("CALIBRATION_OUTPUT_DIR", Path(__file__).resolve().parent / "output" / "calibration")).expanduser().resolve()
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
GLOBAL_SEED = int(os.environ.get("CALIBRATION_SEED", "20251001"))


# ============================================================
# 1) GLOBAL PARAMETERS
# ============================================================

# ---------- preference block (calibrated separately) ----------
beta     = np.float32(0.84412301)
gamma    = np.float32(0.62733618)
rho_crra = np.float32(2.38847978)

# ---------- education / aggregator block ----------
es_total  = np.float32(0.1826)
p0        = np.float32(0.8726899)
A         = np.float32(16.13835442)      # unified aggregator scale
lam       = np.float32(0.61297529)     # joint calibration object
mu        = np.float32(0.51933245)     # joint calibration object
b_smooth  = np.float32(0.29626305)
p_min_pos = np.float32(0.07)

# ---------- externally estimated / fixed ----------
omega    = np.float32(0.308160)
A_u      = np.float32(1.0)

q1       = np.float32(0.5)
q2       = np.float32(0.9)

theta_inh = np.float32(0.189)
sigma_inh = np.float32(0.6534557)
eps_df    = 5

# ---------- population ----------
N0 = int(os.environ.get("CALIBRATION_N", "4000"))

# ---------- college gain ----------
delta_j  = cp.asarray([0.0, 0.714, 0.974], dtype=cp.float32)
delta_sd = cp.asarray([0.887, 1.32, 1.47], dtype=cp.float32)

# ---------- prices ----------
w0, r0 = map(np.float32, [1.0, 0.05])
deltaK = np.float32(0.03)

# ---------- wage shock ----------
sigma_y = np.float32(0.25)

# ---------- reference updating ----------
alpha_ref = np.float32(0.1)


# ============================================================
# 2) INIT DISTRIBUTIONS
# ============================================================

def rebuild_initial_snapshot(seed=20251001):
    global _init_snapshot
    np.random.seed(seed)
    cp.random.seed(seed)

    hp_parent_init = np.random.lognormal(mean=0.05, sigma=0.4, size=N0).astype(np.float32)
    hprep_parent_init = hp_parent_init.copy().astype(np.float32)

    jp_parent_init = np.zeros(N0, dtype=np.int32)
    jp_parent_init[int(0.5 * N0):int(0.9 * N0)] = 1
    jp_parent_init[int(0.9 * N0):] = 2

    hexam_ref_sorted_init = cp.sort(
        cp.asarray(np.random.normal(loc=5.0, scale=1.0, size=N0), dtype=cp.float32)
    )
    hexam_ref_sorted_init = cp.clip(hexam_ref_sorted_init, 1e-3, None)

    _init_snapshot = {
        "hp_parent": hp_parent_init.copy(),
        "hprep_parent": hprep_parent_init.copy(),
        "jp_parent": jp_parent_init.copy(),
        "hexam_ref_sorted": cp.asarray(hexam_ref_sorted_init).copy(),
        "w": float(w0),
        "r": float(r0),
    }

rebuild_initial_snapshot(seed=20251001)


# ============================================================
# 3) PARAMETER SETTERS
# ============================================================

def set_preference_params(beta_new=None, gamma_new=None, rho_new=None):
    global beta, gamma, rho_crra
    if beta_new is not None:
        beta = np.float32(beta_new)
    if gamma_new is not None:
        gamma = np.float32(gamma_new)
    if rho_new is not None:
        rho_crra = np.float32(rho_new)

def set_education_params(A_new=None, lam_new=None, mu_new=None,
                         p0_new=None, b_new=None, pmin_new=None):
    global A, lam, mu, p0, b_smooth, p_min_pos
    if A_new is not None:
        A = np.float32(A_new)
    if lam_new is not None:
        lam = np.float32(lam_new)
    if mu_new is not None:
        mu = np.float32(mu_new)
    if p0_new is not None:
        p0 = np.float32(p0_new)
    if b_new is not None:
        b_smooth = np.float32(b_new)
    if pmin_new is not None:
        p_min_pos = np.float32(pmin_new)


# ============================================================
# 4) HELPER FUNCTIONS
# ============================================================

def to_float(x):
    try:
        return float(x.get())
    except Exception:
        return float(x)

def ces_school_tutoring(es_eff, x, lam, rho, A=1.0):
    """
    Simplified aggregator:
    T(es, x) = A * [ lam * es^rho + (1-lam) * x^rho ]^(1/rho)
    """
    inside = lam * (es_eff ** rho) + (1.0 - lam) * (x ** rho)
    return A * (inside ** (1.0 / rho))

def admission_probabilities(kappa, q1, q2, b):
    sig = lambda z: 1.0 / (1.0 + cp.exp(-z))
    s1 = sig((kappa - q1) / b)
    s2 = sig((kappa - q2) / b)
    pi2 = s2
    pi1 = cp.maximum(s1 - s2, 0.0)
    pi0 = cp.maximum(1.0 - s1, 0.0)
    total = pi0 + pi1 + pi2 + 1e-12
    return pi0 / total, pi1 / total, pi2 / total

def build_p_grid(p_grid_override=None, p_min_pos=0.069, p_max=0.60, P=500):
    if p_grid_override is not None:
        return cp.asarray(np.array(p_grid_override, dtype=np.float32).reshape(-1), dtype=cp.float32)

    P = int(P)
    p_min_pos = np.float32(p_min_pos)
    p_pos_grid = cp.linspace(p_min_pos, np.float32(p_max), P - 1, dtype=cp.float32)
    return cp.concatenate([
        cp.array([np.float32(0.0)], dtype=cp.float32),
        p_pos_grid
    ])

def tutoring_cost_grid_baseline(p_grid):
    mult = cp.float32(1.0 + float(p0))
    return mult * p_grid


# ============================================================
# 5) CORE SOLVER
# ============================================================

def run_scenario(
    scenario_name="baseline",
    seed=20251001,
    p_grid_override=None,
    p_min_pos_local=None,
    p_max=0.60,
    P=500,
    use_wage_shock=True,
    tol_inner=np.float32(0.01),
    max_inner=10,
    dist_tolerance=np.float32(0.01),
    max_generations=10,
    verbose=True,
):
    scen = str(scenario_name).lower()
    if scen != "baseline":
        raise ValueError("This shared solver only keeps scenario_name='baseline'.")

    np.random.seed(seed)
    cp.random.seed(seed)

    hp_parent    = _init_snapshot["hp_parent"].copy()
    hprep_parent = _init_snapshot["hprep_parent"].copy()
    jp_parent    = _init_snapshot["jp_parent"].copy()
    hexam_ref_sorted = _init_snapshot["hexam_ref_sorted"].copy()
    w = np.float32(_init_snapshot["w"])
    r = np.float32(_init_snapshot["r"])

    if p_min_pos_local is None:
        p_min_pos_local = float(p_min_pos)

    p_grid = build_p_grid(
        p_grid_override=p_grid_override,
        p_min_pos=p_min_pos_local,
        p_max=p_max,
        P=P
    )

    generation_count = 0
    converged_outer = False

    hp_boot = hp_parent.astype(np.float32)
    Xi_boot = float((beta * (1.0 + r - deltaK) ** (1.0 - rho_crra)) ** (1.0 / rho_crra))
    B0 = np.maximum(w * hp_boot - float(es_total), 1e-8)
    ct_boot  = B0 / (1.0 + Xi_boot)
    ctt_boot = (1.0 + float(r) - float(deltaK)) * (B0 - ct_boot)
    order = np.argsort(hp_boot)
    prev_hp_sorted  = hp_boot[order]
    prev_ct_sorted  = ct_boot[order]
    prev_ctt_sorted = ctt_boot[order]

    last_results_df = None

    while generation_count < max_generations and not converged_outer:
        if verbose:
            print(f"\n=== Generation {generation_count} | Scenario: {scenario_name} ===")

        N = len(hp_parent)
        hid = np.arange(N, dtype=int)

        hp_gpu = cp.asarray(hp_parent, dtype=cp.float32)
        hinh_mean = theta_inh * hp_gpu

        if use_wage_shock:
            eps_y = cp.random.normal(
                loc=-0.5 * (sigma_y ** 2),
                scale=sigma_y,
                size=N
            ).astype(cp.float32)
            xi = cp.exp(eps_y).astype(cp.float32)
        else:
            xi = cp.ones(N, dtype=cp.float32)

        y = (w * hp_gpu * xi).astype(cp.float32)

        inner = 0
        diff_inner = np.float32(1e9)
        prev_p_star = None

        while inner < max_inner and diff_inner > tol_inner:
            tutor_cost_1d = tutoring_cost_grid_baseline(p_grid)
            tutor_cost_grid = cp.broadcast_to(tutor_cost_1d[None, :], (N, p_grid.size)).astype(cp.float32)

            B = y[:, None] - es_total - tutor_cost_grid
            feasible = (B > 0)
            B_pos = cp.maximum(B, 1e-8)

            Xi = cp.float32((beta * (1.0 + r - deltaK) ** (1.0 - rho_crra)) ** (1.0 / rho_crra))
            c_t  = B_pos / (cp.float32(1.0) + Xi)
            s_t  = B_pos - c_t
            c_tt = (cp.float32(1.0) + r - deltaK) * s_t

            u_ct  = (c_t ** (cp.float32(1.0) - rho_crra)) / (cp.float32(1.0) - rho_crra)
            u_ctt = (c_tt ** (cp.float32(1.0) - rho_crra)) / (cp.float32(1.0) - rho_crra)
            u_par = u_ct + beta * u_ctt

            Te_exam  = ces_school_tutoring(es_total, p_grid[None, :], lam, mu, A=A)
            Te_skill = ces_school_tutoring(es_total, omega * p_grid[None, :], lam, mu, A=A)

            hexam_cand = hinh_mean[:, None] + Te_exam
            idx = cp.searchsorted(hexam_ref_sorted, hexam_cand, side="right")
            kappa = idx.astype(cp.float32) / np.float32(N)
            pi0, pi1, pi2 = admission_probabilities(kappa, q1, q2, b_smooth)

            hprep_exp = hinh_mean[:, None] + Te_skill
            multiplier_exp = (
                pi0 * (cp.float32(1.0) + delta_j[0]) +
                pi1 * (cp.float32(1.0) + delta_j[1]) +
                pi2 * (cp.float32(1.0) + delta_j[2])
            )
            hprod_exp = A_u * hprep_exp * multiplier_exp

            h_exp_cpu = cp.asnumpy(hprod_exp).reshape(-1)

            c_flat = np.interp(
                h_exp_cpu, prev_hp_sorted, prev_ct_sorted,
                left=prev_ct_sorted[0], right=prev_ct_sorted[-1]
            )
            ctp_flat = np.interp(
                h_exp_cpu, prev_hp_sorted, prev_ctt_sorted,
                left=prev_ctt_sorted[0], right=prev_ctt_sorted[-1]
            )

            c_child_exp  = cp.asarray(c_flat.reshape(hprod_exp.shape), dtype=cp.float32)
            cp_child_exp = cp.asarray(ctp_flat.reshape(hprod_exp.shape), dtype=cp.float32)

            child_cons_exp = c_child_exp + beta * cp_child_exp
            u_child = gamma * (
                cp.maximum(child_cons_exp, 1e-8) ** (cp.float32(1.0) - rho_crra)
            ) / (cp.float32(1.0) - rho_crra)

            U_total = cp.where(feasible, u_par + u_child, -cp.inf)

            best_idx = cp.argmax(U_total, axis=1)
            row = cp.arange(N)

            p_star   = p_grid[best_idx]
            c_star   = c_t[row, best_idx]
            s_star   = s_t[row, best_idx]
            ctt_star = c_tt[row, best_idx]
            U_star   = U_total[row, best_idx]

            eps_inh = cp.random.standard_t(df=eps_df, size=N).astype(cp.float32)
            hinh_real = cp.maximum(hinh_mean + sigma_inh * eps_inh, np.float32(1e-6))

            Te_skill_real = ces_school_tutoring(es_total, omega * p_star, lam, mu, A=A)
            hprep_child = hinh_real + Te_skill_real

            Te_exam_real = ces_school_tutoring(es_total, p_star, lam, mu, A=A)
            hexam_child = hinh_real + Te_exam_real

            new_ref_sorted = cp.sort(hexam_child)
            exam_dist = float(
                wasserstein_distance(
                    cp.asnumpy(hexam_ref_sorted),
                    cp.asnumpy(new_ref_sorted)
                )
            )
            hexam_ref_sorted = alpha_ref * new_ref_sorted + (cp.float32(1.0) - alpha_ref) * hexam_ref_sorted

            idx_real = cp.searchsorted(cp.sort(hexam_child), hexam_child, side="right")
            kappa_real = idx_real.astype(cp.float32) / np.float32(N)
            pi0_r, pi1_r, pi2_r = admission_probabilities(kappa_real[:, None], q1, q2, b_smooth)

            pis = cp.concatenate([pi0_r, pi1_r, pi2_r], axis=1)
            pis = cp.nan_to_num(pis, nan=0.0, posinf=0.0, neginf=0.0)
            row_sum = pis.sum(axis=1, keepdims=True)
            pis = cp.where(row_sum > 0, pis / row_sum, cp.array([[1.0, 0.0, 0.0]], dtype=pis.dtype))
            pis_cpu = cp.asnumpy(pis)

            j_child = np.array([np.random.choice(3, p=p_i) for p_i in pis_cpu], dtype=np.int32)

            gain_det = cp.take(delta_j, j_child)
            gain_noise = cp.random.normal(0.0, 1.0, size=N).astype(cp.float32)
            eta_j = cp.take(delta_sd, j_child) * gain_noise
            h_child = (A_u * hprep_child * (cp.float32(1.0) + gain_det) + eta_j).astype(cp.float32)

            diff_inner = exam_dist

            dp_mean = np.nan if prev_p_star is None else float(cp.mean(cp.abs(p_star - prev_p_star)).get())
            prev_p_star = p_star

            inner += 1
            if verbose:
                print(
                    f"[{scenario_name}] Inner {inner:02d}: "
                    f"exam_dist={exam_dist:.6f}, "
                    f"mean(p*)={to_float(cp.mean(p_star)):.4f}, Δp_mean={dp_mean}"
                )

        feasible_star = np.isfinite(cp.asnumpy(U_star)).astype(np.int32)

        results_df = pd.DataFrame({
            "household_id": hid,
            "hp_parent": hp_parent.astype(np.float32),
            "hprep_parent": hprep_parent.astype(np.float32),
            "jp_parent": jp_parent.astype(np.int32),
            "xi": cp.asnumpy(xi).astype(np.float32),
            "income": cp.asnumpy(y).astype(np.float32),
            "c_t": cp.asnumpy(c_star).astype(np.float32),
            "s": cp.asnumpy(s_star).astype(np.float32),
            "c_tt": cp.asnumpy(ctt_star).astype(np.float32),
            "p": cp.asnumpy(p_star).astype(np.float32),
            "U": cp.asnumpy(U_star).astype(np.float32),
            "feasible": feasible_star,
            "h_inh_child": cp.asnumpy(hinh_real).astype(np.float32),
            "h_prep_child": cp.asnumpy(hprep_child).astype(np.float32),
            "h_exam_child": cp.asnumpy(hexam_child).astype(np.float32),
            "j_child": j_child.astype(np.int32),
            "h_child": cp.asnumpy(h_child).astype(np.float32),
            "es_total": float(es_total),
            "scenario": scenario_name,
        })

        dist_outer = wasserstein_distance(
            np.sort(hp_parent.astype(np.float64)),
            np.sort(results_df["h_child"].to_numpy(np.float64))
        )
        if verbose:
            print(f"Outer dist (gen {generation_count}, {scenario_name}) = {dist_outer:.6f}")

        last_results_df = results_df
        if dist_outer < float(dist_tolerance):
            if verbose:
                print(f"Distribution converged for {scenario_name}.")
            converged_outer = True

        hp_parent    = results_df["h_child"].to_numpy(np.float32)
        hprep_parent = results_df["h_prep_child"].to_numpy(np.float32)
        jp_parent    = results_df["j_child"].to_numpy(np.int32)

        hp_now  = results_df["hp_parent"].to_numpy(np.float32)
        ct_now  = results_df["c_t"].to_numpy(np.float32)
        ctt_now = results_df["c_tt"].to_numpy(np.float32)
        order = np.argsort(hp_now)
        prev_hp_sorted  = hp_now[order]
        prev_ct_sorted  = ct_now[order]
        prev_ctt_sorted = ctt_now[order]

        generation_count += 1

    return last_results_df


# ============================================================
# 6) MOMENT FUNCTIONS
# ============================================================

def calc_pref_moments(results_df):
    income = results_df["income"].to_numpy(np.float64)
    s      = results_df["s"].to_numpy(np.float64)
    p      = results_df["p"].to_numpy(np.float64)
    c_t    = results_df["c_t"].to_numpy(np.float64)
    c_tt   = results_df["c_tt"].to_numpy(np.float64)

    eps = 1e-8

    
    mask_basic = (
        np.isfinite(income) & np.isfinite(s) & np.isfinite(p) &
        np.isfinite(c_t) & np.isfinite(c_tt)
    )

    income = income[mask_basic]
    s      = s[mask_basic]
    p      = p[mask_basic]
    c_t    = c_t[mask_basic]
    c_tt   = c_tt[mask_basic]

    
    mask_feasible = income > float(es_total) + eps

    income_feas = income[mask_feasible]
    s_feas      = s[mask_feasible]
    p_feas      = p[mask_feasible]
    c_t_feas    = c_t[mask_feasible]
    c_tt_feas   = c_tt[mask_feasible]

    
    if income_feas.size == 0:
        return np.array([np.nan, np.nan, np.nan], dtype=float)

    saving_rate_model = float(np.mean(s_feas / income_feas))
    edu_rate_model    = float(np.mean((es_total + (1.0 + float(p0)) * p_feas) / income_feas))
    cons_ratio_model  = float(np.mean(c_t_feas) / (np.mean(c_tt_feas) + eps))

    return np.array([saving_rate_model, edu_rate_model, cons_ratio_model], dtype=float)


def calc_education_moments(results_df, share_cutoff=0.0, trim_q=0.01):
    income  = results_df["income"].to_numpy(np.float64)
    p       = results_df["p"].to_numpy(np.float64)
    h_child = results_df["h_child"].to_numpy(np.float64)
    h_exam  = results_df["h_exam_child"].to_numpy(np.float64)
    j_child = results_df["j_child"].to_numpy(np.int32)

    eps = 1e-12
    denom = np.maximum(income, eps)
    p_share = (1.0 + float(p0)) * p / denom

    part_rate = float(np.mean(p_share > share_cutoff))

    pos = p_share[p_share > share_cutoff]
    if pos.size > 0:
        lo, hi = np.quantile(pos, [trim_q, 1.0 - trim_q])
        pos_trim = pos[(pos >= lo) & (pos <= hi)]
        intensity = float(np.mean(pos_trim)) if pos_trim.size > 0 else float(np.mean(pos))
    else:
        intensity = 0.0

    mean_h = float(np.mean(h_child))

    exam_z = (h_exam - h_exam.mean()) / (h_exam.std(ddof=0) + 1e-12)
    college_dummy = (j_child >= 1).astype(int)

    q80 = np.quantile(exam_z, 0.80)
    q20 = np.quantile(exam_z, 0.20)

    high_rate = college_dummy[exam_z >= q80].mean() if np.any(exam_z >= q80) else 0.0
    low_rate  = college_dummy[exam_z <= q20].mean() if np.any(exam_z <= q20) else 0.0
    delta_HL  = float(high_rate - low_rate)

    return np.array([part_rate, intensity, mean_h, delta_HL], dtype=float)

def calc_income_gradient_tutoring_participation(results_df, trim_q=(0.01, 0.99), n_groups=5):
    """
    Fifth target:
        income_gradient_tutor_part
      = average tutoring participation in top-2 income groups
      - average tutoring participation in bottom-2 income groups

    Matching the revised R definition:
      1) use current-period income
      2) trim income at 1% and 99%
      3) split remaining support into 5 equal-width income bins
      4) compute (G4,G5 average) - (G1,G2 average)
    """
    income = results_df["income"].to_numpy(np.float64)
    p      = results_df["p"].to_numpy(np.float64)

    eps = 1e-12
    mask = np.isfinite(income) & np.isfinite(p) & (income > eps)
    income = income[mask]
    p      = p[mask]

    if income.size == 0:
        return np.nan

    # model participation definition
    p_share = (1.0 + float(p0)) * p / np.maximum(income, eps)
    tutor_any = (p_share > 0.0).astype(np.int32)

    # 1% -- 99% income trimming
    q_low, q_high = np.quantile(income, trim_q)
    keep = (income >= q_low) & (income <= q_high)

    income_trim = income[keep]
    tutor_trim  = tutor_any[keep]

    if income_trim.size == 0:
        return np.nan

    # equal-width bins
    breaks = np.linspace(q_low, q_high, n_groups + 1)

    # groups: 0,1,2,3,4 corresponding to G1...G5
    groups = np.digitize(income_trim, breaks[1:-1], right=True)

    part_rates = []
    for g in range(n_groups):
        gmask = (groups == g)
        if np.sum(gmask) == 0:
            part_rates.append(np.nan)
        else:
            part_rates.append(float(np.mean(tutor_trim[gmask])))

    # Bottom 2 groups = G1,G2 = index 0,1
    # Top 2 groups    = G4,G5 = index 3,4
    bottom2 = np.nanmean([part_rates[0], part_rates[1]])
    top2    = np.nanmean([part_rates[3], part_rates[4]])

    if not (np.isfinite(bottom2) and np.isfinite(top2)):
        return np.nan

    return float(top2 - bottom2)

def calc_joint_education_moments(results_df, share_cutoff=0.0, trim_q=0.01):
    base_moms = calc_education_moments(results_df, share_cutoff=share_cutoff, trim_q=trim_q)

    income_gradient_tutor_part = calc_income_gradient_tutoring_participation(
        results_df,
        trim_q=(0.01, 0.99),
        n_groups=5
    )

    return np.array([
        base_moms[0],                  # part_rate
        base_moms[1],                  # intensity
        base_moms[2],                  # mean_h
        base_moms[3],                  # delta_HL
        income_gradient_tutor_part     # new fifth target
    ], dtype=float)


# ============================================================
# 7) PREFERENCE CALIBRATION
# ============================================================

saving_rate_data = 0.422
edu_rate_data    = 0.106
cons_ratio_data  = 1.058831

PREF_TARGETS = np.array([
    saving_rate_data,
    edu_rate_data,
    cons_ratio_data
], dtype=float)

PREF_TOL = np.array([
    0.03,
    0.02,
    0.10
], dtype=float)

_pref_eval = 0

def simulate_pref_moments(theta_pref, seed=20251001):
    beta_try, gamma_try, rho_try = map(float, theta_pref)

    set_preference_params(
        beta_new=beta_try,
        gamma_new=gamma_try,
        rho_new=rho_try
    )

    results = run_scenario(
        scenario_name="baseline",
        seed=seed,
        use_wage_shock=True,
        p_max=0.60,
        P=200,
        verbose=False
    )
    return calc_pref_moments(results)

def pref_loss(theta_pref, seed=20251001, verbose=True):
    global _pref_eval
    _pref_eval += 1

    moms = simulate_pref_moments(theta_pref, seed=seed)
    norm_err = (moms - PREF_TARGETS) / PREF_TOL
    loss_val = float(np.sum(norm_err ** 2))

    if verbose:
        print(
            f"[Pref Eval {_pref_eval:04d}] "
            f"(beta,gamma,rho)=({theta_pref[0]:.4f},{theta_pref[1]:.4f},{theta_pref[2]:.4f}) | "
            f"moms={np.round(moms,4)} | target={PREF_TARGETS} | "
            f"norm_err={np.round(norm_err,3)} | loss={loss_val:.6f}"
        )
    return loss_val

def calibrate_preferences(seed=20251001):
    beta_grid  = np.linspace(0.8, 0.9, 6)
    gamma_grid = np.linspace(0.2, 0.55, 6)
    rho_grid   = np.linspace(2, 3, 6)

    best_theta = None
    best_loss = 1e18

    for b in beta_grid:
        for g in gamma_grid:
            for rr in rho_grid:
                theta_try = (b, g, rr)
                moms = simulate_pref_moments(theta_try, seed=seed)
                norm_err = (moms - PREF_TARGETS) / PREF_TOL
                val = float(np.sum(norm_err ** 2))

                print(
                    f"[Grid] (beta,gamma,rho)=({b:.4f},{g:.4f},{rr:.4f}) | "
                    f"moms={np.round(moms,4)} | "
                    f"norm_err={np.round(norm_err,3)} | loss={val:.6f}"
                )

                if val < best_loss:
                    best_loss = val
                    best_theta = theta_try

    print("\n=== Preference coarse-search best ===")
    print("theta0 =", best_theta, "loss =", best_loss)

    res = minimize(
        lambda x: pref_loss(x, seed=seed, verbose=True),
        x0=np.array(best_theta, dtype=float),
        method="Nelder-Mead",
        options={"maxiter": 50, "xatol": 1e-3, "fatol": 1e-4, "disp": True}
    )

    theta_hat = res.x
    moms_hat = simulate_pref_moments(theta_hat, seed=seed)

    print("\n=== Final preference calibration ===")
    print("theta_hat (beta, gamma, rho) =", theta_hat)
    print("moms_hat =", moms_hat)
    print("targets  =", PREF_TARGETS)
    print("loss     =", res.fun)

    return theta_hat, moms_hat


# ============================================================
# 8) JOINT CALIBRATION FOR (A, lam, mu, p0, b)
# ============================================================

tutor_part_rate_data            = 0.678
tutor_intensity_data            = 0.035
mean_h_data                     = 3.493
delta_HL_data                   = 0.588
income_gradient_tutor_part_data = 0.265416  

JOINT_TARGETS = np.array([
    tutor_part_rate_data,
    tutor_intensity_data,
    mean_h_data,
    delta_HL_data,
    income_gradient_tutor_part_data
], dtype=float)

JOINT_TOL = np.array([
    0.02,   # part_rate
    0.01,   # intensity
    0.10,   # mean_h
    0.05,   # delta_HL
    0.06    # income_gradient_tutor_part
], dtype=float)

JOINT_MOMENT_NAMES = [
    "part_rate",
    "intensity",
    "mean_h",
    "delta_HL",
    "income_gradient_tutor_part"
]

_joint_eval = 0

def active_joint_indices():
    idx = []
    for i in range(len(JOINT_TARGETS)):
        if np.isfinite(JOINT_TARGETS[i]) and np.isfinite(JOINT_TOL[i]):
            idx.append(i)
    return idx

def valid_joint_param(theta_joint):
    A_try, lam_try, mu_try, p0_try, b_try = map(float, theta_joint)

    cond_A   = (A_try > 0.0) and (A_try < 100.0)
    cond_lam = (lam_try > 0.0) and (lam_try < 1.0)
    cond_mu  = (mu_try > 0.01) and (mu_try < 2.0)
    cond_p0  = (p0_try >= 0.0) and (p0_try < 3.0)
    cond_b   = (b_try > 0.01) and (b_try < 1.0)

    return cond_A and cond_lam and cond_mu and cond_p0 and cond_b

def simulate_joint_education_moments(theta_joint, seed=20251001):
    A_try, lam_try, mu_try, p0_try, b_try = map(float, theta_joint)

    set_education_params(
        A_new=A_try,
        lam_new=lam_try,
        mu_new=mu_try,
        p0_new=p0_try,
        b_new=b_try
    )

    results = run_scenario(
        scenario_name="baseline",
        seed=seed,
        use_wage_shock=True,
        p_max=0.60,
        P=200,
        verbose=False
    )

    return calc_joint_education_moments(results)

def joint_loss(theta_joint, seed=20251001, verbose=True):
    global _joint_eval
    _joint_eval += 1

    if not valid_joint_param(theta_joint):
        if verbose:
            print(
                f"[Joint Eval {_joint_eval:04d}] "
                f"(A,lam,mu,p0,b)=({theta_joint[0]:.4f},{theta_joint[1]:.4f},{theta_joint[2]:.4f},"
                f"{theta_joint[3]:.4f},{theta_joint[4]:.4f}) | OUT OF BOUNDS"
            )
        return 1e12

    moms = simulate_joint_education_moments(theta_joint, seed=seed)

    idx = active_joint_indices()
    moms_sub    = moms[idx]
    targets_sub = JOINT_TARGETS[idx]
    tol_sub     = JOINT_TOL[idx]

    norm_err = (moms_sub - targets_sub) / tol_sub
    loss_val = float(np.sum(norm_err ** 2))

    if verbose:
        active_names = [JOINT_MOMENT_NAMES[i] for i in idx]
        print(
            f"[Joint Eval {_joint_eval:04d}] "
            f"(A,lam,mu,p0,b)=({theta_joint[0]:.4f},{theta_joint[1]:.4f},{theta_joint[2]:.4f},"
            f"{theta_joint[3]:.4f},{theta_joint[4]:.4f}) | "
            f"active={active_names} | moms={np.round(moms_sub,4)} | "
            f"target={np.round(targets_sub,4)} | "
            f"norm_err={np.round(norm_err,3)} | loss={loss_val:.6f}"
        )

    return loss_val

def calibrate_joint_A_lam_mu_p0_b(seed=20251001):
    # Coarse grids
    A_grid   = np.linspace(15.0, 18, 4)
    lam_grid = np.linspace(0.55, 0.65, 4)
    mu_grid  = np.linspace(0.4, 0.6, 3)
    p0_grid  = np.linspace(0.8, 1, 3)
    b_grid   = np.linspace(0.25, 0.32, 3)

    best_theta = None
    best_loss = 1e18

    idx = active_joint_indices()

    print("\n=== Active targets for joint calibration ===")
    for i in idx:
        print(f"{i}: {JOINT_MOMENT_NAMES[i]} | target={JOINT_TARGETS[i]} | tol={JOINT_TOL[i]}")

    total = len(A_grid) * len(lam_grid) * len(mu_grid) * len(p0_grid) * len(b_grid)
    c = 0

    for A_try in A_grid:
        for lam_try in lam_grid:
            for mu_try in mu_grid:
                for p0_try in p0_grid:
                    for b_try in b_grid:
                        c += 1
                        theta_try = (A_try, lam_try, mu_try, p0_try, b_try)

                        moms = simulate_joint_education_moments(theta_try, seed=seed)
                        moms_sub    = moms[idx]
                        targets_sub = JOINT_TARGETS[idx]
                        tol_sub     = JOINT_TOL[idx]

                        norm_err = (moms_sub - targets_sub) / tol_sub
                        val = float(np.sum(norm_err ** 2))

                        print(
                            f"[Grid {c:04d}/{total}] "
                            f"(A,lam,mu,p0,b)=({A_try:.4f},{lam_try:.4f},{mu_try:.4f},{p0_try:.4f},{b_try:.4f}) | "
                            f"moms={np.round(moms_sub,4)} | "
                            f"norm_err={np.round(norm_err,3)} | loss={val:.6f}"
                        )

                        if val < best_loss:
                            best_loss = val
                            best_theta = theta_try

    print("\n=== Joint coarse-search best ===")
    print("theta0 =", best_theta, "loss =", best_loss)

    res = minimize(
        lambda x: joint_loss(x, seed=seed, verbose=True),
        x0=np.array(best_theta, dtype=float),
        method="Nelder-Mead",
        options={"maxiter": 200, "xatol": 1e-3, "fatol": 1e-4, "disp": True}
    )

    theta_hat = res.x
    moms_hat = simulate_joint_education_moments(theta_hat, seed=seed)

    print("\n=== Final joint calibration for (A, lambda, mu, p0, b) ===")
    print("theta_hat (A, lambda, mu, p0, b) =", theta_hat)
    print("moms_hat =", moms_hat)
    print("targets  =", JOINT_TARGETS)
    print("loss     =", res.fun)

    return theta_hat, moms_hat
# 8A) FULL JOINT CALIBRATION FOR 8 PARAMETERS
#     (beta, gamma, rho, A, lam, mu, p0, b)
# ============================================================


# ---------- 1) Joint targets / tolerances ----------
JOINT8_TARGETS = np.concatenate([PREF_TARGETS, JOINT_TARGETS]).astype(float)
JOINT8_TOL     = np.concatenate([PREF_TOL, JOINT_TOL]).astype(float)

JOINT8_MOMENT_NAMES = [
    "saving_rate",
    "edu_rate",
    "cons_ratio",
    "part_rate",
    "intensity",
    "mean_h",
    "delta_HL",
    "income_gradient_tutor_part"
]

JOINT8_PARAM_NAMES = [
    "beta", "gamma", "rho", "A", "lam", "mu", "p0", "b"
]

_joint8_eval = 0


# ---------- 2) Bounds ----------

JOINT8_BOUNDS = {
    "beta":  (0.82, 0.86),
    "gamma": (0.6, 0.65),
    "rho":   (2.2,  2.6),
    "A":     (15.7, 16.5),
    "lam":   (0.6, 0.64),
    "mu":    (0.5, 0.54),
    "p0":    (0.85, 0.9),
    "b":     (0.27, 0.31),
}

JOINT8_HALF_WIDTHS = {
    "beta": 0.02,
    "gamma": 0.025,
    "rho": 0.20,
    "A": 0.40,
    "lam": 0.02,
    "mu": 0.02,
    "p0": 0.025,
    "b": 0.02,
}

def set_joint8_bounds_from_preliminary(pref_theta, education_theta):
    centers = np.concatenate([
        np.asarray(pref_theta, dtype=float),
        np.asarray(education_theta, dtype=float),
    ])
    global JOINT8_BOUNDS
    JOINT8_BOUNDS = {
        name: (float(center - JOINT8_HALF_WIDTHS[name]), float(center + JOINT8_HALF_WIDTHS[name]))
        for name, center in zip(JOINT8_PARAM_NAMES, centers)
    }
    return JOINT8_BOUNDS


def joint8_bounds_list():
    return [JOINT8_BOUNDS[k] for k in JOINT8_PARAM_NAMES]


def joint8_midpoint():
    return np.array([
        0.5 * (lb + ub) for (lb, ub) in joint8_bounds_list()
    ], dtype=float)


def valid_joint8_param(theta8):
    theta8 = np.asarray(theta8, dtype=float)
    if theta8.size != 8:
        return False

    for x, (lb, ub) in zip(theta8, joint8_bounds_list()):
        if not np.isfinite(x):
            return False
        if x < lb or x > ub:
            return False
    return True


def clip_joint8(theta8):
    theta8 = np.asarray(theta8, dtype=float).copy()
    for i, (lb, ub) in enumerate(joint8_bounds_list()):
        theta8[i] = np.clip(theta8[i], lb, ub)
    return theta8


# ---------- 3) One simulation -> all 8 moments ----------
def simulate_joint8_moments(theta8, seed=20251001):
    """
    theta8 = (beta, gamma, rho, A, lam, mu, p0, b)

    只跑一次 baseline，然后同时提取：
      - 偏好矩 3 个
      - 教育矩 5 个
    """
    beta_try, gamma_try, rho_try, A_try, lam_try, mu_try, p0_try, b_try = map(float, theta8)

    
    set_preference_params(
        beta_new=beta_try,
        gamma_new=gamma_try,
        rho_new=rho_try
    )

    
    set_education_params(
        A_new=A_try,
        lam_new=lam_try,
        mu_new=mu_try,
        p0_new=p0_try,
        b_new=b_try
    )

    
    results = run_scenario(
        scenario_name="baseline",
        seed=seed,
        use_wage_shock=True,
        p_max=0.60,
        P=200,          
        verbose=False
    )

    pref_moms = calc_pref_moments(results)
    edu_moms  = calc_joint_education_moments(results)

    return np.concatenate([pref_moms, edu_moms]).astype(float)


# ---------- 4) Loss ----------
def joint8_loss(theta8, seed=20251001, verbose=True):
    global _joint8_eval
    _joint8_eval += 1

    theta8 = np.asarray(theta8, dtype=float)

    if not valid_joint8_param(theta8):
        if verbose:
            print(
                f"[Joint8 Eval {_joint8_eval:04d}] "
                f"theta out of bounds: {np.round(theta8, 5)}"
            )
        return 1e12

    moms = simulate_joint8_moments(theta8, seed=seed)

    if (moms is None) or (not np.all(np.isfinite(moms))):
        if verbose:
            print(
                f"[Joint8 Eval {_joint8_eval:04d}] "
                f"theta={np.round(theta8,5)} | invalid moments={moms}"
            )
        return 1e12

    norm_err = (moms - JOINT8_TARGETS) / JOINT8_TOL
    loss_val = float(np.sum(norm_err ** 2))

    if verbose:
        msg_theta = ", ".join([
            f"{n}={v:.4f}" for n, v in zip(JOINT8_PARAM_NAMES, theta8)
        ])
        print(
            f"[Joint8 Eval {_joint8_eval:04d}] "
            f"{msg_theta} | "
            f"moms={np.round(moms,4)} | "
            f"target={np.round(JOINT8_TARGETS,4)} | "
            f"norm_err={np.round(norm_err,3)} | "
            f"loss={loss_val:.6f}"
        )

    return loss_val


# ---------- 5) Random coarse search ----------
def random_coarse_search_joint8(n_draws=60, seed=20251001):
    """
    不再做 8 维 full grid。
    这里用范围内均匀随机抽样找较好的初值。
    如果你愿意，也可以把 n_draws 提高到 100~150。
    """
    rng = np.random.default_rng(seed)

    bounds = joint8_bounds_list()
    low = np.array([b[0] for b in bounds], dtype=float)
    high = np.array([b[1] for b in bounds], dtype=float)

    best_theta = None
    best_moms  = None
    best_loss  = 1e18

    top_pool = []   

    for i in range(n_draws):
        theta_try = rng.uniform(low=low, high=high)
        moms = simulate_joint8_moments(theta_try, seed=seed)

        if (moms is None) or (not np.all(np.isfinite(moms))):
            val = 1e12
            norm_err = np.full_like(JOINT8_TARGETS, np.nan, dtype=float)
        else:
            norm_err = (moms - JOINT8_TARGETS) / JOINT8_TOL
            val = float(np.sum(norm_err ** 2))

        print(
            f"[Joint8 Random {i+1:03d}/{n_draws}] "
            f"theta={np.round(theta_try,4)} | "
            f"moms={np.round(moms,4) if np.all(np.isfinite(moms)) else moms} | "
            f"norm_err={np.round(norm_err,3)} | "
            f"loss={val:.6f}"
        )

        top_pool.append((val, theta_try.copy(), None if moms is None else moms.copy()))
        top_pool = sorted(top_pool, key=lambda x: x[0])[:8]

        if val < best_loss:
            best_loss  = val
            best_theta = theta_try.copy()
            best_moms  = None if moms is None else moms.copy()

    print("\n=== Joint8 random coarse-search best ===")
    print("best_theta =", best_theta)
    print("best_moms  =", best_moms)
    print("best_loss  =", best_loss)

    return best_theta, best_moms, top_pool


# ---------- 6) Local refinement (Powell with bounds) ----------
def local_opt_joint8(theta0, seed=20251001, maxiter=80):
    theta0 = clip_joint8(theta0)

    res = minimize(
        fun=lambda x: joint8_loss(x, seed=seed, verbose=True),
        x0=np.array(theta0, dtype=float),
        method="Powell",
        bounds=joint8_bounds_list(),
        options={
            "maxiter": maxiter,
            "xtol": 1e-3,
            "ftol": 1e-4,
            "disp": True
        }
    )

    theta_hat = clip_joint8(res.x)
    moms_hat  = simulate_joint8_moments(theta_hat, seed=seed)

    print("\n=== Final full joint calibration ===")
    print("theta_hat (beta, gamma, rho, A, lam, mu, p0, b) =", theta_hat)
    print("moms_hat =", moms_hat)
    print("targets  =", JOINT8_TARGETS)
    print("loss     =", res.fun)

    return theta_hat, moms_hat, res


# ---------- 7) Multi-start wrapper ----------
def calibrate_all_8_params(seed=20251001, n_draws=80, n_starts=3):
    global _joint8_eval
    _joint8_eval = 0

    print("\n=== Active targets for 8-parameter joint calibration ===")
    for name, tgt, tol in zip(JOINT8_MOMENT_NAMES, JOINT8_TARGETS, JOINT8_TOL):
        print(f"{name:>30s} | target={tgt:.6f} | tol={tol:.6f}")

    best_theta0, best_moms0, top_pool = random_coarse_search_joint8(
        n_draws=n_draws,
        seed=seed
    )

    
    start_points = [x[1] for x in top_pool[:n_starts]]

    best_final_theta = None
    best_final_moms  = None
    best_final_loss  = 1e18
    best_res         = None

    for k, theta0 in enumerate(start_points, start=1):
        print(f"\n========== Local start {k}/{len(start_points)} ==========")
        theta_hat, moms_hat, res = local_opt_joint8(theta0, seed=seed, maxiter=80)

        final_loss = joint8_loss(theta_hat, seed=seed, verbose=False)

        if final_loss < best_final_loss:
            best_final_loss  = final_loss
            best_final_theta = theta_hat.copy()
            best_final_moms  = moms_hat.copy()
            best_res         = res

    print("\n======================================================")
    print("=== BEST RESULT OF FULL 8-PARAMETER JOINT CALIBRATION ===")
    print("theta_hat =", best_final_theta)
    print("moms_hat  =", best_final_moms)
    print("targets   =", JOINT8_TARGETS)
    print("loss      =", best_final_loss)

    return best_final_theta, best_final_moms, best_res
# 10) POST-CALIBRATION CHECK
#     Use calibrated 8 parameters, run a larger simulation,
#     and report all target moments
# ============================================================


N0 = int(100000)
def report_joint8_moments_table(moms_model, moms_target, moms_tol):
    """Return a table comparing calibrated model moments with empirical targets."""
    moms_model  = np.asarray(moms_model, dtype=float)
    moms_target = np.asarray(moms_target, dtype=float)
    moms_tol    = np.asarray(moms_tol, dtype=float)

    diff = moms_model - moms_target
    norm_err = diff / moms_tol
    sq_contrib = norm_err ** 2
    loss_val = float(np.sum(sq_contrib))

    df_report = pd.DataFrame({
        "moment": JOINT8_MOMENT_NAMES,
        "model": moms_model,
        "target": moms_target,
        "tolerance": moms_tol,
        "diff": diff,
        "norm_err": norm_err,
        "sq_contrib": sq_contrib
    })

    print("\n======================================================")
    print("POST-CALIBRATION MOMENT CHECK")
    print("======================================================")
    print(df_report.to_string(index=False, float_format=lambda x: f"{x: .6f}"))
    print("------------------------------------------------------")
    print(f"Total loss = {loss_val:.6f}")
    print("======================================================\n")

    return df_report, loss_val


def check_calibrated_joint8(
    theta8,
    seed=20251001,
    scenario_name="baseline",
    p_max=0.60,
    P=400,
    use_wage_shock=True,
    verbose=True
):
    theta8 = np.asarray(theta8, dtype=float)

    if theta8.size != 8:
        raise ValueError("theta8 must have length 8: (beta, gamma, rho, A, lam, mu, p0, b)")

    beta_hat, gamma_hat, rho_hat, A_hat, lam_hat, mu_hat, p0_hat, b_hat = theta8

    if verbose:
        print("\n=== Running large-sample post-calibration check ===")
        print(
            f"theta8 = "
            f"(beta={beta_hat:.6f}, gamma={gamma_hat:.6f}, rho={rho_hat:.6f}, "
            f"A={A_hat:.6f}, lam={lam_hat:.6f}, mu={mu_hat:.6f}, "
            f"p0={p0_hat:.6f}, b={b_hat:.6f})"
        )
        print(
            f"Simulation settings: seed={seed}, p_max={p_max}, P={P}, "
            f"use_wage_shock={use_wage_shock}"
        )

    
    set_preference_params(
        beta_new=beta_hat,
        gamma_new=gamma_hat,
        rho_new=rho_hat
    )

    set_education_params(
        A_new=A_hat,
        lam_new=lam_hat,
        mu_new=mu_hat,
        p0_new=p0_hat,
        b_new=b_hat
    )

    
    t0 = time.time()
    results = run_scenario(
        scenario_name=scenario_name,
        seed=seed,
        use_wage_shock=use_wage_shock,
        p_max=p_max,
        P=P,
        verbose=False
    )
    elapsed = time.time() - t0

    if verbose:
        print(f"Simulation finished in {elapsed/60:.2f} minutes.")

    
    pref_moms = calc_pref_moments(results)
    edu_moms  = calc_joint_education_moments(results)
    moms_model = np.concatenate([pref_moms, edu_moms]).astype(float)

    
    df_report, loss_val = report_joint8_moments_table(
        moms_model=moms_model,
        moms_target=JOINT8_TARGETS,
        moms_tol=JOINT8_TOL
    )

    return {
        "theta8": theta8.copy(),
        "results_df": results,
        "moments_model": moms_model,
        "moments_target": JOINT8_TARGETS.copy(),
        "moments_tol": JOINT8_TOL.copy(),
        "report_table": df_report,
        "loss": loss_val,
        "elapsed_seconds": elapsed
    }


def save_stage_results(pref_theta, pref_moments, education_theta, education_moments,
                       joint_theta, joint_moments, post_check):
    parameter_rows = []
    for stage, names, values in [
        ("preliminary_preference", ["beta", "gamma", "rho"], pref_theta),
        ("preliminary_education", ["A", "lambda", "mu", "p0", "b"], education_theta),
        ("final_joint", JOINT8_PARAM_NAMES, joint_theta),
    ]:
        for name, value in zip(names, values):
            parameter_rows.append({"stage": stage, "parameter": name, "value": float(value)})
    pd.DataFrame(parameter_rows).to_csv(OUTPUT_DIR / "calibrated_parameters.csv", index=False)

    moment_rows = []
    for stage, names, model, target, tolerance in [
        ("preliminary_preference", ["saving_rate", "education_expenditure_rate", "consumption_ratio"], pref_moments, PREF_TARGETS, PREF_TOL),
        ("preliminary_education", JOINT_MOMENT_NAMES, education_moments, JOINT_TARGETS, JOINT_TOL),
        ("final_joint", JOINT8_MOMENT_NAMES, joint_moments, JOINT8_TARGETS, JOINT8_TOL),
    ]:
        for name, model_value, target_value, tol_value in zip(names, model, target, tolerance):
            moment_rows.append({
                "stage": stage,
                "moment": name,
                "model": float(model_value),
                "target": float(target_value),
                "tolerance": float(tol_value),
            })
    pd.DataFrame(moment_rows).to_csv(OUTPUT_DIR / "calibration_moment_fit.csv", index=False)
    post_check["report_table"].to_csv(OUTPUT_DIR / "post_calibration_moment_check.csv", index=False)

    bounds_rows = [
        {"parameter": name, "lower_bound": bounds[0], "upper_bound": bounds[1]}
        for name, bounds in JOINT8_BOUNDS.items()
    ]
    pd.DataFrame(bounds_rows).to_csv(OUTPUT_DIR / "joint_calibration_bounds.csv", index=False)


def main():
    global N0

    n_draws = int(os.environ.get("CALIBRATION_RANDOM_DRAWS", "90"))
    n_starts = int(os.environ.get("CALIBRATION_LOCAL_STARTS", "3"))
    check_n = int(os.environ.get("CALIBRATION_CHECK_N", "100000"))
    check_grid_size = int(os.environ.get("CALIBRATION_CHECK_P", "500"))

    rebuild_initial_snapshot(seed=GLOBAL_SEED)

    print("Stage 1: preliminary calibration of preference parameters")
    pref_theta_hat, pref_moms_hat = calibrate_preferences(seed=GLOBAL_SEED)

    print("Stage 2: preliminary calibration of education parameters")
    education_theta_hat, education_moms_hat = calibrate_joint_A_lam_mu_p0_b(seed=GLOBAL_SEED)

    bounds = set_joint8_bounds_from_preliminary(pref_theta_hat, education_theta_hat)
    print("Stage 3: full eight-parameter joint calibration")
    print("Joint-calibration bounds derived from the preliminary estimates:")
    for name, bound in bounds.items():
        print(f"  {name}: [{bound[0]:.6f}, {bound[1]:.6f}]")

    joint8_theta_hat, joint8_moms_hat, _ = calibrate_all_8_params(
        seed=GLOBAL_SEED,
        n_draws=n_draws,
        n_starts=n_starts,
    )

    print("Stage 4: large-sample post-calibration validation")
    N0 = check_n
    rebuild_initial_snapshot(seed=GLOBAL_SEED)
    post_check = check_calibrated_joint8(
        theta8=joint8_theta_hat,
        seed=GLOBAL_SEED,
        scenario_name="baseline",
        p_max=0.60,
        P=check_grid_size,
        use_wage_shock=True,
        verbose=True,
    )

    save_stage_results(
        pref_theta=pref_theta_hat,
        pref_moments=pref_moms_hat,
        education_theta=education_theta_hat,
        education_moments=education_moms_hat,
        joint_theta=joint8_theta_hat,
        joint_moments=joint8_moms_hat,
        post_check=post_check,
    )
    print(f"Calibration outputs saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
