import os
import re
import glob
from dataclasses import dataclass
from typing import Dict, List, Optional

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.nonparametric.smoothers_lowess import lowess


PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

P0_DEFAULT = 0.8726899
W_DEFAULT = 1.0
RHO_CRRA_DEFAULT = 2.38847978
DROP_Q_DEFAULT = 0.01
ES_TOTAL_DEFAULT = 0.1826


CALIBRATED_ES = 0.1826
OMEGA_STAR = 0.30816
OMEGA_ATOL = 5e-6


BM_PHI_STAR = None
BM_A_GAP_STAR = None
CALIBRATED_Q1 = None
CALIBRATED_Q2 = None


LOWESS_FRAC_UNIFIED = 0.40


plt.rcParams["figure.dpi"] = 160
plt.rcParams["savefig.dpi"] = 300
plt.rcParams["font.size"] = 10
plt.rcParams["axes.titlesize"] = 11
plt.rcParams["axes.labelsize"] = 10
plt.rcParams["legend.fontsize"] = 10

POLICY_LABELS = {
    "baseline": "Baseline",
    "ban": "Ban",
    "ban_private": "Ban",
    "black_market": "Ban + Black market",
    "ban_blackmarket": "Ban + Black market",
    "tut_tax": "Tutoring tax",
    "tutoring_tax_opt": "Tutoring tax",
}

STYLE_MAP = {
    "baseline": dict(color="black", linestyle="-"),
    "ban": dict(color="black", linestyle="--"),
    "ban_private": dict(color="black", linestyle="--"),
    "black_market": dict(color="black", linestyle=":"),
    "ban_blackmarket": dict(color="black", linestyle=":"),
    "tut_tax": dict(color="black", linestyle="-."),
    "tutoring_tax_opt": dict(color="black", linestyle="-."),
}

RAW_LINE_ALPHA = 0.22
RAW_LINE_WIDTH = 0.9
SMOOTH_LINE_WIDTH = 2.2

REFERENCE_LINE_STYLE = dict(
    linestyle="--",
    linewidth=1.0,
    alpha=0.40,
    color="steelblue"
)

LEGEND_BOTTOM_KW = dict(
    loc="lower center",
    ncol=4,
    frameon=False,
    fontsize=10,
    bbox_to_anchor=(0.5, 0.01)
)

DRAFT_OUTPUT_DIR = os.path.join(PROJECT_ROOT, 'Draft')

GROUP_ORDER = ["Bottom 30%", "Middle 40%", "Top 30%"]

GROUP_STYLE = {
    "Bottom 30%": dict(color="black", linestyle="-"),
    "Middle 40%": dict(color="black", linestyle="--"),
    "Top 30%": dict(color="black", linestyle=":"),
}

CUTS_FINE = np.array([5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 100], dtype=float)
BIN_LABELS_FINE = [
    f"{int(CUTS_FINE[i])}-{int(CUTS_FINE[i+1])}"
    for i in range(len(CUTS_FINE) - 1)
]

BM_KEY4_PANELS = [
    ("CEV", "Welfare change relative to baseline (CEV)"),
    ("mean_h_child", "Mean child human capital"),
    ("tutor_part", "Tutoring participation rate"),
    ("UM_20_to_80", "Upward mobility from 20 to 80"),
]

BM_GROUP_KEY4_PANELS = [
    ("CEV", "Welfare change relative to baseline (CEV)"),
    ("mean_h_child", "Mean child human capital"),
    ("tutor_part", "Tutoring participation rate"),
    ("UM_20_to_80", "Probability of entering top 20%"),
]

SCEN_FILES_Q = {
    "baseline": "01_baseline.csv",
    "ban_private": "02_ban_private.csv",
    "ban_blackmarket": "03_ban_blackmarket.csv",
    "tutoring_tax_opt": "04_tutoring_tax_opt.csv",
}


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def savefig_with_draft_copy(path: str, **kwargs) -> None:

    plt.savefig(path, **kwargs)
    ensure_dir(DRAFT_OUTPUT_DIR)
    draft_path = os.path.join(DRAFT_OUTPUT_DIR, os.path.basename(path))
    plt.savefig(draft_path, **kwargs)


def safe_mean(x) -> float:
    x = np.asarray(x, dtype=np.float64)
    x = x[np.isfinite(x)]
    return float(np.mean(x)) if x.size else np.nan


def gini(x) -> float:
    x = np.asarray(x, dtype=np.float64)
    x = x[np.isfinite(x)]
    if x.size == 0:
        return np.nan
    xmin = x.min()
    if xmin < 0:
        x = x - xmin
    if np.allclose(x, 0):
        return 0.0
    x = np.sort(x)
    n = x.size
    cumx = np.cumsum(x)
    return float((n + 1 - 2.0 * np.sum(cumx) / cumx[-1]) / n)


def trim_by_utility(
    df: pd.DataFrame,
    u_col: str = "U",
    drop_q: float = DROP_Q_DEFAULT
) -> pd.DataFrame:
    if u_col not in df.columns:
        return df.iloc[0:0].copy()
    u = pd.to_numeric(df[u_col], errors="coerce").to_numpy(np.float64)
    mask = np.isfinite(u)
    if mask.sum() == 0:
        return df.iloc[0:0].copy()
    cutoff = np.quantile(u[mask], drop_q)
    keep = mask & (u >= cutoff)
    return df.loc[keep].copy()


def filter_income_ge_es(
    df: pd.DataFrame,
    es_total: float = ES_TOTAL_DEFAULT,
    income_col: str = "income"
) -> pd.DataFrame:

    if income_col in df.columns:
        y = pd.to_numeric(df[income_col], errors="coerce").to_numpy(np.float64)
    elif "hp_parent" in df.columns:
        y = W_DEFAULT * pd.to_numeric(df["hp_parent"], errors="coerce").to_numpy(np.float64)
    else:
        return df.iloc[0:0].copy()

    mask = np.isfinite(y) & (y >= float(es_total))
    return df.loc[mask].copy()


def filter_for_welfare(
    df: pd.DataFrame,
    es_total: float = ES_TOTAL_DEFAULT,
    u_col: str = "U",
    drop_q: float = DROP_Q_DEFAULT
) -> pd.DataFrame:

    d = filter_income_ge_es(df, es_total=es_total)
    d = trim_by_utility(d, u_col=u_col, drop_q=drop_q)
    return d


def cev_from_meanU(U_pol_mean: float, U_base_mean: float, rho: float) -> float:
    U_pol_mean = float(U_pol_mean)
    U_base_mean = float(U_base_mean)
    if (not np.isfinite(U_pol_mean)) or (not np.isfinite(U_base_mean)) or U_base_mean == 0:
        return np.nan
    ratio = U_pol_mean / U_base_mean
    if ratio <= 0:
        return np.nan
    return float(ratio ** (1.0 / (1.0 - float(rho))) - 1.0)


def percentile_rank(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=np.float64)
    order = np.argsort(x, kind="mergesort")
    rank = np.empty_like(order, dtype=np.int64)
    rank[order] = np.arange(len(x), dtype=np.int64)
    return (rank + 1) / len(x)


def rank_rank_slope_df(
    df: pd.DataFrame,
    hp_col: str = "hp_parent",
    hc_col: str = "h_child"
) -> Dict[str, float]:
    hp = pd.to_numeric(df[hp_col], errors="coerce").to_numpy(np.float64)
    hc = pd.to_numeric(df[hc_col], errors="coerce").to_numpy(np.float64)
    mask = np.isfinite(hp) & np.isfinite(hc)
    hp, hc = hp[mask], hc[mask]
    if hp.size == 0:
        return {"beta_rank_rank": np.nan, "mobility_1_minus_beta": np.nan}
    pr = percentile_rank(hp)
    cr = percentile_rank(hc)
    X = np.column_stack([np.ones_like(pr), pr])
    beta = np.linalg.lstsq(X, cr, rcond=None)[0][1]
    return {
        "beta_rank_rank": float(beta),
        "mobility_1_minus_beta": float(1.0 - beta),
    }


def upward_mobility_20_to_80(
    df: pd.DataFrame,
    hp_col: str = "hp_parent",
    hc_col: str = "h_child"
) -> float:
    hp = pd.to_numeric(df[hp_col], errors="coerce").to_numpy(np.float64)
    hc = pd.to_numeric(df[hc_col], errors="coerce").to_numpy(np.float64)
    mask = np.isfinite(hp) & np.isfinite(hc)
    hp, hc = hp[mask], hc[mask]
    if hp.size == 0:
        return np.nan
    pr = percentile_rank(hp)
    cr = percentile_rank(hc)
    bottom20 = pr <= 0.2
    if bottom20.sum() == 0:
        return np.nan
    return float(np.mean(cr[bottom20] >= 0.8))


def tutoring_out_of_pocket(df: pd.DataFrame) -> np.ndarray:
    n = len(df)
    base = (
        pd.to_numeric(df["tutor_cost_linear_base"], errors="coerce").to_numpy(np.float64)
        if "tutor_cost_linear_base" in df.columns else np.zeros(n)
    )
    bm = (
        pd.to_numeric(df["bm_wedge"], errors="coerce").to_numpy(np.float64)
        if "bm_wedge" in df.columns else np.zeros(n)
    )
    tax = (
        pd.to_numeric(df["tut_tax_i"], errors="coerce").to_numpy(np.float64)
        if "tut_tax_i" in df.columns else np.zeros(n)
    )
    return np.asarray(base + bm + tax, dtype=np.float64)


def tutor_share_array(
    df: pd.DataFrame,
    income_col: str = "income",
    w: float = W_DEFAULT
) -> np.ndarray:
    if income_col in df.columns:
        y = pd.to_numeric(df[income_col], errors="coerce").to_numpy(np.float64)
    elif "hp_parent" in df.columns:
        y = w * pd.to_numeric(df["hp_parent"], errors="coerce").to_numpy(np.float64)
    else:
        return np.full(len(df), np.nan)

    tut = tutoring_out_of_pocket(df)
    return tut / (y + 1e-12)


def tutor_participation(
    df: pd.DataFrame,
    income_col: str = "income",
    cutoff_share: float = 0.0
) -> float:
    share = tutor_share_array(df, income_col=income_col)
    if income_col in df.columns:
        y = pd.to_numeric(df[income_col], errors="coerce").to_numpy(np.float64)
    else:
        y = W_DEFAULT * pd.to_numeric(df["hp_parent"], errors="coerce").to_numpy(np.float64)

    mask = np.isfinite(share) & np.isfinite(y) & (y > 0)
    if mask.sum() == 0:
        return np.nan
    return float(np.mean(share[mask] > cutoff_share))


