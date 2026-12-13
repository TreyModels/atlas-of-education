import os
CUDA_BIN_PATH = os.environ.get("CUDA_BIN_PATH")
if CUDA_BIN_PATH and hasattr(os, "add_dll_directory"):
    os.add_dll_directory(CUDA_BIN_PATH)

import time
import numpy as np
import pandas as pd
import cupy as cp
from scipy.stats import wasserstein_distance

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.environ.get("PRIVATE_TUTORING_ROOT", SCRIPT_DIR)

START_TIME = time.time()

beta     = np.float32(0.84412301)
gamma    = np.float32(0.62733618)
rho_crra = np.float32(2.38847978)

es_total = np.float32(0.1826)
p0       = np.float32(0.8726899)
omega    = np.float32(0.308160)

A        = np.float32(16.13835442)                               
A_u      = np.float32(1.0)

lam      = np.float32(0.61297529)
mu       = np.float32(0.51933245)

q1       = np.float32(0.5)
q2       = np.float32(0.9)
b_smooth = np.float32(0.29626305)

p_min_pos = np.float32(0.07)

theta_inh = np.float32(0.189)
sigma_inh = np.float32(0.6534557)
eps_df    = 5

N0 = int(10000)

delta_j  = cp.asarray([0.0, 0.714, 0.974], dtype=cp.float32)
delta_sd = cp.asarray([0.887, 1.32, 1.47], dtype=cp.float32)

w0, r0 = map(np.float32, [1.0, 0.05])
deltaK = np.float32(0.03)

sigma_y = np.float32(0.25)

a_j_bm = cp.asarray([1.0, 0.8, 0.6], dtype=cp.float32)

alpha_ref = np.float32(0.1)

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

def to_float(x):
    try:
        return float(x.get())
    except Exception:
        return float(x)

def mean_utility(df, u_col="U"):
    u = df[u_col].to_numpy(np.float64)
    u = u[np.isfinite(u)]
    if u.size == 0:
        return -np.inf
    return float(np.mean(u))

def top95_mean_utility(df, u_col="U", drop_q=0.05):
    u = df[u_col].to_numpy(np.float64)
    u = u[np.isfinite(u)]
    if u.size == 0:
        return -np.inf
    cutoff = np.quantile(u, drop_q)
    u_trim = u[u >= cutoff]
    if u_trim.size == 0:
        return -np.inf
    return float(np.mean(u_trim))

def ces_school_tutoring(es_eff, x, lam, rho, A=1.0):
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

def build_p_grid(p_grid_override=None, p_min_pos=0.07, p_max=0.60, P=500):
    if p_grid_override is not None:
        return cp.asarray(np.array(p_grid_override, dtype=np.float32).reshape(-1), dtype=cp.float32)

    P = int(P)
    p_min_pos = np.float32(p_min_pos)
    p_pos_grid = cp.linspace(p_min_pos, np.float32(p_max), P - 1, dtype=cp.float32)
    return cp.concatenate([
        cp.array([np.float32(0.0)], dtype=cp.float32),
        p_pos_grid
    ])

def tutoring_cost_grid_baseline_or_bm(p_grid, jp_gpu, phi=np.float32(0.0), a_j=None):
    if a_j is None:
        a_j = a_j_bm
    a_j_i = cp.take(cp.asarray(a_j, dtype=cp.float32), jp_gpu).astype(cp.float32)
    mult_i = (cp.float32(1.0) + cp.float32(p0) + cp.float32(phi) * a_j_i).astype(cp.float32)
    return mult_i[:, None] * p_grid[None, :]

def tutoring_cost_grid_tax(p_grid, jp_gpu, tau_p=np.float32(0.0)):
    mult = cp.float32((1.0 + float(p0)) * (1.0 + float(tau_p)))
    cost_1d = mult * p_grid
    return cp.broadcast_to(cost_1d[None, :], (jp_gpu.size, p_grid.size)).astype(cp.float32)