def tutor_share_mean(
    df: pd.DataFrame,
    income_col: str = "income",
    trim_pct: float = 0.01
) -> float:
    share = tutor_share_array(df, income_col=income_col)
    if income_col in df.columns:
        y = pd.to_numeric(df[income_col], errors="coerce").to_numpy(np.float64)
    else:
        y = W_DEFAULT * pd.to_numeric(df["hp_parent"], errors="coerce").to_numpy(np.float64)

    share = share[np.isfinite(share) & np.isfinite(y) & (y > 0)]
    if share.size == 0:
        return np.nan

    if trim_pct and share.size >= 50:
        lo, hi = np.quantile(share, [trim_pct, 1 - trim_pct])
        share = share[(share >= lo) & (share <= hi)]

    return float(np.mean(share)) if share.size else np.nan


def tutor_share_conditional(
    df: pd.DataFrame,
    income_col: str = "income",
    cutoff_share: float = 0.0,
    trim_pct: float = 0.01
) -> float:
    share = tutor_share_array(df, income_col=income_col)
    if income_col in df.columns:
        y = pd.to_numeric(df[income_col], errors="coerce").to_numpy(np.float64)
    else:
        y = W_DEFAULT * pd.to_numeric(df["hp_parent"], errors="coerce").to_numpy(np.float64)

    share = share[np.isfinite(share) & np.isfinite(y) & (y > 0)]
    share = share[share > cutoff_share]
    if share.size == 0:
        return np.nan

    if trim_pct and share.size >= 50:
        lo, hi = np.quantile(share, [trim_pct, 1 - trim_pct])
        share = share[(share >= lo) & (share <= hi)]

    return float(np.mean(share)) if share.size else np.nan


def _collapse_for_plot(df: pd.DataFrame, x_col: str, y_col: str) -> pd.DataFrame:
    tmp = df[[x_col, y_col]].copy()
    tmp[x_col] = pd.to_numeric(tmp[x_col], errors="coerce")
    tmp[y_col] = pd.to_numeric(tmp[y_col], errors="coerce")
    tmp = tmp.dropna()

    if tmp.empty:
        return tmp

    tmp = (
        tmp.groupby(x_col, as_index=False)[y_col]
           .mean()
           .sort_values(x_col)
           .reset_index(drop=True)
    )
    return tmp


def set_sparse_xticks(ax, xvals, max_labels: int = 6, digits: int = 3):
    xvals = np.asarray(xvals, dtype=float)
    xvals = xvals[np.isfinite(xvals)]
    if xvals.size == 0:
        return

    xvals = np.unique(np.sort(xvals))
    if xvals.size <= max_labels:
        ticks = xvals
    else:
        idx = np.linspace(0, xvals.size - 1, max_labels).round().astype(int)
        idx = np.unique(idx)
        ticks = xvals[idx]

    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{v:.{digits}f}" for v in ticks])


def set_sparse_xticks_without_reference(
    ax,
    xvals,
    x_ref=None,
    max_labels: int = 6,
    digits: int = 3
):
    xvals = np.asarray(xvals, dtype=float)
    xvals = xvals[np.isfinite(xvals)]
    if xvals.size == 0:
        return

    xvals = np.unique(np.sort(xvals))
    if xvals.size <= max_labels:
        ticks = xvals
    else:
        idx = np.linspace(0, xvals.size - 1, max_labels).round().astype(int)
        idx = np.unique(idx)
        ticks = xvals[idx]

    if x_ref is not None and np.isfinite(x_ref):
        ticks = np.asarray([t for t in ticks if not np.isclose(t, x_ref, atol=1e-10)], dtype=float)

    if ticks.size == 0:
        return

    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{v:.{digits}f}" for v in ticks])


def set_robustness_fixed_xticks(ax, x_col):

    tick_settings = {
        "theta_inh": ([0.15, 0.17, 0.19, 0.21, 0.23], 2),
        "sigma_inh": ([0.52, 0.59, 0.66, 0.73, 0.80], 2),
        "q2": ([0.75, 0.80, 0.85, 0.90, 0.95], 2),
        "q1": ([0.35, 0.425, 0.50, 0.575, 0.65], 3),
    }
    ticks, digits = tick_settings[x_col]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{v:.{digits}f}" for v in ticks])


def add_reference_line(ax, x_ref):
    if x_ref is not None and np.isfinite(x_ref):
        ax.axvline(x=float(x_ref), **REFERENCE_LINE_STYLE)


def finalize_figure_with_bottom_legend(fig, handles, labels):
    if handles:
        fig.legend(handles, labels, **LEGEND_BOTTOM_KW)
    plt.tight_layout(rect=[0, 0.08, 1, 1])


def plot_smoothed_series(
    ax,
    x,
    y,
    policy_key: str,
    label: Optional[str] = None,
    lowess_frac: float = LOWESS_FRAC_UNIFIED
):
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    mask = np.isfinite(x) & np.isfinite(y)
    x = x[mask]
    y = y[mask]

    if x.size == 0:
        return None

    order = np.argsort(x)
    x = x[order]
    y = y[order]

    style = STYLE_MAP[policy_key]

    ax.plot(
        x, y,
        linewidth=RAW_LINE_WIDTH,
        alpha=RAW_LINE_ALPHA,
        color="black",
        linestyle=style["linestyle"],
        zorder=1
    )

    if x.size >= 3:
        frac_use = min(max(lowess_frac, 0.05), 1.0)
        smoothed = lowess(y, x, frac=frac_use, it=0, return_sorted=True)
        line, = ax.plot(
            smoothed[:, 0],
            smoothed[:, 1],
            linewidth=SMOOTH_LINE_WIDTH,
            color="black",
            linestyle=style["linestyle"],
            label=label,
            zorder=3
        )
    else:
        line, = ax.plot(
            x, y,
            linewidth=SMOOTH_LINE_WIDTH,
            color="black",
            linestyle=style["linestyle"],
            label=label,
            zorder=3
        )

    return line


def plot_unsmoothed_series(
    ax,
    x,
    y,
    policy_key: str,
    label: Optional[str] = None
):
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    mask = np.isfinite(x) & np.isfinite(y)
    x = x[mask]
    y = y[mask]

    if x.size == 0:
        return None

    order = np.argsort(x)
    x = x[order]
    y = y[order]

    style = STYLE_MAP[policy_key]

    line, = ax.plot(
        x, y,
        linewidth=SMOOTH_LINE_WIDTH,
        color="black",
        linestyle=style["linestyle"],
        label=label,
        zorder=3
    )
    return line


def plot_group_line(ax, x, y, group_name: str, label=None, lowess_frac: float = LOWESS_FRAC_UNIFIED):
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    mask = np.isfinite(x) & np.isfinite(y)
    x = x[mask]
    y = y[mask]

    if x.size == 0:
        return None

    order = np.argsort(x)
    x = x[order]
    y = y[order]

    style = GROUP_STYLE[group_name]

    ax.plot(
        x, y,
        linewidth=RAW_LINE_WIDTH,
        alpha=RAW_LINE_ALPHA,
        color="black",
        linestyle=style["linestyle"],
        zorder=1
    )

    if x.size >= 3:
        smoothed = lowess(
            y, x,
            frac=min(max(lowess_frac, 0.05), 1.0),
            it=0,
            return_sorted=True
        )
        line, = ax.plot(
            smoothed[:, 0],
            smoothed[:, 1],
            color="black",
            linestyle=style["linestyle"],
            linewidth=SMOOTH_LINE_WIDTH,
            label=label,
            zorder=3
        )
    else:
        line, = ax.plot(
            x, y,
            color="black",
            linestyle=style["linestyle"],
            linewidth=SMOOTH_LINE_WIDTH,
            label=label,
            zorder=3
        )

    return line


def assign_bins_own_dist(df: pd.DataFrame, hp_col: str, cuts: np.ndarray) -> np.ndarray:
    hp = pd.to_numeric(df[hp_col], errors="coerce").to_numpy(np.float64)
    n = hp.size
    order = np.argsort(hp, kind="mergesort")
    rank = np.empty_like(order, dtype=np.int64)
    rank[order] = np.arange(n, dtype=np.int64)
    pct_rank = (rank + 1) / n * 100.0

    bin_id = np.full(n, -1, dtype=np.int32)
    keep = pct_rank >= cuts[0]
    pct_k = pct_rank[keep]

    tmp = np.searchsorted(cuts, pct_k, side="right") - 1
    tmp = np.clip(tmp, 0, len(cuts) - 2)
    bin_id[keep] = tmp.astype(np.int32)
    bin_id[pct_rank >= cuts[-1]] = len(cuts) - 2
    return bin_id


def aggregate_metrics(df: pd.DataFrame, scenario_name: str) -> Dict[str, float]:
    d_main = filter_income_ge_es(df, es_total=ES_TOTAL_DEFAULT)
    d_welfare = filter_for_welfare(
        df,
        es_total=ES_TOTAL_DEFAULT,
        u_col="U",
        drop_q=DROP_Q_DEFAULT
    )

    rr = rank_rank_slope_df(d_main) if len(d_main) else {"beta_rank_rank": np.nan, "mobility_1_minus_beta": np.nan}

    out = {
        "scenario": scenario_name,
        "N_total": int(len(df)),
        "N_income_ge_es": int(len(d_main)),
        "N_welfare_used": int(len(d_welfare)),
        "meanU": safe_mean(d_welfare["U"]) if "U" in d_welfare.columns else np.nan,
        "mean_h_child": safe_mean(d_main["h_child"]) if "h_child" in d_main.columns else np.nan,
        "gini_income": gini(d_main["income"]) if "income" in d_main.columns else np.nan,
        "tutor_part": tutor_participation(d_main),
        "tutor_share_mean": tutor_share_mean(d_main),
        "tutor_share_cond": tutor_share_conditional(d_main),
        "UM_20_to_80": upward_mobility_20_to_80(d_main) if len(d_main) else np.nan,
        "mobility_1_minus_beta": rr["mobility_1_minus_beta"],
        "share_j0": np.mean(d_main["j_child"] == 0) if "j_child" in d_main.columns and len(d_main) else np.nan,
        "share_j1": np.mean(d_main["j_child"] == 1) if "j_child" in d_main.columns and len(d_main) else np.nan,
        "share_j2": np.mean(d_main["j_child"] == 2) if "j_child" in d_main.columns and len(d_main) else np.nan,
    }

    for c in ["tau_p", "eps_school", "g_tut", "budget_gap", "phi_used"]:
        out[c] = float(d_main[c].iloc[0]) if c in d_main.columns and len(d_main) else np.nan

    return out


def bin_stats_own_dist_plus(
    df: pd.DataFrame,
    hp_col: str = "hp_parent",
    income_col: str = "income",
    hchild_col: str = "h_child",
    U_col: str = "U",
    cuts: np.ndarray = CUTS_FINE,
    bin_labels: Optional[List[str]] = None
) -> Dict[str, np.ndarray]:
    if bin_labels is None:
        bin_labels = [f"{int(cuts[i])}-{int(cuts[i+1])}" for i in range(len(cuts)-1)]

    bin_id = assign_bins_own_dist(df, hp_col=hp_col, cuts=cuts)
    n_bins = len(cuts) - 1

    out = {
        "meanU": np.full(n_bins, np.nan),
        "mean_income": np.full(n_bins, np.nan),
        "mean_h_child": np.full(n_bins, np.nan),
        "tutor_part": np.full(n_bins, np.nan),
        "tutor_share_mean": np.full(n_bins, np.nan),
        "tutor_share_cond": np.full(n_bins, np.nan),
        "UM_20_to_80": np.full(n_bins, np.nan),
        "n_main": np.zeros(n_bins, dtype=int),
        "n_welfare": np.zeros(n_bins, dtype=int),
        "bin_label": bin_labels.copy(),
    }

    for b in range(n_bins):
        sub_raw = df.loc[bin_id == b].copy()
        if len(sub_raw) == 0:
            continue

        sub_main = filter_income_ge_es(sub_raw, es_total=ES_TOTAL_DEFAULT, income_col=income_col)
        sub_welfare = filter_for_welfare(
            sub_raw,
            es_total=ES_TOTAL_DEFAULT,
            u_col=U_col,
            drop_q=DROP_Q_DEFAULT
        )

        out["n_main"][b] = len(sub_main)
        out["n_welfare"][b] = len(sub_welfare)

        out["meanU"][b] = safe_mean(sub_welfare[U_col]) if U_col in sub_welfare.columns and len(sub_welfare) else np.nan
        out["mean_income"][b] = safe_mean(sub_main[income_col]) if income_col in sub_main.columns and len(sub_main) else np.nan
        out["mean_h_child"][b] = safe_mean(sub_main[hchild_col]) if hchild_col in sub_main.columns and len(sub_main) else np.nan
        out["tutor_part"][b] = tutor_participation(sub_main, income_col=income_col) if len(sub_main) else np.nan
        out["tutor_share_mean"][b] = tutor_share_mean(sub_main, income_col=income_col) if len(sub_main) else np.nan
        out["tutor_share_cond"][b] = tutor_share_conditional(sub_main, income_col=income_col) if len(sub_main) else np.nan
        out["UM_20_to_80"][b] = upward_mobility_20_to_80(sub_main) if len(sub_main) else np.nan

    return out


def plot_bins_6panel_delta_to_baseline_no_color(
    baseline_df: pd.DataFrame,
    policy_dfs: Dict[str, pd.DataFrame],
    out_path: str
) -> None:
    x = np.arange(len(BIN_LABELS_FINE))
    base = bin_stats_own_dist_plus(baseline_df)
    pol_stats = {k: bin_stats_own_dist_plus(v) for k, v in policy_dfs.items()}

    pol_cev = {}
    for name, st in pol_stats.items():
        arr = np.full(len(BIN_LABELS_FINE), np.nan)
        for i in range(len(BIN_LABELS_FINE)):
            cev = cev_from_meanU(st["meanU"][i], base["meanU"][i], RHO_CRRA_DEFAULT)
            arr[i] = 100.0 * cev if np.isfinite(cev) else np.nan
        pol_cev[name] = arr

    names = list(pol_stats.keys())
    fig, axes = plt.subplots(2, 3, figsize=(15, 9), sharex=True)
    axes = axes.flatten()

    panels = [
        ("CEV", "Change in welfare (CEV, percentage points)"),
        ("mean_h_child", "Change in mean child human capital"),
        ("tutor_part", "Change in tutoring participation rate"),
        ("tutor_share_mean", "Change in mean tutoring intensity"),
        ("tutor_share_cond", "Change in conditional tutoring intensity"),
        ("UM_20_to_80", "Upward mobility from 20 to 80"),
    ]

    legend_handles, legend_labels = [], []

    axes[0].axhline(0, linestyle="--", linewidth=1, color="black")
    for name in names:
        line = plot_unsmoothed_series(
            axes[0], x, pol_cev[name], name,
            label=POLICY_LABELS.get(name, name)
        )
        if line is not None:
            legend_handles.append(line)
            legend_labels.append(POLICY_LABELS.get(name, name))
    axes[0].set_title(panels[0][1])

    for ax, (key, panel_title) in zip(axes[1:], panels[1:]):
        ax.axhline(0, linestyle="--", linewidth=1, color="black")
        for name in names:
            if name in ("ban", "ban_private") and key.startswith("tutor_"):
                continue
            y = np.array(pol_stats[name][key], dtype=float) - np.array(base[key], dtype=float)
            plot_unsmoothed_series(
                ax, x, y, name,
                label=POLICY_LABELS.get(name, name)
            )
        ax.set_title(panel_title)

    xticks = x[::2] if len(x) > 6 else x
    for ax in axes:
        ax.set_xticks(xticks)
        ax.set_xticklabels([BIN_LABELS_FINE[i] for i in xticks])

    finalize_figure_with_bottom_legend(fig, legend_handles, legend_labels)
    savefig_with_draft_copy(out_path, bbox_inches="tight")
    plt.close()


def make_policy_comparison_outputs(
    model_solution_dir: str,
    out_dir: Optional[str] = None
) -> None:
    if out_dir is None:
        out_dir = os.path.join(model_solution_dir, "_plots_integrated")
    ensure_dir(out_dir)

    files = {
        "baseline": os.path.join(model_solution_dir, "results_baseline.csv"),
        "ban": os.path.join(model_solution_dir, "results_ban.csv"),
        "black_market": os.path.join(model_solution_dir, "results_bm.csv"),
        "tut_tax": os.path.join(model_solution_dir, "results_tut_tax_opt.csv"),
    }
    dfs = {k: pd.read_csv(v) for k, v in files.items() if os.path.exists(v)}

    if "baseline" not in dfs:
        print("[policy comparison] baseline file not found, skipped.")
        return

    agg = pd.DataFrame([aggregate_metrics(df, k) for k, df in dfs.items()])
    base_u = float(agg.loc[agg["scenario"] == "baseline", "meanU"].iloc[0])
    agg["CEV"] = agg["meanU"].apply(
        lambda u: 0.0 if np.isclose(u, base_u) else cev_from_meanU(u, base_u, RHO_CRRA_DEFAULT)
    )
    agg["CEV_pct"] = 100.0 * agg["CEV"]
    agg.to_csv(os.path.join(out_dir, "aggregate_policy_comparison.csv"), index=False)

    plt.figure(figsize=(6, 4.5))
    x = np.arange(len(agg))
    plt.bar(x, agg["CEV_pct"])
    plt.axhline(0, ls="--", lw=1)
    plt.xticks(x, [POLICY_LABELS.get(s, s) for s in agg["scenario"]], rotation=15, ha="right")
    plt.ylabel("Welfare change relative to baseline (CEV, %)")
    plt.tight_layout()
    savefig_with_draft_copy(os.path.join(out_dir, "aggregate_cev_bar.png"), bbox_inches="tight")
    plt.close()

    policy_dfs = {k: v for k, v in dfs.items() if k != "baseline"}
    plot_bins_6panel_delta_to_baseline_no_color(
        dfs["baseline"],
        policy_dfs,
        os.path.join(out_dir, "policy_effects_by_parent_bin_6panel.png")
    )

    print(f"[policy comparison] saved to {out_dir}")


def plot_black_market_horizontal_key4(
    dsub: pd.DataFrame,
    xcol: str,
    xlabel: str,
    out_path: str,
    lowess_frac: float = LOWESS_FRAC_UNIFIED,
    x_ref: Optional[float] = None
) -> None:
    if dsub.empty:
        return

    dsub = dsub.sort_values(xcol).copy()

    fig, axes = plt.subplots(1, 4, figsize=(16, 4.8), dpi=160)
    xvals_all = np.sort(pd.to_numeric(dsub[xcol], errors="coerce").dropna().unique())

    for i, (ycol, panel_title) in enumerate(BM_KEY4_PANELS):
        ax = axes[i]

        if ycol not in dsub.columns:
            ax.set_visible(False)
            continue

        collapsed = _collapse_for_plot(dsub, x_col=xcol, y_col=ycol)
        if collapsed.empty:
            ax.set_visible(False)
            continue

        x = collapsed[xcol].to_numpy(float)
        y = collapsed[ycol].to_numpy(float)

        x = np.asarray(x, dtype=np.float64)
        y = np.asarray(y, dtype=np.float64)
        mask = np.isfinite(x) & np.isfinite(y)
        x = x[mask]
        y = y[mask]

        if x.size == 0:
            ax.set_visible(False)
            continue

        order = np.argsort(x)
        x = x[order]
        y = y[order]

        ax.plot(
            x, y,
            linewidth=RAW_LINE_WIDTH,
            alpha=RAW_LINE_ALPHA,
            color="black",
            linestyle="-",
            zorder=1
        )

        if x.size >= 3:
            smoothed = lowess(
                y, x,
                frac=min(max(lowess_frac, 0.05), 1.0),
                it=0,
                return_sorted=True
            )
            ax.plot(
                smoothed[:, 0],
                smoothed[:, 1],
                color="black",
                linestyle="-",
                linewidth=SMOOTH_LINE_WIDTH,
                zorder=3
            )
        else:
            ax.plot(
                x, y,
                color="black",
                linestyle="-",
                linewidth=SMOOTH_LINE_WIDTH,
                zorder=3
            )

        ax.set_title(panel_title)
        ax.set_xlabel(xlabel)
        ax.set_ylabel("")
        add_reference_line(ax, x_ref)
        set_sparse_xticks(ax, xvals_all, max_labels=6, digits=3)
        ax.set_box_aspect(1)

    plt.tight_layout()
    savefig_with_draft_copy(out_path, bbox_inches="tight")
    plt.close()