def run_scenario(
    scenario_name="baseline",
    seed=20251001,

    p_grid_override=None,
    p_min_pos_local=None,
    p_max=0.60,
    P=500,

    use_wage_shock=True,

    phi=np.float32(0.0),
    a_j=None,

    tau_p=np.float32(0.0),
    eps_school_init=None,
    alpha_relax=np.float32(0.3),

    tol_inner=np.float32(0.01),
    max_inner=10,
    dist_tolerance=np.float32(0.01),
    max_generations=10,
    verbose=True,
):
    np.random.seed(seed)
    cp.random.seed(seed)

    hp_parent    = _init_snapshot["hp_parent"].copy()
    hprep_parent = _init_snapshot["hprep_parent"].copy()
    jp_parent    = _init_snapshot["jp_parent"].copy()
    hexam_ref_sorted = _init_snapshot["hexam_ref_sorted"].copy()
    w = np.float32(_init_snapshot["w"])
    r = np.float32(_init_snapshot["r"])

    a_j_local = a_j_bm if a_j is None else cp.asarray(a_j, dtype=cp.float32)

    scen = str(scenario_name).lower()

    if p_min_pos_local is None:
        p_min_pos_local = float(p_min_pos)

    if scen == "baseline":
        phi_used = np.float32(0.0)
        tau_used = np.float32(0.0)
        p_grid = build_p_grid(p_grid_override, p_min_pos_local, p_max, P)

    elif scen == "ban_private":
        phi_used = np.float32(0.0)
        tau_used = np.float32(0.0)
        p_grid = cp.array([np.float32(0.0)], dtype=cp.float32)

    elif scen == "ban_blackmarket":
        phi_used = np.float32(phi)
        tau_used = np.float32(0.0)
        p_grid = build_p_grid(p_grid_override, p_min_pos_local, p_max, P)

    elif scen == "tutoring_tax":
        phi_used = np.float32(0.0)
        tau_used = np.float32(tau_p)
        p_grid = build_p_grid(p_grid_override, p_min_pos_local, p_max, P)

    else:
        raise ValueError(f"Unknown scenario_name: {scenario_name}")

    generation_count = 0
    converged_outer  = False

    hp_boot = hp_parent.astype(np.float32)
    Xi_boot = float((beta * (1.0 + r - deltaK)**(1.0 - rho_crra))**(1.0/rho_crra))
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
        jp_gpu = cp.asarray(jp_parent, dtype=cp.int32)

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

        if scen == "tutoring_tax":
            if eps_school_init is None:
                eps_school = cp.float32(es_total)
            else:
                eps_school = cp.float32(eps_school_init)
            g_tut = cp.float32(0.0)
            budget_gap = cp.float32(1e9)
        else:
            eps_school = cp.float32(es_total)
            g_tut = cp.float32(0.0)
            budget_gap = cp.float32(0.0)

        while inner < max_inner and diff_inner > tol_inner:
            t0 = time.time()

            if scen == "tutoring_tax":
                tutor_cost_grid = tutoring_cost_grid_tax(
                    p_grid=p_grid,
                    jp_gpu=jp_gpu,
                    tau_p=tau_used
                )
            else:
                tutor_cost_grid = tutoring_cost_grid_baseline_or_bm(
                    p_grid=p_grid,
                    jp_gpu=jp_gpu,
                    phi=phi_used,
                    a_j=a_j_local
                )

            B = y[:, None] - eps_school - tutor_cost_grid
            feasible = (B > 0)
            B_pos = cp.maximum(B, 1e-8)

            Xi = cp.float32((beta * (1.0 + r - deltaK)**(1.0 - rho_crra))**(1.0/rho_crra))
            c_t  = B_pos / (cp.float32(1.0) + Xi)
            s_t  = B_pos - c_t
            c_tt = (cp.float32(1.0) + r - deltaK) * s_t

            u_ct  = (c_t**(cp.float32(1.0)-rho_crra)) / (cp.float32(1.0)-rho_crra)
            u_ctt = (c_tt**(cp.float32(1.0)-rho_crra)) / (cp.float32(1.0)-rho_crra)
            u_par = u_ct + beta * u_ctt

            Te_exam  = ces_school_tutoring(es_total, p_grid[None, :], lam, mu, A=A)
            Te_skill = ces_school_tutoring(es_total, omega * p_grid[None, :], lam, mu, A=A)

            hexam_cand = hinh_mean[:, None] + Te_exam
            idx   = cp.searchsorted(hexam_ref_sorted, hexam_cand, side="right")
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
                cp.maximum(child_cons_exp, 1e-8)**(cp.float32(1.0)-rho_crra)
            ) / (cp.float32(1.0)-rho_crra)

            U_total = cp.where(feasible, u_par + u_child, -cp.inf)

            best_idx = cp.argmax(U_total, axis=1)
            row = cp.arange(N)

            p_star   = p_grid[best_idx]
            c_star   = c_t[row, best_idx]
            s_star   = s_t[row, best_idx]
            ctt_star = c_tt[row, best_idx]

            U_par_star   = u_par[row, best_idx]
            U_child_star = u_child[row, best_idx]
            U_star       = U_total[row, best_idx]

            if scen == "tutoring_tax":
                g_new = cp.mean(
                    cp.float32(tau_used) * (cp.float32(1.0) + cp.float32(p0)) * p_star
                ).astype(cp.float32)

                eps_new = cp.maximum(cp.float32(0.0), cp.float32(es_total) - g_new).astype(cp.float32)

                eps_school = (
                    cp.float32(alpha_relax) * eps_new
                    + (cp.float32(1.0) - cp.float32(alpha_relax)) * eps_school
                ).astype(cp.float32)

                g_tut = g_new
                budget_gap = cp.float32(es_total) - eps_school - g_tut
                fp_dist = abs(to_float(eps_new) - to_float(eps_school))
            else:
                g_tut = cp.float32(0.0)
                budget_gap = cp.float32(0.0)
                fp_dist = 0.0

            eps_inh = cp.random.standard_t(df=eps_df, size=N).astype(cp.float32)
            hinh_real = cp.maximum(hinh_mean + sigma_inh * eps_inh, np.float32(1e-6))

            Te_skill_real = ces_school_tutoring(es_total, omega * p_star, lam, mu, A=A)
            hprep_child = hinh_real + Te_skill_real

            Te_exam_real = ces_school_tutoring(es_total, p_star, lam, mu, A=A)
            hexam_child = hinh_real + Te_exam_real

            new_ref_sorted = cp.sort(hexam_child)
            exam_dist = float(wasserstein_distance(cp.asnumpy(hexam_ref_sorted), cp.asnumpy(new_ref_sorted)))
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

            gap_abs = abs(to_float(budget_gap))
            diff_inner = max(exam_dist, gap_abs, fp_dist)

            dp_mean = np.nan if prev_p_star is None else float(cp.mean(cp.abs(p_star - prev_p_star)).get())
            prev_p_star = p_star

            inner += 1
            if verbose:
                print(
                    f"[{scenario_name}] Inner {inner:02d}: "
                    f"exam_dist={exam_dist:.6f}, fp_dist={fp_dist:.6f}, budget_gap={gap_abs:.6f}, "
                    f"mean(p*)={to_float(cp.mean(p_star)):.4f}, Δp_mean={dp_mean}, "
                    f"eps_school={to_float(eps_school):.4f}, g_tut={to_float(g_tut):.4f}, "
                    f"time={time.time()-t0:.2f}s"
                )

        if scen == "ban_blackmarket":
            a_j_i = cp.take(a_j_local, jp_gpu).astype(cp.float32)
            bm_wedge_star = (cp.float32(phi_used) * a_j_i * p_star).astype(cp.float32)
        else:
            bm_wedge_star = cp.zeros(N, dtype=cp.float32)

        if scen == "tutoring_tax":
            tut_tax_i = (np.float32(tau_used) * np.float32(1.0 + p0) * cp.asnumpy(p_star)).astype(np.float32)
        else:
            tut_tax_i = np.zeros(N, dtype=np.float32)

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

            "U_par": cp.asnumpy(U_par_star).astype(np.float32),
            "U_child": cp.asnumpy(U_child_star).astype(np.float32),
            "U": cp.asnumpy(U_star).astype(np.float32),
            "feasible": feasible_star,

            "h_inh_child": cp.asnumpy(hinh_real).astype(np.float32),
            "h_prep_child": cp.asnumpy(hprep_child).astype(np.float32),
            "h_exam_child": cp.asnumpy(hexam_child).astype(np.float32),
            "j_child": j_child.astype(np.int32),
            "h_child": cp.asnumpy(h_child).astype(np.float32),

            "tutor_cost_linear_base": ((np.float32(1.0 + p0)) * cp.asnumpy(p_star)).astype(np.float32),
            "bm_wedge": cp.asnumpy(bm_wedge_star).astype(np.float32),

            "tau_p": float(tau_used),
            "tut_tax_i": tut_tax_i,
            "phi_used": float(phi_used),

            "es_total": float(es_total),
            "eps_school": to_float(eps_school),
            "g_tut": to_float(g_tut),
            "budget_gap": to_float(budget_gap),

            "scenario": scenario_name,
        })

        dist_outer = wasserstein_distance(
            np.sort(hp_parent.astype(np.float64)),
            np.sort(results_df["h_child"].to_numpy(np.float64))
        )
        if verbose:
            print(f"📏 Outer dist (gen {generation_count}, {scenario_name}) = {dist_outer:.6f}")

        last_results_df = results_df
        if dist_outer < float(dist_tolerance):
            if verbose:
                print(f"✅ Distribution converged for {scenario_name}.")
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