def plot_black_market_from_summary(
    summary_csv: str,
    out_dir: Optional[str] = None,
    lowess_frac: float = LOWESS_FRAC_UNIFIED
) -> None:
    df = pd.read_csv(summary_csv)
    if out_dir is None:
        out_dir = os.path.dirname(summary_csv)
    ensure_dir(out_dir)

    sweep_info = [
        ("phi", "phi_grid", "Enforcement parameter", BM_PHI_STAR,
         "bm_robustness_phi_key4_horizontal.png"),
        ("a_gap", "a_gap_grid", "Access gap parameter", BM_A_GAP_STAR,
         "bm_robustness_a_gap_key4_horizontal.png"),
    ]

    for sweep_name, xcol, xlabel, xref, fname in sweep_info:
        dsub = df[df["sweep"] == sweep_name].copy()
        if dsub.empty:
            continue

        plot_black_market_horizontal_key4(
            dsub=dsub,
            xcol=xcol,
            xlabel=xlabel,
            out_path=os.path.join(out_dir, fname),
            lowess_frac=lowess_frac,
            x_ref=xref
        )

    print(f"[black market] saved to {out_dir}")


def parse_es_from_filename(path: str) -> Optional[float]:
    fname = os.path.basename(path)
    m = re.search(r"_es_([0-9]+p[0-9]+)\.csv$", fname)
    return float(m.group(1).replace("p", ".")) if m else None


def parse_policy_from_es_filename(path: str) -> Optional[str]:
    fname = os.path.basename(path)
    mapping = {
        "results_baseline_es_": "baseline",
        "results_ban_private_es_": "ban_private",
        "results_ban_blackmarket_es_": "ban_blackmarket",
        "results_tutoring_tax_opt_es_": "tutoring_tax_opt",
    }
    for prefix, policy in mapping.items():
        if fname.startswith(prefix):
            return policy
    return None


def compute_tutoring_stats_from_micro(
    df: pd.DataFrame,
    p0: float = P0_DEFAULT,
    use_share_cutoff: bool = True,
    cutoff: float = 0.0
) -> Dict[str, float]:
    df = filter_income_ge_es(df, es_total=ES_TOTAL_DEFAULT, income_col="income")

    p = pd.to_numeric(df["p"], errors="coerce").to_numpy(np.float64)
    income = pd.to_numeric(df["income"], errors="coerce").to_numpy(np.float64)

    mask = np.isfinite(p) & np.isfinite(income) & (income > 0)
    p = p[mask]
    income = income[mask]

    if p.size == 0:
        um = upward_mobility_20_to_80(df) if {"hp_parent", "h_child"}.issubset(df.columns) else np.nan
        return {
            "tutoring_participation_rate": np.nan,
            "mean_tutoring_intensity": np.nan,
            "conditional_tutoring_intensity": np.nan,
            "UM_20_to_80": um,
        }

    share = ((1.0 + p0) * p) / income
    participate = share > cutoff if use_share_cutoff else p > cutoff
    um = upward_mobility_20_to_80(df) if {"hp_parent", "h_child"}.issubset(df.columns) else np.nan

    return {
        "tutoring_participation_rate": float(np.mean(participate)),
        "mean_tutoring_intensity": float(np.mean(share)),
        "conditional_tutoring_intensity": float(np.mean(share[participate])) if np.any(participate) else 0.0,
        "UM_20_to_80": um,
    }


def make_es_outputs(
    base_dir: str,
    out_dir: Optional[str] = None,
    smooth: bool = True,
    lowess_frac: float = LOWESS_FRAC_UNIFIED
) -> None:
    summary_path = os.path.join(base_dir, "summary_es_sweep_policy_comparison.csv")
    if not os.path.exists(summary_path):
        print("[es sweep] summary file not found, skipped.")
        return

    if out_dir is None:
        out_dir = os.path.join(base_dir, "_plots_es_sweep_integrated")
    ensure_dir(out_dir)

    rows = []
    for fp in sorted(glob.glob(os.path.join(base_dir, "results_*_es_*.csv"))):
        es_val = parse_es_from_filename(fp)
        policy = parse_policy_from_es_filename(fp)
        if es_val is None or policy is None:
            continue

        micro = pd.read_csv(fp)
        stats = compute_tutoring_stats_from_micro(
            micro,
            p0=P0_DEFAULT,
            use_share_cutoff=True,
            cutoff=0.0
        )
        rows.append({
            "es_total": es_val,
            "policy": policy,
            **stats
        })

    micro_stats_df = pd.DataFrame(rows)
    summary_df = pd.read_csv(summary_path)
    enhanced_df = summary_df.merge(
        micro_stats_df,
        on=["es_total", "policy"],
        how="left"
    )
    enhanced_df.to_csv(
        os.path.join(out_dir, "summary_es_sweep_policy_comparison_enhanced.csv"),
        index=False
    )

    vars_ = [
        "swf_top95",
        "mean_h_child",
        "tutoring_participation_rate",
        "mean_tutoring_intensity",
        "gini_income",
        "UM_20_to_80",
    ]
    titles = {
        "swf_top95": "Average social welfare",
        "mean_h_child": "Mean child human capital",
        "tutoring_participation_rate": "Tutoring participation rate",
        "mean_tutoring_intensity": "Mean tutoring intensity",
        "gini_income": "Gini coefficient (income)",
        "UM_20_to_80": "Upward mobility from 20 to 80",
    }
    ylabels = {
        "swf_top95": "",
        "mean_h_child": "",
        "tutoring_participation_rate": "Share",
        "mean_tutoring_intensity": "Share of income",
        "gini_income": "",
        "UM_20_to_80": "Share",
    }
    policy_order = ["baseline", "ban_private", "ban_blackmarket", "tutoring_tax_opt"]

    fig, axes = plt.subplots(2, 3, figsize=(14, 8), dpi=150)
    axes = axes.flatten()
    legend_handles, legend_labels = [], []
    x_all = []

    for i, var in enumerate(vars_):
        ax = axes[i]

        for pol in policy_order:
            sub = enhanced_df[enhanced_df["policy"] == pol].copy()
            if sub.empty or var not in sub.columns:
                continue

            sub = sub.sort_values("es_total")
            x = sub["es_total"].to_numpy(float)
            y = sub[var].to_numpy(float)
            x_all.extend(list(x[np.isfinite(x)]))

            line = plot_smoothed_series(
                ax, x, y, pol,
                label=POLICY_LABELS[pol],
                lowess_frac=lowess_frac
            )

            if i == 0 and line is not None:
                legend_handles.append(line)
                legend_labels.append(POLICY_LABELS[pol])

        ax.set_title(titles[var])
        ax.set_xlabel("Public education spending")
        ax.set_ylabel(ylabels[var])
        add_reference_line(ax, CALIBRATED_ES)

    for ax in axes:
        set_sparse_xticks(ax, x_all, max_labels=6, digits=2)

    finalize_figure_with_bottom_legend(fig, legend_handles, legend_labels)
    savefig_with_draft_copy(
        os.path.join(
            out_dir,
            "policy_effects_by_es_panel_smoothed.png" if smooth else "policy_effects_by_es_panel.png"
        ),
        bbox_inches="tight"
    )
    plt.close()

    vars_4 = [
        "swf_top95",
        "mean_h_child",
        "tutoring_participation_rate",
        "mean_tutoring_intensity",
    ]
    titles_4 = {
        "swf_top95": "Average social welfare",
        "mean_h_child": "Mean child human capital",
        "tutoring_participation_rate": "Tutoring participation rate",
        "mean_tutoring_intensity": "Mean tutoring intensity",
    }
    ylabels_4 = {
        "swf_top95": "",
        "mean_h_child": "",
        "tutoring_participation_rate": "Share",
        "mean_tutoring_intensity": "Share of income",
    }

    fig, axes = plt.subplots(1, 4, figsize=(16, 4.8), dpi=150)
    legend_handles, legend_labels = [], []
    x_all_4 = []

    for i, var in enumerate(vars_4):
        ax = axes[i]

        for pol in policy_order:
            sub = enhanced_df[enhanced_df["policy"] == pol].copy()
            if sub.empty or var not in sub.columns:
                continue

            sub = sub.sort_values("es_total")
            x = sub["es_total"].to_numpy(float)
            y = sub[var].to_numpy(float)
            x_all_4.extend(list(x[np.isfinite(x)]))

            line = plot_smoothed_series(
                ax, x, y, pol,
                label=POLICY_LABELS[pol],
                lowess_frac=lowess_frac
            )

            if i == 0 and line is not None:
                legend_handles.append(line)
                legend_labels.append(POLICY_LABELS[pol])

        ax.set_title(titles_4[var])
        ax.set_xlabel("Public education spending")
        ax.set_ylabel(ylabels_4[var])
        add_reference_line(ax, CALIBRATED_ES)
        ax.set_box_aspect(1)

    for ax in axes:
        set_sparse_xticks(ax, x_all_4, max_labels=6, digits=2)

    finalize_figure_with_bottom_legend(fig, legend_handles, legend_labels)
    savefig_with_draft_copy(
        os.path.join(
            out_dir,
            "policy_effects_by_es_key4_horizontal_smoothed.png"
            if smooth else
            "policy_effects_by_es_key4_horizontal.png"
        ),
        bbox_inches="tight"
    )
    plt.close()

    print(f"[es sweep] saved to {out_dir}")


def plot_omega_robustness_3x2(
    summary_df: pd.DataFrame,
    out_path: str,
    lowess_frac: float = LOWESS_FRAC_UNIFIED,
    x_ref: Optional[float] = OMEGA_STAR
):
    df = summary_df.copy()
    if "omega" not in df.columns or "policy" not in df.columns:
        print("[omega] summary file missing required columns: omega / policy")
        return

    welfare_col = "CEV" if "CEV" in df.columns else ("CEV_pct" if "CEV_pct" in df.columns else "swf_top95")

    vars_ = [
        welfare_col,
        "mean_h_child",
        "tutor_part",
        "tutor_inten",
        "gini_income",
        "UM_20_to_80",
    ]

    titles = {
        "CEV": "Welfare change relative to baseline (CEV)",
        "CEV_pct": "Welfare change relative to baseline (CEV, %)",
        "swf_top95": "Average social welfare",
        "mean_h_child": "Mean child human capital",
        "tutor_part": "Tutoring participation rate",
        "tutor_inten": "Mean tutoring intensity",
        "gini_income": "Gini coefficient (income)",
        "UM_20_to_80": "Upward mobility from 20 to 80",
    }

    ylabels = {
        "CEV": "",
        "CEV_pct": "%",
        "swf_top95": "",
        "mean_h_child": "",
        "tutor_part": "Share",
        "tutor_inten": "Share of income",
        "gini_income": "",
        "UM_20_to_80": "Share",
    }

    xvals_all = np.sort(pd.to_numeric(df["omega"], errors="coerce").dropna().unique())
    policy_order = ["baseline", "ban_private", "ban_blackmarket", "tutoring_tax_opt"]

    fig, axes = plt.subplots(2, 3, figsize=(14, 8), dpi=160)
    axes = axes.flatten()
    legend_handles, legend_labels = [], []

    for i, var in enumerate(vars_):
        ax = axes[i]

        for pol in policy_order:
            sub = df[df["policy"] == pol].copy()
            if sub.empty or var not in sub.columns:
                continue

            collapsed = _collapse_for_plot(sub, x_col="omega", y_col=var)
            if collapsed.empty:
                continue

            x = collapsed["omega"].to_numpy(float)
            y = collapsed[var].to_numpy(float)

            line = plot_smoothed_series(
                ax, x, y, pol,
                label=POLICY_LABELS.get(pol, pol),
                lowess_frac=lowess_frac
            )

            if i == 0 and line is not None:
                legend_handles.append(line)
                legend_labels.append(POLICY_LABELS.get(pol, pol))

        ax.set_title(titles.get(var, var))
        ax.set_xlabel(r"Relative effectiveness effect of tutoring")
        ax.set_ylabel(ylabels.get(var, ""))
        add_reference_line(ax, x_ref)
        set_sparse_xticks(ax, xvals_all, max_labels=6, digits=3)

    finalize_figure_with_bottom_legend(fig, legend_handles, legend_labels)
    savefig_with_draft_copy(out_path, bbox_inches="tight")
    plt.close()


def make_omega_outputs(
    base_dir: str,
    out_dir: Optional[str] = None,
    lowess_frac: float = LOWESS_FRAC_UNIFIED
) -> None:
    summary_path = os.path.join(base_dir, "summary_omega_robustness_newmodel_fixedgrid.csv")
    if not os.path.exists(summary_path):
        print("[omega] summary file not found, skipped.")
        return

    if out_dir is None:
        out_dir = os.path.join(base_dir, "_plots_omega_integrated")
    ensure_dir(out_dir)

    summary_df = pd.read_csv(summary_path)

    plot_omega_robustness_3x2(
        summary_df,
        os.path.join(out_dir, "omega_robustness_panel.png"),
        lowess_frac=lowess_frac,
        x_ref=OMEGA_STAR
    )

    print(f"[omega] saved to {out_dir}")


def plot_b_robustness_3x2(
    summary_df: pd.DataFrame,
    out_path: str,
    lowess_frac: float = LOWESS_FRAC_UNIFIED,
    x_ref: Optional[float] = 0.29626305
):
    df = summary_df.copy()
    if "b_smooth" not in df.columns or "policy" not in df.columns:
        print("[b] summary file missing required columns: b_smooth / policy")
        return

    vars_ = [
        "swf_top95",
        "mean_h_child",
        "tutor_part",
        "tutor_intensity_mean_p_pos",
        "gini_income",
        "UM_20_to_80",
    ]

    titles = {
        "swf_top95": "Average social welfare",
        "mean_h_child": "Mean child human capital",
        "tutor_part": "Tutoring participation rate",
        "tutor_intensity_mean_p_pos": "Mean tutoring intensity",
        "gini_income": "Gini coefficient (income)",
        "UM_20_to_80": "Upward mobility from 20 to 80",
    }

    ylabels = {
        "swf_top95": "",
        "mean_h_child": "",
        "tutor_part": "Share",
        "tutor_intensity_mean_p_pos": "Share of income",
        "gini_income": "",
        "UM_20_to_80": "Share",
    }

    xvals_all = np.sort(pd.to_numeric(df["b_smooth"], errors="coerce").dropna().unique())
    policy_order = ["baseline", "ban_private", "ban_blackmarket", "tutoring_tax_opt"]

    fig, axes = plt.subplots(2, 3, figsize=(14, 8), dpi=160)
    axes = axes.flatten()
    legend_handles, legend_labels = [], []

    for i, var in enumerate(vars_):
        ax = axes[i]

        for pol in policy_order:
            sub = df[df["policy"] == pol].copy()
            if sub.empty or var not in sub.columns:
                continue

            collapsed = _collapse_for_plot(sub, x_col="b_smooth", y_col=var)
            if collapsed.empty:
                continue

            x = collapsed["b_smooth"].to_numpy(float)
            y = collapsed[var].to_numpy(float)

            line = plot_smoothed_series(
                ax, x, y, pol,
                label=POLICY_LABELS.get(pol, pol),
                lowess_frac=lowess_frac
            )

            if i == 0 and line is not None:
                legend_handles.append(line)
                legend_labels.append(POLICY_LABELS.get(pol, pol))

        ax.set_title(titles.get(var, var))
        ax.set_xlabel("Smoothing parameter")
        ax.set_ylabel(ylabels.get(var, ""))
        add_reference_line(ax, x_ref)
        set_sparse_xticks(ax, xvals_all, max_labels=6, digits=3)

    finalize_figure_with_bottom_legend(fig, legend_handles, legend_labels)
    savefig_with_draft_copy(out_path, bbox_inches="tight")
    plt.close()


def make_b_outputs(
    base_dir: str,
    out_dir: Optional[str] = None,
    lowess_frac: float = LOWESS_FRAC_UNIFIED
) -> None:
    summary_path = os.path.join(base_dir, "summary_b_sweep_policy_comparison.csv")
    if not os.path.exists(summary_path):
        print("[b] summary file not found, skipped.")
        return

    if out_dir is None:
        out_dir = os.path.join(base_dir, "_plots_b_integrated")
    ensure_dir(out_dir)

    summary_df = pd.read_csv(summary_path)

    plot_b_robustness_3x2(
        summary_df,
        os.path.join(out_dir, "b_robustness_panel.png"),
        lowess_frac=lowess_frac,
        x_ref=0.29626305
    )

    print(f"[b] saved to {out_dir}")


def parse_qs_from_folder(folder_name: str):
    name = folder_name.replace("\\", "/").split("/")[-1]
    q1_list = re.findall(r"q1_([0-9]+\.[0-9]+)", name)
    q2_list = re.findall(r"q2_([0-9]+\.[0-9]+)", name)

    if not q1_list or not q2_list:
        return None, None

    q1 = float(q1_list[-1])
    q2 = float(q2_list[-1])
    return q1, q2


def list_config_dirs(base_outdir: str):
    dirs = []
    for d in glob.glob(os.path.join(base_outdir, "*")):
        if not os.path.isdir(d):
            continue

        name = os.path.basename(d)
        if name.startswith("_"):
            continue
        if "SUMMARY" in name:
            continue

        dirs.append(d)

    return sorted(dirs)


def summary_metrics_q(df: pd.DataFrame, scenario_name: str) -> dict:
    d_main = filter_income_ge_es(df, es_total=ES_TOTAL_DEFAULT, income_col="income")
    d_welfare = filter_for_welfare(
        df,
        es_total=ES_TOTAL_DEFAULT,
        u_col="U",
        drop_q=DROP_Q_DEFAULT
    )

    return {
        "policy": scenario_name,
        "swf_top95": safe_mean(d_welfare["U"]) if "U" in d_welfare.columns else np.nan,
        "mean_h_child": safe_mean(d_main["h_child"]) if "h_child" in d_main.columns else np.nan,
        "gini_income": gini(d_main["income"]) if "income" in d_main.columns else np.nan,
        "tutor_part": tutor_participation(d_main),
        "tutor_inten": tutor_share_mean(d_main),
        "UM_20_to_80": upward_mobility_20_to_80(d_main) if len(d_main) else np.nan,
    }


def build_q1q2_summary(base_outdir: str) -> pd.DataFrame:
    rows = []
    config_dirs = list_config_dirs(base_outdir)

    print(f"[q1q2] detected config dirs = {len(config_dirs)}")

    for cdir in config_dirs:
        q1v, q2v = parse_qs_from_folder(cdir)
        if q1v is None or q2v is None:
            print(f"[q1q2] skip unparsable folder: {cdir}")
            continue

        cname = os.path.basename(cdir)
        print(f"[q1q2] reading folder: {cname} | q1={q1v:.6f}, q2={q2v:.6f}")

        for scen, fname in SCEN_FILES_Q.items():
            fpath = os.path.join(cdir, fname)
            if not os.path.exists(fpath):
                print(f"[q1q2] missing file: {fpath}")
                continue

            df = pd.read_csv(fpath)
            row = summary_metrics_q(df, scen)
            row["config_dir"] = cname
            row["q1"] = float(q1v)
            row["q2"] = float(q2v)
            rows.append(row)

    out = pd.DataFrame(rows)
    if out.empty:
        return out

    out = out.sort_values(["q1", "q2", "policy"]).reset_index(drop=True)

    print("\n[q1q2] unique q1 values:")
    print(sorted(out["q1"].dropna().unique().tolist()))
    print("[q1q2] unique q2 values:")
    print(sorted(out["q2"].dropna().unique().tolist()))

    return out