def evaluate_tau_candidate(
    tau_p,
    seed=20251001,
    welfare_measure="mean"
):
    df = run_scenario(
        scenario_name="tutoring_tax",
        seed=seed,
        tau_p=np.float32(tau_p),
        use_wage_shock=True,
        eps_school_init=es_total,
        alpha_relax=np.float32(0.3),
    )

    if welfare_measure == "top95":
        welfare = top95_mean_utility(df, u_col="U", drop_q=0.05)
    else:
        welfare = mean_utility(df, u_col="U")

    out = {
        "tau_p": float(tau_p),
        "eps_school": float(df["eps_school"].iloc[0]),
        "g_tut": float(df["g_tut"].iloc[0]),
        "budget_gap": float(df["budget_gap"].iloc[0]),
        "welfare": float(welfare),
        "results_df": df,
    }
    return out

def direct_grid_search_tau_p(
    tau_min=0.0,
    tau_max=0.3,
    tau_step=0.01,
    seed=20251001,
    welfare_measure="mean"
):
    n_steps = int(round((tau_max - tau_min) / tau_step))
    tau_grid = [round(tau_min + i * tau_step, 10) for i in range(n_steps + 1)]

    all_records = []

    print("\n=== START DIRECT GRID SEARCH FOR tau_p ===")
    print(f"grid: {tau_min:.2f} to {tau_max:.2f}, step = {tau_step:.2f}")
    print(f"total points = {len(tau_grid)}\n")

    for i, tau in enumerate(tau_grid, start=1):
        rec = evaluate_tau_candidate(
            tau_p=tau,
            seed=seed,
            welfare_measure=welfare_measure
        )
        all_records.append(rec)

        print(
            f"[grid {i:02d}/{len(tau_grid)}] "
            f"tau={tau:.2f}, "
            f"W={rec['welfare']:.6f}, "
            f"eps_school={rec['eps_school']:.6f}, "
            f"g_tut={rec['g_tut']:.6f}, "
            f"gap={rec['budget_gap']:.8f}"
        )

    search_df = pd.DataFrame([
        {
            "tau_p": x["tau_p"],
            "eps_school": x["eps_school"],
            "g_tut": x["g_tut"],
            "budget_gap": x["budget_gap"],
            "welfare": x["welfare"],
        }
        for x in all_records
    ]).sort_values(["welfare", "tau_p"], ascending=[False, True]).reset_index(drop=True)

    best = max(all_records, key=lambda x: x["welfare"])

    return best, search_df