def plot_q_robustness_3x2(
    summary: pd.DataFrame,
    x_col: str,
    out_path: str,
    lowess_frac: float = LOWESS_FRAC_UNIFIED,
    x_ref: Optional[float] = None
):
    vars_ = [
        "swf_top95",
        "mean_h_child",
        "tutor_part",
        "tutor_inten",
        "gini_income",
        "UM_20_to_80",
    ]

    titles = {
        "swf_top95": "Average social welfare",
        "mean_h_child": "Mean child human capital",
        "tutor_part": "Tutoring participation rate",
        "tutor_inten": "Mean tutoring intensity",
        "gini_income": "Gini coefficient (income)",
        "UM_20_to_80": "Upward mobility from 20 to 80",
    }

    ylabels = {
        "swf_top95": "",
        "mean_h_child": "",
        "tutor_part": "Share",
        "tutor_inten": "Share of income",
        "gini_income": "",
        "UM_20_to_80": "Share",
    }

    xlabels = {
        "q1": "Selective college threshold q1",
        "q2": "Normal college threshold q2",
    }

    policies = ["baseline", "ban_private", "ban_blackmarket", "tutoring_tax_opt"]

    fig, axes = plt.subplots(2, 3, figsize=(14, 8), dpi=160)
    axes = axes.flatten()

    legend_handles = []
    legend_labels = []

    xvals_all = np.sort(summary[x_col].dropna().unique())

    for i, var in enumerate(vars_):
        ax = axes[i]

        for pol in policies:
            sub = summary[summary["policy"] == pol].copy()
            if sub.empty or var not in sub.columns:
                continue

            collapsed = _collapse_for_plot(sub, x_col=x_col, y_col=var)
            if collapsed.empty:
                continue

            x = collapsed[x_col].to_numpy(float)
            y = collapsed[var].to_numpy(float)

            line = plot_smoothed_series(
                ax, x, y, pol,
                label=POLICY_LABELS.get(pol, pol),
                lowess_frac=lowess_frac
            )

            if i == 0 and line is not None:
                legend_handles.append(line)
                legend_labels.append(POLICY_LABELS.get(pol, pol))

        ax.set_title(titles[var])
        ax.set_xlabel(xlabels.get(x_col, x_col))
        ax.set_ylabel(ylabels[var])
        add_reference_line(ax, x_ref)
        set_robustness_fixed_xticks(ax, x_col)

    finalize_figure_with_bottom_legend(fig, legend_handles, legend_labels)
    savefig_with_draft_copy(out_path, bbox_inches="tight")
    plt.close()


def make_q1q2_outputs(
    base_outdir: str,
    out_dir: str = None,
    lowess_frac: float = LOWESS_FRAC_UNIFIED
):
    if out_dir is None:
        out_dir = os.path.join(base_outdir, "_integrated_outputs")
    ensure_dir(out_dir)

    summary = build_q1q2_summary(base_outdir)
    if summary.empty:
        print("[q1q2] no saved config folders found, skipped.")
        return

    summary.to_csv(
        os.path.join(out_dir, "summary_metrics_trim95_by_config_policy.csv"),
        index=False
    )

    q1_mode = float(summary["q1"].mode().iloc[0])
    q2_mode = float(summary["q2"].mode().iloc[0])

    print(f"[q1q2] q1_mode = {q1_mode:.6f}")
    print(f"[q1q2] q2_mode = {q2_mode:.6f}")

    q1_ref = CALIBRATED_Q1 if CALIBRATED_Q1 is not None else q1_mode
    q2_ref = CALIBRATED_Q2 if CALIBRATED_Q2 is not None else q2_mode

    df_q1 = summary[np.isclose(summary["q2"], q2_mode, atol=1e-10)].copy()
    print(f"[q1q2] rows for q1 plot = {len(df_q1)}")

    if not df_q1.empty:
        print("[q1q2] q1 values used in q1 plot:")
        print(sorted(df_q1["q1"].dropna().unique().tolist()))

        plot_q_robustness_3x2(
            df_q1,
            x_col="q1",
            out_path=os.path.join(out_dir, "q1_robustness_panel.png"),
            lowess_frac=lowess_frac,
            x_ref=q1_ref
        )

    df_q2 = summary[np.isclose(summary["q1"], q1_mode, atol=1e-10)].copy()
    print(f"[q1q2] rows for q2 plot = {len(df_q2)}")

    if not df_q2.empty:
        print("[q1q2] q2 values used in q2 plot:")
        print(sorted(df_q2["q2"].dropna().unique().tolist()))

        plot_q_robustness_3x2(
            df_q2,
            x_col="q2",
            out_path=os.path.join(out_dir, "q2_robustness_panel.png"),
            lowess_frac=lowess_frac,
            x_ref=q2_ref
        )

    print(f"[q1q2] saved to {out_dir}")


def assign_groups(df: pd.DataFrame) -> pd.DataFrame:
    hp = pd.to_numeric(df["hp_parent"], errors="coerce").to_numpy(np.float64)
    q30 = np.nanquantile(hp, 0.3)
    q70 = np.nanquantile(hp, 0.7)

    group = np.zeros(len(df), dtype=int)
    group[hp > q30] = 1
    group[hp > q70] = 2

    out = df.copy()
    out["group"] = group
    out["group_name"] = out["group"].map({
        0: "Bottom 30%",
        1: "Middle 40%",
        2: "Top 30%",
    })
    return out


def top20_probability_by_parent_group(
    df: pd.DataFrame,
    group_col: str = "group_name",
    hc_col: str = "h_child"
):
    out = {g: np.nan for g in GROUP_ORDER}

    if group_col not in df.columns or hc_col not in df.columns or len(df) == 0:
        return out

    work = df[[group_col, hc_col]].copy()
    work[hc_col] = pd.to_numeric(work[hc_col], errors="coerce")
    work = work.loc[work[group_col].notna() & np.isfinite(work[hc_col])].copy()

    if len(work) == 0:
        return out

    cr = percentile_rank(work[hc_col].to_numpy(np.float64))
    work["_child_top20"] = (cr >= 0.8).astype(float)

    for gname in GROUP_ORDER:
        sub = work.loc[work[group_col] == gname]
        if len(sub) > 0:
            out[gname] = float(np.mean(sub["_child_top20"]))

    return out


def compute_group_metrics_for_one_file(
    micro_path: str,
    baseline_group_meanU: dict
) -> pd.DataFrame:
    df = pd.read_csv(micro_path)
    df = assign_groups(df)

    d_main_full = filter_income_ge_es(df, es_total=ES_TOTAL_DEFAULT, income_col="income")
    group_um = top20_probability_by_parent_group(
        d_main_full,
        group_col="group_name",
        hc_col="h_child"
    )

    rows = []
    for gname in GROUP_ORDER:
        sub = df[df["group_name"] == gname].copy()

        d_main = filter_income_ge_es(sub, es_total=ES_TOTAL_DEFAULT, income_col="income")
        d_welfare = filter_for_welfare(
            sub,
            es_total=ES_TOTAL_DEFAULT,
            u_col="U",
            drop_q=DROP_Q_DEFAULT
        )

        meanU = safe_mean(d_welfare["U"]) if "U" in d_welfare.columns and len(d_welfare) else np.nan
        baseU = baseline_group_meanU.get(gname, np.nan)

        row = {
            "group": gname,
            "meanU": meanU,
            "CEV": 100.0 * cev_from_meanU(meanU, baseU, RHO_CRRA_DEFAULT),
            "mean_h_child": safe_mean(d_main["h_child"]) if "h_child" in d_main.columns and len(d_main) else np.nan,
            "tutor_part": tutor_participation(d_main, income_col="income"),
            "UM_20_to_80": group_um.get(gname, np.nan),
        }
        rows.append(row)

    return pd.DataFrame(rows)


def build_baseline_group_meanU(baseline_path: str) -> dict:
    df = pd.read_csv(baseline_path)
    df = assign_groups(df)

    out = {}
    for gname in GROUP_ORDER:
        sub = df[df["group_name"] == gname].copy()
        d_welfare = filter_for_welfare(
            sub,
            es_total=ES_TOTAL_DEFAULT,
            u_col="U",
            drop_q=DROP_Q_DEFAULT
        )
        out[gname] = safe_mean(d_welfare["U"]) if "U" in d_welfare.columns and len(d_welfare) else np.nan
    return out


def parse_agap_from_filename(path: str):
    fname = os.path.basename(path)
    m = re.search(r"micro_phi_3\.5000_agap_([0-9]+\.[0-9]+)\.csv$", fname)
    if m:
        return float(m.group(1))
    return None


def build_agap_group_summary(
    micro_dir: str,
    baseline_path: str
) -> pd.DataFrame:
    baseline_group_meanU = build_baseline_group_meanU(baseline_path)

    files = sorted(glob.glob(os.path.join(micro_dir, "micro_phi_3.5000_agap_*.csv")))
    rows = []

    for fp in files:
        agap = parse_agap_from_filename(fp)
        if agap is None:
            continue

        one = compute_group_metrics_for_one_file(fp, baseline_group_meanU)
        one["a_gap"] = agap
        one["source_file"] = os.path.basename(fp)
        rows.append(one)

    if not rows:
        return pd.DataFrame()

    out = pd.concat(rows, ignore_index=True)
    out = out.sort_values(["group", "a_gap"]).reset_index(drop=True)
    return out


def plot_blackmarket_agap_group_key4_allpoints(
    summary_df: pd.DataFrame,
    out_path: str,
    x_ref: float = 1.0,
    lowess_frac: float = LOWESS_FRAC_UNIFIED
):
    if summary_df.empty:
        print("No group summary data found.")
        return

    fig, axes = plt.subplots(1, 4, figsize=(16, 4.8), dpi=160)
    legend_handles = []
    legend_labels = []

    xvals_all = np.sort(pd.to_numeric(summary_df["a_gap"], errors="coerce").dropna().unique())

    for i, (ycol, panel_title) in enumerate(BM_GROUP_KEY4_PANELS):
        ax = axes[i]

        for gname in GROUP_ORDER:
            sub = summary_df[summary_df["group"] == gname].copy()
            if sub.empty or ycol not in sub.columns:
                continue

            collapsed = _collapse_for_plot(sub, x_col="a_gap", y_col=ycol)
            if collapsed.empty:
                continue

            x = collapsed["a_gap"].to_numpy(float)
            y = collapsed[ycol].to_numpy(float)

            line = plot_group_line(
                ax,
                x,
                y,
                gname,
                label=gname,
                lowess_frac=lowess_frac
            )

            if i == 0 and line is not None:
                legend_handles.append(line)
                legend_labels.append(gname)

        ax.set_title(panel_title)
        ax.set_xlabel("Access gap parameter")
        ax.set_ylabel("")
        add_reference_line(ax, x_ref)
        set_sparse_xticks(ax, xvals_all, max_labels=6, digits=3)
        ax.set_box_aspect(1)

    finalize_figure_with_bottom_legend(fig, legend_handles, legend_labels)
    savefig_with_draft_copy(out_path, bbox_inches="tight")
    plt.close()


def _sigmoid(x):
    x = np.asarray(x, dtype=np.float64)
    return 1.0 / (1.0 + np.exp(-x))


def _admission_probs_from_kappa(kappa, q1, q2, b):
    kappa = np.asarray(kappa, dtype=np.float64)
    s1 = _sigmoid((kappa - q1) / b)
    s2 = _sigmoid((kappa - q2) / b)

    pi2 = s2
    pi1 = np.maximum(s1 - s2, 0.0)
    pi0 = np.maximum(1.0 - s1, 0.0)

    total = pi0 + pi1 + pi2
    total = np.where(total <= 0, 1.0, total)

    pi0 = pi0 / total
    pi1 = pi1 / total
    pi2 = pi2 / total
    return pi0, pi1, pi2


def _percentile_rank_01(x):
    x = np.asarray(x, dtype=np.float64)
    order = np.argsort(x, kind="mergesort")
    rank = np.empty_like(order, dtype=np.int64)
    rank[order] = np.arange(len(x), dtype=np.int64)
    return (rank + 1) / len(x)


def plot_admission_curve_vs_kappa(
    out_path: str,
    q1: float = 0.5,
    q2: float = 0.9,
    b: float = 0.29626305,
    b_alt: float = 0.1
) -> None:

    kappa_grid = np.linspace(0.0, 1.0, 1000)


    pi0_alt, pi1_alt, pi2_alt = _admission_probs_from_kappa(
        kappa_grid, q1=q1, q2=q2, b=b_alt
    )


    pi0_base, pi1_base, pi2_base = _admission_probs_from_kappa(
        kappa_grid, q1=q1, q2=q2, b=b
    )

    fig, axes = plt.subplots(1, 2, figsize=(12.4, 4.6), sharey=True)

    panel_specs = [
        (axes[0], pi0_alt,  pi1_alt,  pi2_alt,  b_alt),
        (axes[1], pi0_base, pi1_base, pi2_base, b),
    ]

    for ax, pi0, pi1, pi2, b_now in panel_specs:
        ax.plot(
            kappa_grid, 100.0 * pi0,
            label="No College",
            color="black",
            linestyle=":"
        )
        ax.plot(
            kappa_grid, 100.0 * pi1,
            label="Non-selective College",
            color="black",
            linestyle="-"
        )
        ax.plot(
            kappa_grid, 100.0 * pi2,
            label="Selective College",
            color="black",
            linestyle="--"
        )

        ax.set_xlabel(r"Percentile rank in exam-relevant human capital, $\kappa$")
        ax.set_xlim(0.0, 1.0)
        ax.set_ylim(0.0, 100.0)
        ax.set_title(rf"$b={b_now:.3f}$")

    axes[0].set_ylabel("Admission probability (%)")
    axes[1].legend(frameon=False)

    plt.tight_layout()
    fig.subplots_adjust(wspace=0.08)
    savefig_with_draft_copy(out_path, bbox_inches="tight")
    plt.close()


def plot_realized_admission_vs_log_hexam(
    baseline_df: pd.DataFrame,
    out_path: str,
    n_quantile_bins: int = 30
) -> None:

    required_cols = {"h_exam_child", "j_child"}
    if not required_cols.issubset(baseline_df.columns):
        print("[realized admission plot] required columns missing, skipped.")
        return

    work = baseline_df[["h_exam_child", "j_child"]].copy()
    work["h_exam_child"] = pd.to_numeric(work["h_exam_child"], errors="coerce")
    work["j_child"] = pd.to_numeric(work["j_child"], errors="coerce")
    work = work.dropna()

    work = work.loc[(work["h_exam_child"] > 0) & (work["j_child"].isin([0, 1, 2]))].copy()
    if work.empty:
        print("[realized admission plot] no valid observations, skipped.")
        return

    work["log_hexam"] = np.log(work["h_exam_child"])
    work["is_j0"] = (work["j_child"] == 0).astype(float)
    work["is_j1"] = (work["j_child"] == 1).astype(float)
    work["is_j2"] = (work["j_child"] == 2).astype(float)


    try:
        work["bin"] = pd.qcut(work["log_hexam"], q=n_quantile_bins, duplicates="drop")
    except ValueError:
        print("[realized admission plot] qcut failed, skipped.")
        return

    df_bin = (
        work.groupby("bin", observed=True)
        .agg(
            log_hexam=("log_hexam", "mean"),
            j0_share=("is_j0", "mean"),
            j1_share=("is_j1", "mean"),
            j2_share=("is_j2", "mean"),
            n=("j_child", "size"),
        )
        .dropna()
        .sort_values("log_hexam")
        .reset_index(drop=True)
    )

    if df_bin.empty:
        print("[realized admission plot] binned data empty, skipped.")
        return

    plt.figure(figsize=(6.2, 4.6))

    plt.plot(
        df_bin["log_hexam"], 100.0 * df_bin["j0_share"],
        label="No College",
        color="black", linestyle=":", linewidth=2.0
    )
    plt.plot(
        df_bin["log_hexam"], 100.0 * df_bin["j1_share"],
        label="Normal College",
        color="black", linestyle="-", linewidth=2.0
    )
    plt.plot(
        df_bin["log_hexam"], 100.0 * df_bin["j2_share"],
        label="Elite College",
        color="black", linestyle="--", linewidth=2.0
    )

    plt.xlabel(r"$\log(h^{exam})$")
    plt.ylabel("Realized admission rate (%)")
    plt.ylim(0.0, 100.0)
    plt.legend(frameon=False)
    plt.tight_layout()

    savefig_with_draft_copy(out_path, bbox_inches="tight")
    plt.close()


def plot_admission_curve_vs_log_hexam(
    baseline_df: pd.DataFrame,
    out_path: str,
    q1: float = 0.5,
    q2: float = 0.9,
    b: float = 0.29626305,
    n_bins: int = 120
) -> None:
    if "h_exam_child" not in baseline_df.columns:
        print("[admission plot] h_exam_child not found in baseline_df, skipped.")
        return

    hexam = pd.to_numeric(baseline_df["h_exam_child"], errors="coerce").to_numpy(np.float64)
    hexam = hexam[np.isfinite(hexam) & (hexam > 0)]

    if hexam.size == 0:
        print("[admission plot] no valid h_exam_child observations, skipped.")
        return

    log_hexam = np.log(hexam)
    kappa = _percentile_rank_01(hexam)
    _, pi1, pi2 = _admission_probs_from_kappa(kappa, q1=q1, q2=q2, b=b)

    df_plot = pd.DataFrame({
        "log_hexam": log_hexam,
        "pi1": 100.0 * pi1,
        "pi2": 100.0 * pi2,
    }).sort_values("log_hexam")

    df_plot["bin"] = pd.cut(df_plot["log_hexam"], bins=n_bins, duplicates="drop")

    df_bin = (
        df_plot.groupby("bin", observed=True)
        .agg(
            log_hexam=("log_hexam", "mean"),
            pi1=("pi1", "mean"),
            pi2=("pi2", "mean"),
        )
        .dropna()
        .sort_values("log_hexam")
        .reset_index(drop=True)
    )

    plt.figure(figsize=(6.2, 4.6))
    plt.plot(
        df_plot["log_hexam"], df_plot["pi1"],
        color="black", linestyle="-", linewidth=0.8, alpha=0.10
    )
    plt.plot(
        df_plot["log_hexam"], df_plot["pi2"],
        color="black", linestyle="--", linewidth=0.8, alpha=0.10
    )
    plt.plot(
        df_bin["log_hexam"], df_bin["pi1"],
        label="Normal College", color="black", linestyle="-", linewidth=2.0
    )
    plt.plot(
        df_bin["log_hexam"], df_bin["pi2"],
        label="Elite College", color="black", linestyle="--", linewidth=2.0
    )
    plt.xlabel(r"$\log(h^{exam})$")
    plt.ylabel("Admission probability (%)")
    plt.ylim(0.0, 100.0)
    plt.legend(frameon=False)
    plt.tight_layout()
    savefig_with_draft_copy(out_path, bbox_inches="tight")
    plt.close()


def make_admission_mechanism_outputs(
    model_solution_dir: str,
    out_dir: Optional[str] = None,
    q1: float = 0.5,
    q2: float = 0.9,
    b: float = 0.29626305
) -> None:
    if out_dir is None:
        out_dir = os.path.join(model_solution_dir, "_plots_integrated")
    ensure_dir(out_dir)

    baseline_path = os.path.join(model_solution_dir, "results_baseline.csv")
    if not os.path.exists(baseline_path):
        print("[admission mechanism] baseline file not found, skipped.")
        return

    baseline_df = pd.read_csv(baseline_path)

    plot_admission_curve_vs_kappa(
        out_path=os.path.join(out_dir, "admission_probability_vs_kappa.png"),
        q1=q1, q2=q2, b=b
    )

    plot_admission_curve_vs_log_hexam(
        baseline_df=baseline_df,
        out_path=os.path.join(out_dir, "admission_probability_vs_log_hexam.png"),
        q1=q1, q2=q2, b=b
    )

    plot_realized_admission_vs_log_hexam(
        baseline_df=baseline_df,
        out_path=os.path.join(out_dir, "realized_admission_vs_log_hexam.png")
    )

    print(f"[admission mechanism] saved to {out_dir}")


@dataclass
class Paths:
    model_solution_dir: str = os.path.join(PROJECT_ROOT, 'Model solution')
    bm_summary_csv: str = os.path.join(PROJECT_ROOT, 'Robustness test', 'summary', 'bm_results_1d_seedavg_mobavg.csv')
    es_base_dir: str = os.path.join(PROJECT_ROOT, 'Robustness test', 'es_sweep_policy_comparison')
    omega_base_dir: str = os.path.join(PROJECT_ROOT, 'Robustness test', 'robust_omega_newmodel_fixedgrid')
    b_base_dir: str = os.path.join(PROJECT_ROOT, 'Robustness test', 'b_sweep_policy_comparison')
    q1q2_base_dir: str = os.path.join(PROJECT_ROOT, 'Robustness test', 'q1q2_robustness_new')
    output_root: str = os.path.join(PROJECT_ROOT, 'Figure system integrated')