if __name__ == "__main__":

    results_baseline = run_scenario(
        scenario_name="baseline",
        seed=20251001,
        use_wage_shock=True,
    )

    results_ban = run_scenario(
        scenario_name="ban_private",
        seed=20251001,
        use_wage_shock=True,
    )

    results_bm = run_scenario(
        scenario_name="ban_blackmarket",
        seed=20251001,
        use_wage_shock=True,
        phi=np.float32(3.5),
        a_j=[1.0, 0.8, 0.6],
    )

    best_tax, search_df = direct_grid_search_tau_p(
        tau_min=0.0,
        tau_max=0.3,
        tau_step=0.01,
        seed=20251001,
        welfare_measure="mean",               
    )

    print("\n=== BEST TUTORING TAX POLICY ===")
    print(search_df.head(10))
    print(f"best tau_p      = {best_tax['tau_p']:.8f}")
    print(f"eps_school      = {best_tax['eps_school']:.8f}")
    print(f"g_tut           = {best_tax['g_tut']:.8f}")
    print(f"budget_gap      = {best_tax['budget_gap']:.10f}")
    print(f"welfare         = {best_tax['welfare']:.8f}")

    results_tut_tax = best_tax["results_df"]

    outdir = os.path.join(PROJECT_ROOT, "Model solution")
    os.makedirs(outdir, exist_ok=True)

    results_baseline.to_csv(os.path.join(outdir, "results_baseline.csv"), index=False)
    results_ban.to_csv(os.path.join(outdir, "results_ban.csv"), index=False)
    results_bm.to_csv(os.path.join(outdir, "results_bm.csv"), index=False)
    results_tut_tax.to_csv(os.path.join(outdir, "results_tut_tax_opt.csv"), index=False)
    search_df.to_csv(os.path.join(outdir, "results_tut_tax_search_summary.csv"), index=False)

    print(f"\nAll done. Total time = {time.time() - START_TIME:.2f} sec")