def run_all(paths: Paths) -> None:
    ensure_dir(paths.output_root)

    make_policy_comparison_outputs(
        paths.model_solution_dir,
        os.path.join(paths.output_root, "01_policy_comparison")
    )

    if os.path.exists(paths.bm_summary_csv):
        bm_out_dir = os.path.join(paths.output_root, "02_black_market")
        plot_black_market_from_summary(
            paths.bm_summary_csv,
            bm_out_dir,
            lowess_frac=LOWESS_FRAC_UNIFIED
        )

    make_es_outputs(
        paths.es_base_dir,
        os.path.join(paths.output_root, "03_es_sweep"),
        smooth=True,
        lowess_frac=LOWESS_FRAC_UNIFIED
    )

    make_omega_outputs(
        paths.omega_base_dir,
        os.path.join(paths.output_root, "04_omega"),
        lowess_frac=LOWESS_FRAC_UNIFIED
    )

    make_b_outputs(
        paths.b_base_dir,
        os.path.join(paths.output_root, "05_b"),
        lowess_frac=LOWESS_FRAC_UNIFIED
    )

    make_q1q2_outputs(
        paths.q1q2_base_dir,
        os.path.join(paths.output_root, "06_q1q2"),
        lowess_frac=LOWESS_FRAC_UNIFIED
    )

    make_admission_mechanism_outputs(
        paths.model_solution_dir,
        os.path.join(paths.output_root, "07_admission_mechanism"),
        q1=0.5,
        q2=0.9,
        b=0.29626305
    )

    print("\nAll integrated plotting outputs finished.")


if __name__ == "__main__":

    run_all(Paths())


    micro_dir = os.path.join(PROJECT_ROOT, 'Robustness test', 'summary')
    baseline_path = os.path.join(PROJECT_ROOT, 'Model solution', 'results_baseline.csv')

    out_dir = os.path.join(PROJECT_ROOT, 'Figure system integrated', '05_blackmarket')
    ensure_dir(out_dir)

    summary_df = build_agap_group_summary(
        micro_dir=micro_dir,
        baseline_path=baseline_path
    )

    if summary_df.empty:
        raise FileNotFoundError(
            "No saved micro files found. "
            "Please set SAVE_MICRODATA = True in Black market test.py and rerun the a_gap sweep first."
        )

    summary_df.to_csv(
        os.path.join(out_dir, "bm_agap_group_summary_allpoints.csv"),
        index=False
    )

    plot_blackmarket_agap_group_key4_allpoints(
        summary_df=summary_df,
        out_path=os.path.join(out_dir, "bm_agap_group_key4_horizontal_allpoints.png"),
        x_ref=1.0,
        lowess_frac=LOWESS_FRAC_UNIFIED
    )

    print(f"[black market group all-points] saved to {out_dir}")


cfps_trend = pd.DataFrame({
    "year": [
        2014,
        2016,
        2018,
        2020,
        2022,
    ],
    "tutor_part_rate": [
        0.286,
        0.265,
        0.550,
        0.678,
        0.375,
    ],
    "tutor_intensity": [
        0.113,
        0.125,
        0.0901,
        0.0350,
        0.0541,
    ],
    "N": [
        3103,
        2865,
        2986,
        2461,
        2454,
    ],
})


out_dir = os.path.join(
    Paths().output_root,
    "09_descriptive_evidence"
)

ensure_dir(out_dir)


fig, axes = plt.subplots(
    1,
    2,
    figsize=(10.8, 4.6),
    dpi=160
)


ax = axes[0]

ax.plot(
    cfps_trend["year"],
    cfps_trend["tutor_part_rate"],
    color="black",
    linestyle="-",
    linewidth=SMOOTH_LINE_WIDTH,
    marker="o",
    markersize=5,
    markeredgewidth=1.0
)

ax.set_title(
    "Tutoring participation rate"
)

ax.set_xlabel(
    "Year"
)

ax.set_ylabel(
    "Share"
)

ax.set_xticks(
    cfps_trend["year"]
)

ax.set_ylim(
    0.0,
    max(0.75, cfps_trend["tutor_part_rate"].max() * 1.10)
)

ax.set_box_aspect(1)


ax = axes[1]

ax.plot(
    cfps_trend["year"],
    cfps_trend["tutor_intensity"],
    color="black",
    linestyle="-",
    linewidth=SMOOTH_LINE_WIDTH,
    marker="o",
    markersize=5,
    markeredgewidth=1.0
)

ax.set_title(
    "Conditional tutoring intensity"
)

ax.set_xlabel(
    "Year"
)

ax.set_ylabel(
    "Share of household income"
)

ax.set_xticks(
    cfps_trend["year"]
)

ax.set_ylim(
    0.0,
    max(0.14, cfps_trend["tutor_intensity"].max() * 1.10)
)

ax.set_box_aspect(1)


plt.tight_layout()

out_path = os.path.join(
    out_dir,
    "cfps_tutoring_trends_2014_2022.png"
)

savefig_with_draft_copy(
    out_path,
    bbox_inches="tight"
)

plt.close()

print(
    f"[CFPS descriptive evidence] saved to {out_dir}"
)


THETA_STAR = 0.189
SIGMA_STAR = 0.6534557


def plot_theta_sigma_robustness_3x2(
    summary_df: pd.DataFrame,
    x_col: str,
    x_label: str,
    x_ref: float,
    out_path: str,
):


    df = summary_df.copy()


    if x_col not in df.columns:
        print(
            f"[theta/sigma robustness] missing x column: {x_col}"
        )
        return

    if "policy" not in df.columns:
        print(
            "[theta/sigma robustness] missing policy column."
        )
        return


    vars_ = [
        "CEV",
        "mean_h_child",
        "tutor_part",
        "tutor_inten",
        "gini_income",
        "UM_20_to_80",
    ]

    titles = {
        "CEV":
            "Welfare change relative to baseline (CEV)",

        "mean_h_child":
            "Mean child human capital",

        "tutor_part":
            "Tutoring participation rate",

        "tutor_inten":
            "Mean tutoring intensity",

        "gini_income":
            "Gini coefficient (income)",

        "UM_20_to_80":
            "Upward mobility from 20 to 80",
    }

    ylabels = {
        "CEV": "%",
        "mean_h_child": "",
        "tutor_part": "Share",
        "tutor_inten": "Share of income",
        "gini_income": "",
        "UM_20_to_80": "Share",
    }

    policy_order = [
        "baseline",
        "ban_private",
        "ban_blackmarket",
        "tutoring_tax_opt",
    ]


    xvals_all = np.sort(
        pd.to_numeric(
            df[x_col],
            errors="coerce"
        )
        .dropna()
        .unique()
    )


    fig, axes = plt.subplots(
        2,
        3,
        figsize=(14, 8),
        dpi=160
    )

    axes = axes.flatten()

    legend_handles = []
    legend_labels = []


    for i, var in enumerate(vars_):

        ax = axes[i]

        if var not in df.columns:
            ax.set_visible(False)
            continue

        for pol in policy_order:

            sub = df[
                df["policy"] == pol
            ].copy()

            if sub.empty:
                continue

            collapsed = _collapse_for_plot(
                sub,
                x_col=x_col,
                y_col=var
            )

            if collapsed.empty:
                continue

            x = collapsed[
                x_col
            ].to_numpy(float)

            y = collapsed[
                var
            ].to_numpy(float)


            order = np.argsort(x)

            x = x[order]
            y = y[order]


            if (
                pol == "ban_private"
                and var in (
                    "tutor_part",
                    "tutor_inten",
                )
            ):
                continue

            style = STYLE_MAP[
                pol
            ]


            line, = ax.plot(
                x,
                y,

                color="black",
                linestyle=style["linestyle"],

                linewidth=1.8,

                label=POLICY_LABELS.get(
                    pol,
                    pol
                ),

                zorder=3
            )

            if (
                i == 0
                and line is not None
            ):

                legend_handles.append(
                    line
                )

                legend_labels.append(
                    POLICY_LABELS.get(
                        pol,
                        pol
                    )
                )


        if var == "CEV":

            ax.axhline(
                y=0.0,
                color="black",
                linestyle="-",
                linewidth=0.8,
                alpha=0.45,
                zorder=0
            )


        ax.set_title(
            titles[var]
        )

        ax.set_xlabel(
            x_label
        )

        ax.set_ylabel(
            ylabels[var]
        )


        add_reference_line(
            ax,
            x_ref
        )

        set_robustness_fixed_xticks(ax, x_col)


    finalize_figure_with_bottom_legend(
        fig,
        legend_handles,
        legend_labels
    )

    savefig_with_draft_copy(
        out_path,
        bbox_inches="tight"
    )

    plt.close()


def make_theta_sigma_outputs(
    base_dir: str,
    out_dir: Optional[str] = None,
) -> None:

    if out_dir is None:
        out_dir = os.path.join(
            base_dir,
            "_plots_integrated"
        )

    ensure_dir(out_dir)

    theta_summary_path = os.path.join(
        base_dir,
        "summary_theta_robustness.csv"
    )

    sigma_summary_path = os.path.join(
        base_dir,
        "summary_sigma_robustness.csv"
    )


    if os.path.exists(theta_summary_path):

        theta_df = pd.read_csv(theta_summary_path)

        plot_theta_sigma_robustness_3x2(
            summary_df=theta_df,
            x_col="theta_inh",
            x_label=r"Inheritance persistence parameter $\theta$",
            x_ref=THETA_STAR,
            out_path=os.path.join(
                out_dir,
                "theta_robustness_panel.png"
            )
        )

        print("[theta robustness] figure created.")

    else:
        print("[theta robustness] summary file not found:")
        print(theta_summary_path)


    if os.path.exists(sigma_summary_path):

        sigma_df = pd.read_csv(sigma_summary_path)

        plot_theta_sigma_robustness_3x2(
            summary_df=sigma_df,
            x_col="sigma_inh",
            x_label=r"Inheritance shock scale $\sigma$",
            x_ref=SIGMA_STAR,
            out_path=os.path.join(
                out_dir,
                "sigma_robustness_panel.png"
            )
        )

        print("[sigma robustness] figure created.")

    else:
        print("[sigma robustness] summary file not found:")
        print(sigma_summary_path)

    print(
        f"[theta / sigma robustness] saved to {out_dir}"
    )


theta_sigma_base_dir = (
    os.path.join(PROJECT_ROOT, 'Robustness test', 'theta_sigma_robustness')
)

theta_sigma_out_dir = os.path.join(
    Paths().output_root,
    "10_theta_sigma"
)

make_theta_sigma_outputs(
    base_dir=theta_sigma_base_dir,
    out_dir=theta_sigma_out_dir
)