import os
import requests
import traceback

def notify_finished(extra_msg=""):
    try:
        token = os.getenv("PUSHOVER_API_TOKEN")
        user  = os.getenv("PUSHOVER_USER_KEY")
        if not token or not user:
            return               

        elapsed = time.time() - START_TIME
        msg = f"计算已完成 ✅\n用时：{elapsed/60:.1f} 分钟"
        if extra_msg:
            msg += f"\n{extra_msg}"

        requests.post(
            "https://api.pushover.net/1/messages.json",
            data={
                "token": token,
                "user": user,
                "title": "Python 计算完成",
                "message": msg,
            },
            timeout=10,
        )
    except Exception:
        pass                   

notify_finished()

import ctypes

def sleep_pc():
    ctypes.windll.powrprof.SetSuspendState(False, True, True)

print("Computation finished")

import os
import numpy as np
import pandas as pd

MODEL_OUTDIR = os.path.join(PROJECT_ROOT, "Model solution")

ORIGINAL_TAX_SEARCH_FILE = os.path.join(
    MODEL_OUTDIR,
    "results_tut_tax_search_summary.csv"
)

def run_regulatory_only_tax(
    tau_p,
    seed=20251001,
    verbose=True,
):

    df = run_scenario(
        scenario_name="tutoring_tax",
        seed=seed,
        tau_p=np.float32(tau_p),
        use_wage_shock=True,

        eps_school_init=es_total,
        alpha_relax=np.float32(0.0),

        verbose=verbose,
    )

    df = df.copy()
    df["scenario"] = "tutoring_tax_regulatory_only"
    df["tax_recycling"] = 0

    return df

def evaluate_regulatory_only_tax(
    tau_p,
    seed=20251001,
    welfare_measure="mean",
    verbose=False,
):

    df = run_regulatory_only_tax(
        tau_p=tau_p,
        seed=seed,
        verbose=verbose,
    )

    if welfare_measure == "top95":
        welfare = top95_mean_utility(
            df,
            u_col="U",
            drop_q=0.05
        )
    else:
        welfare = mean_utility(
            df,
            u_col="U"
        )

    return {
        "tau_p": float(tau_p),

        "eps_school": float(df["eps_school"].iloc[0]),

        "g_tut": float(df["g_tut"].iloc[0]),

        "welfare": float(welfare),
        "results_df": df,
    }

def direct_grid_search_regulatory_only_tax(
    tau_min=0.0,
    tau_max=0.3,
    tau_step=0.01,
    seed=20251001,
    welfare_measure="mean",
):

    n_steps = int(round((tau_max - tau_min) / tau_step))

    tau_grid = [
        round(tau_min + i * tau_step, 10)
        for i in range(n_steps + 1)
    ]

    all_records = []

    print("\n")
    print("=" * 70)
    print("REGULATORY-ONLY TUTORING TAX SEARCH")
    print("=" * 70)
    print(
        f"Grid: {tau_min:.2f} to {tau_max:.2f}, "
        f"step={tau_step:.2f}"
    )
    print(
        "Tax revenue is NOT recycled into "
        "public-education financing."
    )
    print("=" * 70)

    for i, tau in enumerate(tau_grid, start=1):

        rec = evaluate_regulatory_only_tax(
            tau_p=tau,
            seed=seed,
            welfare_measure=welfare_measure,
            verbose=False,
        )

        all_records.append(rec)

        print(
            f"[{i:02d}/{len(tau_grid)}] "
            f"tau={tau:.2f} | "
            f"W={rec['welfare']:.8f} | "
            f"eps_school={rec['eps_school']:.6f} | "
            f"tax revenue={rec['g_tut']:.6f}"
        )

    search_df = pd.DataFrame([
        {
            "tau_p": x["tau_p"],
            "eps_school": x["eps_school"],
            "g_tut": x["g_tut"],
            "welfare": x["welfare"],
        }
        for x in all_records
    ])

    search_df = search_df.sort_values(
        ["welfare", "tau_p"],
        ascending=[False, True]
    ).reset_index(drop=True)

    best = max(
        all_records,
        key=lambda x: x["welfare"]
    )

    return best, search_df

print("\n")
print("=" * 70)
print("START TAX DECOMPOSITION")
print("=" * 70)

if not os.path.exists(ORIGINAL_TAX_SEARCH_FILE):
    raise FileNotFoundError(
        "\nExisting tutoring-tax search result not found:\n"
        f"{ORIGINAL_TAX_SEARCH_FILE}\n\n"
        "Please check the path or copy the previously generated "
        "results_tut_tax_search_summary.csv into the Model solution folder."
    )

original_tax_search = pd.read_csv(
    ORIGINAL_TAX_SEARCH_FILE
)

idx_original_best = original_tax_search["welfare"].idxmax()

tau_recycled_star = float(
    original_tax_search.loc[
        idx_original_best,
        "tau_p"
    ]
)

original_recycled_welfare = float(
    original_tax_search.loc[
        idx_original_best,
        "welfare"
    ]
)

print(
    "\nExisting recycled-tax optimum:"
)

print(
    f"tau_recycled_star = {tau_recycled_star:.4f}"
)

print(
    f"W_recycled_star = {original_recycled_welfare:.8f}"
)

print("\n")
print("=" * 70)
print("COUNTERFACTUAL A")
print("Same tax rate, but NO recycling")
print("=" * 70)

same_tau_regulatory = evaluate_regulatory_only_tax(
    tau_p=tau_recycled_star,
    seed=20251001,
    welfare_measure="mean",
    verbose=True,
)

results_tax_reg_same_tau = (
    same_tau_regulatory["results_df"]
)

print("\nCounterfactual A results:")

print(
    f"tau                = "
    f"{same_tau_regulatory['tau_p']:.4f}"
)

print(
    f"eps_school         = "
    f"{same_tau_regulatory['eps_school']:.8f}"
)

print(
    f"tax revenue        = "
    f"{same_tau_regulatory['g_tut']:.8f}"
)

print(
    f"regulatory welfare = "
    f"{same_tau_regulatory['welfare']:.8f}"
)

print(
    f"recycled welfare   = "
    f"{original_recycled_welfare:.8f}"
)

print(
    f"recycling welfare difference "
    f"(recycled - regulatory-only) = "
    f"{original_recycled_welfare - same_tau_regulatory['welfare']:.8f}"
)

print("\n")
print("=" * 70)
print("COUNTERFACTUAL B")
print("Optimal regulatory-only tax")
print("=" * 70)

best_reg_tax, reg_tax_search_df = (
    direct_grid_search_regulatory_only_tax(
        tau_min=0.0,
        tau_max=0.30,
        tau_step=0.01,
        seed=20251001,
        welfare_measure="mean",
    )
)

results_tax_reg_opt = (
    best_reg_tax["results_df"]
)

print("\n")
print("=" * 70)
print("BEST REGULATORY-ONLY TAX")
print("=" * 70)

print(
    f"optimal tau        = "
    f"{best_reg_tax['tau_p']:.4f}"
)

print(
    f"eps_school         = "
    f"{best_reg_tax['eps_school']:.8f}"
)

print(
    f"tax revenue        = "
    f"{best_reg_tax['g_tut']:.8f}"
)

print(
    f"welfare            = "
    f"{best_reg_tax['welfare']:.8f}"
)

same_tau_path = os.path.join(
    MODEL_OUTDIR,
    "results_tax_regulatory_only_same_tau.csv"
)

optimal_reg_path = os.path.join(
    MODEL_OUTDIR,
    "results_tax_regulatory_only_opt.csv"
)

search_reg_path = os.path.join(
    MODEL_OUTDIR,
    "results_tax_regulatory_only_search_summary.csv"
)

results_tax_reg_same_tau.to_csv(
    same_tau_path,
    index=False
)

results_tax_reg_opt.to_csv(
    optimal_reg_path,
    index=False
)

reg_tax_search_df.to_csv(
    search_reg_path,
    index=False
)

decomposition_summary = pd.DataFrame([
    {
        "scenario": "recycled_tax_original_optimum",
        "tau_p": tau_recycled_star,
        "welfare": original_recycled_welfare,
        "tax_recycling": 1,
    },
    {
        "scenario": "regulatory_only_same_tau",
        "tau_p": same_tau_regulatory["tau_p"],
        "welfare": same_tau_regulatory["welfare"],
        "tax_recycling": 0,
    },
    {
        "scenario": "regulatory_only_own_optimum",
        "tau_p": best_reg_tax["tau_p"],
        "welfare": best_reg_tax["welfare"],
        "tax_recycling": 0,
    },
])

summary_path = os.path.join(
    MODEL_OUTDIR,
    "tax_decomposition_summary.csv"
)

decomposition_summary.to_csv(
    summary_path,
    index=False
)

print("\n")
print("=" * 70)
print("TAX DECOMPOSITION COMPLETE")
print("=" * 70)

print(decomposition_summary)

print("\nSaved files:")

print(same_tau_path)
print(optimal_reg_path)
print(search_reg_path)
print(summary_path)