
import os
from dataclasses import dataclass
from typing import Dict, List

import numpy as np
import pandas as pd

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.environ.get("PRIVATE_TUTORING_ROOT", SCRIPT_DIR)

P0_DEFAULT = 0.8726899
W_DEFAULT = 1.0
RHO_CRRA_DEFAULT = 2.38847978
DROP_Q_DEFAULT = 0.01
ES_TOTAL_DEFAULT = 0.1826
OMEGA_ATOL = 5e-6

CALIBRATED_OMEGA_VALUE = 0.30816

POLICY_ORDER = ["baseline", "ban_private", "ban_blackmarket", "tutoring_tax_opt"]
POLICY_LABELS = {
    "baseline": "Baseline",
    "ban": "Ban",
    "ban_private": "Ban",
    "black_market": "Ban + Black market",
    "ban_blackmarket": "Ban + Black market",
    "tut_tax": "Tutoring tax",
    "tut_tax_opt": "Tutoring tax",
    "tutoring_tax_opt": "Tutoring tax",
}

GROUP_ORDER = ["Bottom 30%", "Middle 40%", "Top 30%"]

VAR_ORDER = ["CEV", "mean_h_child", "tutor_part", "tutor_inten", "gini_income", "UM_20_to_80"]
VAR_LABELS = {
    "CEV": "CEV",
    "mean_h_child": "Mean child human capital",
    "tutor_part": "Tutoring participation rate",
    "tutor_inten": "Mean tutoring intensity",
    "gini_income": "Gini coefficient (income)",
    "UM_20_to_80": "Upward mobility from 20 to 80",
}

def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)

def fmt(x, digits: int = 3) -> str:
    return "" if x is None or not np.isfinite(x) else f"{float(x):.{digits}f}"

def latex_row(cells: List[str]) -> str:
    return " & ".join(cells) + r" \\"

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

def upward_mobility_20_to_80(
    df: pd.DataFrame,
    hp_col: str = "hp_parent",
    hc_col: str = "h_child"
) -> float:
    if hp_col not in df.columns or hc_col not in df.columns or len(df) == 0:
        return np.nan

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

def top20_probability_by_parent_group(
    df: pd.DataFrame,
    group_col: str = "group_name",
    hc_col: str = "h_child"
) -> Dict[str, float]:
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

def infer_income_array(df: pd.DataFrame, w: float = W_DEFAULT) -> np.ndarray:
    if "income" in df.columns:
        y = pd.to_numeric(df["income"], errors="coerce").to_numpy(np.float64)
    elif "hp_parent" in df.columns:
        y = w * pd.to_numeric(df["hp_parent"], errors="coerce").to_numpy(np.float64)
    else:
        y = np.full(len(df), np.nan)
    return y

def tutoring_out_of_pocket(df: pd.DataFrame, p0_default: float = P0_DEFAULT) -> np.ndarray:
    n = len(df)

    if {"tutor_cost_linear_base", "bm_wedge", "tut_tax_i"}.intersection(df.columns):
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

    if "p" in df.columns:
        p = pd.to_numeric(df["p"], errors="coerce").to_numpy(np.float64)
        return (1.0 + float(p0_default)) * p

    return np.full(n, np.nan)

def tutor_share_array(df: pd.DataFrame) -> np.ndarray:
    y = infer_income_array(df, w=W_DEFAULT)
    tut = tutoring_out_of_pocket(df, p0_default=P0_DEFAULT)
    return tut / (y + 1e-12)

def tutor_participation(df: pd.DataFrame, cutoff_share: float = 0.0) -> float:
    share = tutor_share_array(df)
    y = infer_income_array(df, w=W_DEFAULT)
    mask = np.isfinite(share) & np.isfinite(y) & (y > 0)
    if mask.sum() == 0:
        return np.nan
    return float(np.mean(share[mask] > cutoff_share))

def tutor_intensity_mean(df: pd.DataFrame, trim_pct: float = 0.01) -> float:
    share = tutor_share_array(df)
    y = infer_income_array(df, w=W_DEFAULT)

    share = share[np.isfinite(share) & np.isfinite(y) & (y > 0)]
    if share.size == 0:
        return np.nan

    if trim_pct and share.size >= 50:
        lo, hi = np.quantile(share, [trim_pct, 1 - trim_pct])
        share = share[(share >= lo) & (share <= hi)]

    return float(np.mean(share)) if share.size else np.nan

def filter_income_ge_es(
    df: pd.DataFrame,
    es_total: float = ES_TOTAL_DEFAULT
) -> pd.DataFrame:
    y = infer_income_array(df, w=W_DEFAULT)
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

def compute_core_metrics(df: pd.DataFrame) -> Dict[str, float]:
    d_main = filter_income_ge_es(df, es_total=ES_TOTAL_DEFAULT)
    d_welfare = filter_for_welfare(
        df,
        es_total=ES_TOTAL_DEFAULT,
        u_col="U",
        drop_q=DROP_Q_DEFAULT
    )

    income_for_gini = (
        pd.to_numeric(d_main["income"], errors="coerce").to_numpy(np.float64)
        if "income" in d_main.columns
        else infer_income_array(d_main, w=W_DEFAULT)
    )

    out = {
        "meanU": safe_mean(d_welfare["U"]) if "U" in d_welfare.columns and len(d_welfare) else np.nan,
        "mean_h_child": safe_mean(d_main["h_child"]) if "h_child" in d_main.columns and len(d_main) else np.nan,
        "tutor_part": tutor_participation(d_main),
        "tutor_inten": tutor_intensity_mean(d_main),
        "gini_income": gini(income_for_gini),
        "UM_20_to_80": upward_mobility_20_to_80(d_main) if len(d_main) else np.nan,
        "N_total": int(len(df)),
        "N_income_ge_es": int(len(d_main)),
        "N_welfare_used": int(len(d_welfare)),
    }
    return out

def compute_policy_metrics_from_files(file_map: Dict[str, str]) -> Dict[str, Dict[str, float]]:
    out = {}
    for pol, path in file_map.items():
        if os.path.exists(path):
            df = pd.read_csv(path)
            out[pol] = compute_core_metrics(df)
    return out

def compute_group_metrics_from_files(file_map: Dict[str, str]) -> Dict[str, Dict[str, Dict[str, float]]]:
    out = {}

    for pol, path in file_map.items():
        if not os.path.exists(path):
            continue

        df = pd.read_csv(path)
        df = assign_groups(df)

        d_main_full = filter_income_ge_es(df, es_total=ES_TOTAL_DEFAULT)
        group_um = top20_probability_by_parent_group(
            d_main_full,
            group_col="group_name",
            hc_col="h_child"
        )

        pol_dict = {}
        for gname in GROUP_ORDER:
            sub = df[df["group_name"] == gname].copy()
            md = compute_core_metrics(sub)
            md["UM_20_to_80"] = group_um.get(gname, np.nan)
            pol_dict[gname] = md

        out[pol] = pol_dict

    return out

def add_cev_to_policy_metrics(metrics_by_policy: Dict[str, Dict[str, float]]) -> Dict[str, Dict[str, float]]:
    if "baseline" not in metrics_by_policy:
        return metrics_by_policy

    base_meanU = metrics_by_policy["baseline"]["meanU"]

    out = {}
    for pol, mdict in metrics_by_policy.items():
        md = dict(mdict)
        if pol == "baseline":
            md["CEV"] = 0.0
        else:
            md["CEV"] = 100.0 * cev_from_meanU(md["meanU"], base_meanU, RHO_CRRA_DEFAULT)
        out[pol] = md
    return out

def add_cev_to_group_metrics(
    metrics_by_policy_group: Dict[str, Dict[str, Dict[str, float]]]
) -> Dict[str, Dict[str, Dict[str, float]]]:
    if "baseline" not in metrics_by_policy_group:
        return metrics_by_policy_group

    out = {}
    for pol, gdict in metrics_by_policy_group.items():
        out[pol] = {}
        for gname, mdict in gdict.items():
            md = dict(mdict)
            base_meanU = metrics_by_policy_group["baseline"][gname]["meanU"]
            if pol == "baseline":
                md["CEV"] = 0.0
            else:
                md["CEV"] = 100.0 * cev_from_meanU(md["meanU"], base_meanU, RHO_CRRA_DEFAULT)
            out[pol][gname] = md
    return out

def write_overall_policy_table(
    metrics_by_policy: Dict[str, Dict[str, float]],
    out_path: str,
    caption: str,
    label: str,
    value_digits: int = 3
) -> None:
    present_policies = [p for p in POLICY_ORDER if p in metrics_by_policy]

    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\setlength{\tabcolsep}{6pt}",
        r"\renewcommand{\arraystretch}{1.15}",
        rf"\caption{{{caption}}}",
        rf"\label{{{label}}}",
        r"\begin{tabular}{l" + "c" * len(present_policies) + r"}",
        r"\toprule",
        latex_row(["Variable"] + [POLICY_LABELS[p] for p in present_policies]),
        r"\midrule",
    ]

    for var in VAR_ORDER:
        row = [VAR_LABELS[var]]
        for pol in present_policies:
            row.append(fmt(metrics_by_policy[pol].get(var, np.nan), value_digits))
        lines.append(latex_row(row))

    lines += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def write_crossgroup_table(
    metrics_by_policy_group: Dict[str, Dict[str, Dict[str, float]]],
    out_path: str,
    caption: str,
    label: str,
    value_digits: int = 3
) -> None:
    present_policies = [p for p in POLICY_ORDER if p in metrics_by_policy_group]

    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\setlength{\tabcolsep}{6pt}",
        r"\renewcommand{\arraystretch}{1.15}",
        rf"\caption{{{caption}}}",
        rf"\label{{{label}}}",
        r"\begin{tabular}{lccc}",
        r"\toprule",
        latex_row(["Policy", "Bottom 30\\%", "Middle 40\\%", "Top 30\\%"]),
        r"\midrule",
    ]

    for var in VAR_ORDER:
        lines += [
            r"\addlinespace",
            r"\multicolumn{4}{l}{\textit{" + VAR_LABELS[var] + r"}}\\",
            r"\addlinespace",
        ]
        for pol in present_policies:
            row = [POLICY_LABELS[pol]]
            for gname in GROUP_ORDER:
                row.append(fmt(metrics_by_policy_group[pol][gname].get(var, np.nan), value_digits))
            lines.append(latex_row(row))

    lines += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def write_omega_crossgroup_table_with_calibrated_column(
    metrics_omega0: Dict[str, Dict[str, Dict[str, float]]],
    metrics_calibrated: Dict[str, Dict[str, Dict[str, float]]],
    metrics_omega1: Dict[str, Dict[str, Dict[str, float]]],
    out_path: str,
    caption: str,
    label: str,
    value_digits: int = 3
) -> None:
    present_policies = [
        p for p in POLICY_ORDER
        if (p in metrics_omega0) and (p in metrics_calibrated) and (p in metrics_omega1)
    ]

    ncols = 1 + 3 * len(GROUP_ORDER)

    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\setlength{\tabcolsep}{4.5pt}",
        r"\renewcommand{\arraystretch}{1.15}",
        rf"\caption{{{caption}}}",
        rf"\label{{{label}}}",
        r"\begin{tabular}{lccccccccc}",
        r"\toprule",
        latex_row([
            "Policy",
            r"\multicolumn{3}{c}{Bottom 30\%}",
            r"\multicolumn{3}{c}{Middle 40\%}",
            r"\multicolumn{3}{c}{Top 30\%}",
        ]),
        r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}\cmidrule(lr){8-10}",
        latex_row([
            "",
            r"$\omega=0$",
            rf"$\omega={CALIBRATED_OMEGA_VALUE}$",
            r"$\omega=1$",
            r"$\omega=0$",
            rf"$\omega={CALIBRATED_OMEGA_VALUE}$",
            r"$\omega=1$",
            r"$\omega=0$",
            rf"$\omega={CALIBRATED_OMEGA_VALUE}$",
            r"$\omega=1$",
        ]),
        r"\midrule",
    ]

    for var in VAR_ORDER:
        lines += [
            r"\addlinespace",
            r"\multicolumn{" + f"{ncols}" + r"}{l}{\textit{" + VAR_LABELS[var] + r"}}\\",
            r"\addlinespace",
        ]
        for pol in present_policies:
            row = [POLICY_LABELS[pol]]
            for gname in GROUP_ORDER:
                row.append(fmt(metrics_omega0[pol][gname].get(var, np.nan), value_digits))
                row.append(fmt(metrics_calibrated[pol][gname].get(var, np.nan), value_digits))
                row.append(fmt(metrics_omega1[pol][gname].get(var, np.nan), value_digits))
            lines.append(latex_row(row))

    lines += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def write_master_tex_document(
    out_path: str,
    calibrated_overall_rel: str,
    calibrated_group_rel: str,
    omega0_rel: str,
    omega1_rel: str
) -> None:
    lines = [
        r"\documentclass[11pt]{article}",
        r"\usepackage[margin=1in]{geometry}",
        r"\usepackage{booktabs}",
        r"\usepackage{float}",
        r"\usepackage{caption}",
        r"\begin{document}",
        r"\section*{Tables}",
        r"\input{" + calibrated_overall_rel.replace("\\", "/") + r"}",
        r"\input{" + calibrated_group_rel.replace("\\", "/") + r"}",
        r"\input{" + omega0_rel.replace("\\", "/") + r"}",
        r"\input{" + omega1_rel.replace("\\", "/") + r"}",
        r"\end{document}",
    ]
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

@dataclass
class Paths:
    model_solution_dir: str = os.path.join(PROJECT_ROOT, "Model solution")
    omega_base_dir: str = os.path.join(PROJECT_ROOT, "Robustness test", "robust_omega_newmodel_fixedgrid")
    output_root: str = os.path.join(PROJECT_ROOT, "Figure system integrated")

def calibrated_policy_file_map(paths: Paths) -> Dict[str, str]:
    return {
        "baseline": os.path.join(paths.model_solution_dir, "results_baseline.csv"),
        "ban_private": os.path.join(paths.model_solution_dir, "results_ban.csv"),
        "ban_blackmarket": os.path.join(paths.model_solution_dir, "results_bm.csv"),
        "tutoring_tax_opt": os.path.join(paths.model_solution_dir, "results_tut_tax_opt.csv"),
    }

def omega_policy_file_map(paths: Paths, omega_tag: str) -> Dict[str, str]:
    return {
        "baseline": os.path.join(paths.omega_base_dir, f"results_baseline_omega_{omega_tag}.csv"),
        "ban_private": os.path.join(paths.omega_base_dir, f"results_ban_private_omega_{omega_tag}.csv"),
        "ban_blackmarket": os.path.join(paths.omega_base_dir, f"results_ban_blackmarket_omega_{omega_tag}.csv"),
        "tutoring_tax_opt": os.path.join(paths.omega_base_dir, f"results_tutoring_tax_opt_omega_{omega_tag}.csv"),
    }

def make_calibrated_tables(paths: Paths) -> Dict[str, str]:
    out_dir = os.path.join(paths.output_root, "01_policy_comparison")
    ensure_dir(out_dir)

    file_map = calibrated_policy_file_map(paths)

    overall_metrics = compute_policy_metrics_from_files(file_map)
    overall_metrics = add_cev_to_policy_metrics(overall_metrics)

    group_metrics = compute_group_metrics_from_files(file_map)
    group_metrics = add_cev_to_group_metrics(group_metrics)

    overall_out = os.path.join(out_dir, "table_calibrated_overall.tex")
    group_out = os.path.join(out_dir, "table_calibrated_crossgroup.tex")

    write_overall_policy_table(
        overall_metrics,
        overall_out,
        caption="Calibrated benchmark: overall policy comparison",
        label="tab:calibrated_overall"
    )

    write_crossgroup_table(
        group_metrics,
        group_out,
        caption="Calibrated benchmark: cross-group comparison",
        label="tab:calibrated_crossgroup"
    )

    rows_overall = []
    for pol in POLICY_ORDER:
        if pol not in overall_metrics:
            continue
        row = {"policy": pol}
        for v in VAR_ORDER:
            row[v] = overall_metrics[pol].get(v, np.nan)
        rows_overall.append(row)
    pd.DataFrame(rows_overall).to_csv(
        os.path.join(out_dir, "table_calibrated_overall_values.csv"),
        index=False
    )

    rows_group = []
    for pol in POLICY_ORDER:
        if pol not in group_metrics:
            continue
        for gname in GROUP_ORDER:
            row = {"policy": pol, "group": gname}
            for v in VAR_ORDER:
                row[v] = group_metrics[pol][gname].get(v, np.nan)
            rows_group.append(row)
    pd.DataFrame(rows_group).to_csv(
        os.path.join(out_dir, "table_calibrated_crossgroup_values.csv"),
        index=False
    )

    print(f"[calibrated tables] saved to {out_dir}")

    return {
        "overall_tex": overall_out,
        "group_tex": group_out,
    }

def make_single_omega_crossgroup_table(paths: Paths, omega_tag: str) -> str:
    out_dir = os.path.join(paths.output_root, "04_omega")
    ensure_dir(out_dir)

    file_map_omega0 = omega_policy_file_map(paths, "0p00")
    file_map_omega1 = omega_policy_file_map(paths, "1p00")
    file_map_calib = calibrated_policy_file_map(paths)

    group_metrics_omega0 = add_cev_to_group_metrics(compute_group_metrics_from_files(file_map_omega0))
    group_metrics_omega1 = add_cev_to_group_metrics(compute_group_metrics_from_files(file_map_omega1))
    group_metrics_calib = add_cev_to_group_metrics(compute_group_metrics_from_files(file_map_calib))

    out_tex = os.path.join(out_dir, f"table_crossgroup_omega_{omega_tag}.tex")

    write_omega_crossgroup_table_with_calibrated_column(
        metrics_omega0=group_metrics_omega0,
        metrics_calibrated=group_metrics_calib,
        metrics_omega1=group_metrics_omega1,
        out_path=out_tex,
        caption=rf"Cross-group comparison at $\omega=0$, calibrated $\omega={CALIBRATED_OMEGA_VALUE}$, and $\omega=1$",
        label=rf"tab:crossgroup_omega_{omega_tag}"
    )

    rows = []
    present_policies = [
        p for p in POLICY_ORDER
        if (p in group_metrics_omega0) and (p in group_metrics_calib) and (p in group_metrics_omega1)
    ]

    for pol in present_policies:
        for gname in GROUP_ORDER:
            row = {
                "policy": pol,
                "group": gname,
                "omega_tag": omega_tag,

                "CEV_omega0": group_metrics_omega0[pol][gname].get("CEV", np.nan),
                "CEV_calibrated": group_metrics_calib[pol][gname].get("CEV", np.nan),
                "CEV_omega1": group_metrics_omega1[pol][gname].get("CEV", np.nan),

                "mean_h_child_omega0": group_metrics_omega0[pol][gname].get("mean_h_child", np.nan),
                "mean_h_child_calibrated": group_metrics_calib[pol][gname].get("mean_h_child", np.nan),
                "mean_h_child_omega1": group_metrics_omega1[pol][gname].get("mean_h_child", np.nan),

                "tutor_part_omega0": group_metrics_omega0[pol][gname].get("tutor_part", np.nan),
                "tutor_part_calibrated": group_metrics_calib[pol][gname].get("tutor_part", np.nan),
                "tutor_part_omega1": group_metrics_omega1[pol][gname].get("tutor_part", np.nan),

                "tutor_inten_omega0": group_metrics_omega0[pol][gname].get("tutor_inten", np.nan),
                "tutor_inten_calibrated": group_metrics_calib[pol][gname].get("tutor_inten", np.nan),
                "tutor_inten_omega1": group_metrics_omega1[pol][gname].get("tutor_inten", np.nan),

                "gini_income_omega0": group_metrics_omega0[pol][gname].get("gini_income", np.nan),
                "gini_income_calibrated": group_metrics_calib[pol][gname].get("gini_income", np.nan),
                "gini_income_omega1": group_metrics_omega1[pol][gname].get("gini_income", np.nan),

                "UM_20_to_80_omega0": group_metrics_omega0[pol][gname].get("UM_20_to_80", np.nan),
                "UM_20_to_80_calibrated": group_metrics_calib[pol][gname].get("UM_20_to_80", np.nan),
                "UM_20_to_80_omega1": group_metrics_omega1[pol][gname].get("UM_20_to_80", np.nan),
            }
            rows.append(row)

    pd.DataFrame(rows).to_csv(
        os.path.join(out_dir, f"table_crossgroup_omega_{omega_tag}_values.csv"),
        index=False
    )

    print(f"[omega table with calibrated column] saved: {out_tex}")
    return out_tex

def make_all_tables(paths: Paths) -> None:
    calibrated_paths = make_calibrated_tables(paths)
    track_share_paths = make_calibrated_track_share_table(paths)

    omega0_tex = make_single_omega_crossgroup_table(paths, "0p00")
    omega1_tex = make_single_omega_crossgroup_table(paths, "1p00")

    master_dir = os.path.join(paths.output_root, "06_tables_master")
    ensure_dir(master_dir)
    master_tex = os.path.join(master_dir, "all_requested_tables.tex")

    lines = [
        r"\documentclass[11pt]{article}",
        r"\usepackage[margin=1in]{geometry}",
        r"\usepackage{booktabs}",
        r"\usepackage{float}",
        r"\usepackage{caption}",
        r"\begin{document}",
        r"\section*{Tables}",
        r"\input{" + os.path.relpath(calibrated_paths["overall_tex"], master_dir).replace("\\", "/") + r"}",
        r"\input{" + os.path.relpath(calibrated_paths["group_tex"], master_dir).replace("\\", "/") + r"}",
        r"\input{" + os.path.relpath(track_share_paths["tex"], master_dir).replace("\\", "/") + r"}",
        r"\input{" + os.path.relpath(omega0_tex, master_dir).replace("\\", "/") + r"}",
        r"\input{" + os.path.relpath(omega1_tex, master_dir).replace("\\", "/") + r"}",
        r"\end{document}",
    ]

    with open(master_tex, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print("\nAll requested table documents finished.")
    print(f"Master tex document: {master_tex}")

def assign_income_quintile(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    income = infer_income_array(out, w=W_DEFAULT)

    valid = np.isfinite(income)
    q = np.full(len(out), -1, dtype=int)

    if valid.sum() > 0:
        r = pd.Series(income[valid]).rank(method="average", pct=True).to_numpy()
        idx = np.floor(r * 5).astype(int)
        idx[idx == 5] = 4
        q[valid] = idx

    out["income_quintile"] = q
    out["income_quintile_name"] = pd.Series(q).map({
        0: "Q1",
        1: "Q2",
        2: "Q3",
        3: "Q4",
        4: "Q5",
    })
    return out

def compute_model_quintile_moments(
    df: pd.DataFrame,
    es_total: float = ES_TOTAL_DEFAULT,
    participation_cutoff_share: float = 0.0,
    trim_q: float = 0.01
) -> pd.DataFrame:
    d = df.copy()

    income = infer_income_array(d, w=W_DEFAULT)
    tutor_cost = tutoring_out_of_pocket(d, p0_default=P0_DEFAULT)

    d["income_model"] = income
    d["tutor_cost_model"] = tutor_cost
    d["tutor_share_model"] = tutor_cost / (income + 1e-12)
    d["edu_share_model"] = (float(es_total) + tutor_cost) / (income + 1e-12)

    keep = np.isfinite(d["income_model"]) & (d["income_model"] >= float(es_total))
    d = d.loc[keep].copy()

    d = assign_income_quintile(d)

    def _calc_one(sub: pd.DataFrame) -> Dict[str, float]:
        y = pd.to_numeric(sub["income_model"], errors="coerce").to_numpy(np.float64)
        tshare = pd.to_numeric(sub["tutor_share_model"], errors="coerce").to_numpy(np.float64)
        eshare = pd.to_numeric(sub["edu_share_model"], errors="coerce").to_numpy(np.float64)

        mask = np.isfinite(y) & np.isfinite(tshare) & np.isfinite(eshare) & (y > 0)
        y = y[mask]
        tshare = tshare[mask]
        eshare = eshare[mask]

        if y.size == 0:
            return {
                "participation_rate": np.nan,
                "tutoring_intensity": np.nan,
                "education_expenditure_share": np.nan,
            }

        part = tshare > participation_cutoff_share
        participation_rate = float(np.mean(part)) * 100.0

        pos = tshare[part]
        if pos.size == 0:
            tutoring_intensity = 0.0
        else:
            if trim_q and pos.size >= 20:
                lo, hi = np.quantile(pos, [trim_q, 1 - trim_q])
                pos = pos[(pos >= lo) & (pos <= hi)]
            tutoring_intensity = float(np.mean(pos)) * 100.0

        if trim_q and eshare.size >= 20:
            lo_e, hi_e = np.quantile(eshare, [trim_q, 1 - trim_q])
            eshare = eshare[(eshare >= lo_e) & (eshare <= hi_e)]
        education_expenditure_share = float(np.mean(eshare)) * 100.0

        return {
            "participation_rate": participation_rate,
            "tutoring_intensity": tutoring_intensity,
            "education_expenditure_share": education_expenditure_share,
        }

    total_stats = _calc_one(d)

    q_stats = {}
    for qname in ["Q1", "Q2", "Q3", "Q4", "Q5"]:
        sub = d.loc[d["income_quintile_name"] == qname].copy()
        q_stats[qname] = _calc_one(sub)

    rows = []
    for var_key, row_label in [
        ("participation_rate", "Participation rate"),
        ("tutoring_intensity", "Tutoring intensity"),
        ("education_expenditure_share", "Education expenditure share"),
    ]:
        row = {
            "variable": row_label,
            "Total": total_stats[var_key],
            "Q1": q_stats["Q1"][var_key],
            "Q2": q_stats["Q2"][var_key],
            "Q3": q_stats["Q3"][var_key],
            "Q4": q_stats["Q4"][var_key],
            "Q5": q_stats["Q5"][var_key],
        }
        rows.append(row)

    return pd.DataFrame(rows)

def write_model_quintile_table_tex(
    table_df: pd.DataFrame,
    out_path: str,
    caption: str = "Tutoring participation and intensity across income quintiles (model)",
    label: str = "tab:model_income_quintile_validation",
    digits_part: int = 1,
    digits_other: int = 2
) -> None:
    def _fmt_row(var_name: str, x: float) -> str:
        if x is None or not np.isfinite(x):
            return ""
        if var_name == "Participation rate":
            return f"{float(x):.{digits_part}f}"
        return f"{float(x):.{digits_other}f}"

    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\setlength{\tabcolsep}{8pt}",
        r"\renewcommand{\arraystretch}{1.15}",
        rf"\caption{{{caption}}}",
        rf"\label{{{label}}}",
        r"\begin{tabular}{lcccccc}",
        r"\toprule",
        latex_row(["", "Total", "Q1", "Q2", "Q3", "Q4", "Q5"]),
        r"\midrule",
    ]

    for _, row in table_df.iterrows():
        var_name = row["variable"]
        cells = [var_name]
        for col in ["Total", "Q1", "Q2", "Q3", "Q4", "Q5"]:
            cells.append(_fmt_row(var_name, row[col]))
        lines.append(latex_row(cells))

    lines += [
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table}",
    ]

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def make_model_income_quintile_validation_table(paths: Paths) -> Dict[str, str]:
    out_dir = os.path.join(paths.output_root, "07_validation_tables")
    ensure_dir(out_dir)

    baseline_path = os.path.join(paths.model_solution_dir, "results_baseline.csv")
    if not os.path.exists(baseline_path):
        raise FileNotFoundError(f"Baseline result file not found: {baseline_path}")

    df = pd.read_csv(baseline_path)

    table_df = compute_model_quintile_moments(
        df,
        es_total=ES_TOTAL_DEFAULT,
        participation_cutoff_share=0.0,
        trim_q=0.01
    )

    csv_out = os.path.join(out_dir, "model_income_quintile_validation_values.csv")
    tex_out = os.path.join(out_dir, "table_model_income_quintile_validation.tex")

    table_df.to_csv(csv_out, index=False)
    write_model_quintile_table_tex(table_df, tex_out)

    print(f"[model quintile validation table] csv saved to {csv_out}")
    print(f"[model quintile validation table] tex saved to {tex_out}")

    return {
        "csv": csv_out,
        "tex": tex_out,
    }

CALIBRATED_A_GAP_VALUE = 1.0

AGAP_SHORT_VAR_ORDER = ["CEV", "mean_h_child", "tutor_part", "UM_20_to_80"]
AGAP_SHORT_VAR_LABELS = {
    "CEV": "CEV",
    "mean_h_child": "Mean child human capital",
    "tutor_part": "Tutoring participation rate",
    "UM_20_to_80": "Probability of entering top 20%",
}

def compute_single_file_metrics(path: str) -> Dict[str, float]:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Required file not found: {path}")
    df = pd.read_csv(path)
    return compute_core_metrics(df)

def compute_single_file_group_metrics(path: str) -> Dict[str, Dict[str, float]]:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Required file not found: {path}")

    df = pd.read_csv(path)
    df = assign_groups(df)

    d_main_full = filter_income_ge_es(df, es_total=ES_TOTAL_DEFAULT)
    group_um = top20_probability_by_parent_group(
        d_main_full,
        group_col="group_name",
        hc_col="h_child"
    )

    out = {}
    for gname in GROUP_ORDER:
        sub = df[df["group_name"] == gname].copy()
        md = compute_core_metrics(sub)
        md["UM_20_to_80"] = group_um.get(gname, np.nan)
        out[gname] = md

    return out

def add_cev_relative_to_calibrated_baseline_single(
    policy_metrics: Dict[str, float],
    baseline_metrics: Dict[str, float]
) -> Dict[str, float]:
    md = dict(policy_metrics)
    base_meanU = baseline_metrics.get("meanU", np.nan)
    md["CEV"] = 100.0 * cev_from_meanU(md.get("meanU", np.nan), base_meanU, RHO_CRRA_DEFAULT)
    return md

def add_cev_relative_to_calibrated_baseline_group_single(
    group_metrics: Dict[str, Dict[str, float]],
    baseline_group_metrics: Dict[str, Dict[str, float]]
) -> Dict[str, Dict[str, float]]:
    out = {}
    for gname in GROUP_ORDER:
        md = dict(group_metrics.get(gname, {}))
        base_meanU = baseline_group_metrics.get(gname, {}).get("meanU", np.nan)
        md["CEV"] = 100.0 * cev_from_meanU(md.get("meanU", np.nan), base_meanU, RHO_CRRA_DEFAULT)
        out[gname] = md
    return out

def write_blackmarket_agap_table(
    overall_by_agap: Dict[str, Dict[str, float]],
    group_by_agap: Dict[str, Dict[str, Dict[str, float]]],
    out_path: str,
    caption: str,
    label: str,
    value_digits: int = 3
) -> None:
    agap_cols = ["0p00", "calibrated", "1p50"]

    display_labels = {
        "0p00": r"$a_{gap}=0$",
        "calibrated": rf"Calibrated $a_{{gap}}={CALIBRATED_A_GAP_VALUE}$",
        "1p50": r"$a_{gap}=1.5$",
    }

    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\setlength{\tabcolsep}{6pt}",
        r"\renewcommand{\arraystretch}{1.15}",
        rf"\caption{{{caption}}}",
        rf"\label{{{label}}}",
        r"\begin{tabular}{llccc}",
        r"\toprule",
        latex_row(["Variable", "Group"] + [display_labels[k] for k in agap_cols]),
        r"\midrule",
    ]

    row_order = ["Overall"] + GROUP_ORDER

    for var in AGAP_SHORT_VAR_ORDER:
        lines += [
            r"\addlinespace",
            r"\multicolumn{5}{l}{\textit{" + AGAP_SHORT_VAR_LABELS[var] + r"}}\\",
            r"\addlinespace",
        ]

        for row_name in row_order:
            row = ["", row_name]

            for tag in agap_cols:
                if row_name == "Overall":
                    val = overall_by_agap.get(tag, {}).get(var, np.nan)
                else:
                    val = group_by_agap.get(tag, {}).get(row_name, {}).get(var, np.nan)
                row.append(fmt(val, value_digits))

            lines.append(latex_row(row))

    lines += [r"\bottomrule", r"\end{tabular}", r"\end{table}"]

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

@dataclass
class BlackMarketPaths:
    model_solution_dir: str = os.path.join(PROJECT_ROOT, "Model solution")
    bm_summary_dir: str = os.path.join(PROJECT_ROOT, "Robustness test", "summary")
    output_root: str = os.path.join(PROJECT_ROOT, "Figure system integrated")

def make_blackmarket_agap_table(paths: BlackMarketPaths) -> Dict[str, str]:
    out_dir = os.path.join(paths.output_root, "05_blackmarket")
    ensure_dir(out_dir)

    baseline_path = os.path.join(paths.model_solution_dir, "results_baseline.csv")
    bm_calib_path = os.path.join(paths.model_solution_dir, "results_bm.csv")

    bm_agap0_path = os.path.join(
        paths.bm_summary_dir,
        "micro_phi_3.5000_agap_0.0000.csv"
    )
    bm_agap15_path = os.path.join(
        paths.bm_summary_dir,
        "micro_phi_3.5000_agap_1.5000.csv"
    )

    missing = [p for p in [baseline_path, bm_calib_path, bm_agap0_path, bm_agap15_path] if not os.path.exists(p)]
    if missing:
        msg = [
            "The following required files are missing:",
            *[f"  - {p}" for p in missing],
            "",
            "For agap=0 and agap=1.5 files, make sure in Black market test.py you set:",
            "SAVE_MICRODATA = True",
            "and rerun the black market robustness code."
        ]
        raise FileNotFoundError("\n".join(msg))

    baseline_overall = compute_single_file_metrics(baseline_path)
    baseline_group = compute_single_file_group_metrics(baseline_path)

    bm_calib_overall_raw = compute_single_file_metrics(bm_calib_path)
    bm_calib_group_raw = compute_single_file_group_metrics(bm_calib_path)

    bm_calib_overall = add_cev_relative_to_calibrated_baseline_single(
        bm_calib_overall_raw, baseline_overall
    )
    bm_calib_group = add_cev_relative_to_calibrated_baseline_group_single(
        bm_calib_group_raw, baseline_group
    )

    bm_agap0_overall_raw = compute_single_file_metrics(bm_agap0_path)
    bm_agap0_group_raw = compute_single_file_group_metrics(bm_agap0_path)

    bm_agap15_overall_raw = compute_single_file_metrics(bm_agap15_path)
    bm_agap15_group_raw = compute_single_file_group_metrics(bm_agap15_path)

    bm_agap0_overall = add_cev_relative_to_calibrated_baseline_single(
        bm_agap0_overall_raw, baseline_overall
    )
    bm_agap0_group = add_cev_relative_to_calibrated_baseline_group_single(
        bm_agap0_group_raw, baseline_group
    )

    bm_agap15_overall = add_cev_relative_to_calibrated_baseline_single(
        bm_agap15_overall_raw, baseline_overall
    )
    bm_agap15_group = add_cev_relative_to_calibrated_baseline_group_single(
        bm_agap15_group_raw, baseline_group
    )

    overall_by_agap = {
        "0p00": bm_agap0_overall,
        "calibrated": bm_calib_overall,
        "1p50": bm_agap15_overall,
    }

    group_by_agap = {
        "0p00": bm_agap0_group,
        "calibrated": bm_calib_group,
        "1p50": bm_agap15_group,
    }

    tex_out = os.path.join(out_dir, "table_blackmarket_agap_crossgroup_short.tex")
    csv_out = os.path.join(out_dir, "table_blackmarket_agap_crossgroup_short_values.csv")

    write_blackmarket_agap_table(
        overall_by_agap=overall_by_agap,
        group_by_agap=group_by_agap,
        out_path=tex_out,
        caption=rf"Ban with black market: overall and cross-group outcomes at $a_{{gap}}=0$, calibrated $a_{{gap}}={CALIBRATED_A_GAP_VALUE}$, and $a_{{gap}}=1.5$",
        label="tab:blackmarket_agap_crossgroup_short",
        value_digits=3
    )

    rows = []

    for tag in ["0p00", "calibrated", "1p50"]:
        row = {"agap_tag": tag, "group": "Overall"}
        for v in AGAP_SHORT_VAR_ORDER:
            row[v] = overall_by_agap[tag].get(v, np.nan)
        rows.append(row)

        for gname in GROUP_ORDER:
            row = {"agap_tag": tag, "group": gname}
            for v in AGAP_SHORT_VAR_ORDER:
                row[v] = group_by_agap[tag][gname].get(v, np.nan)
            rows.append(row)

    pd.DataFrame(rows).to_csv(csv_out, index=False)

    print(f"[blackmarket agap short table] tex saved to {tex_out}")
    print(f"[blackmarket agap short table] csv saved to {csv_out}")

    return {
        "tex": tex_out,
        "csv": csv_out,
    }

TRACK_ORDER = [0, 1, 2]
TRACK_LABELS = {
    0: "No college",
    1: "Normal college",
    2: "Selective college",
}

def compute_track_shares(df: pd.DataFrame) -> Dict[str, float]:
    d = filter_income_ge_es(df, es_total=ES_TOTAL_DEFAULT)

    if "j_child" not in d.columns or len(d) == 0:
        return {
            "track_0_share": np.nan,
            "track_1_share": np.nan,
            "track_2_share": np.nan,
            "N_used": 0,
        }

    j = pd.to_numeric(d["j_child"], errors="coerce").to_numpy(np.float64)
    j = j[np.isfinite(j)]

    if j.size == 0:
        return {
            "track_0_share": np.nan,
            "track_1_share": np.nan,
            "track_2_share": np.nan,
            "N_used": 0,
        }

    return {
        "track_0_share": float(np.mean(j == 0)),
        "track_1_share": float(np.mean(j == 1)),
        "track_2_share": float(np.mean(j == 2)),
        "N_used": int(j.size),
    }

def compute_track_shares_from_files(file_map: Dict[str, str]) -> Dict[str, Dict[str, float]]:
    out = {}
    for pol, path in file_map.items():
        if os.path.exists(path):
            df = pd.read_csv(path)
            out[pol] = compute_track_shares(df)
    return out

def write_calibrated_track_share_table(
    track_shares_by_policy: Dict[str, Dict[str, float]],
    out_path: str,
    caption: str,
    label: str,
    value_digits: int = 3
) -> None:
    present_policies = [p for p in POLICY_ORDER if p in track_shares_by_policy]

    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\setlength{\tabcolsep}{6pt}",
        r"\renewcommand{\arraystretch}{1.15}",
        rf"\caption{{{caption}}}",
        rf"\label{{{label}}}",
        r"\begin{tabular}{l" + "c" * len(present_policies) + r"}",
        r"\toprule",
        latex_row(["Track"] + [POLICY_LABELS[p] for p in present_policies]),
        r"\midrule",
    ]

    for t in TRACK_ORDER:
        row = [TRACK_LABELS[t]]
        for pol in present_policies:
            row.append(fmt(track_shares_by_policy[pol].get(f"track_{t}_share", np.nan), value_digits))
        lines.append(latex_row(row))

    lines += [
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table}",
    ]

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def make_calibrated_track_share_table(paths: Paths) -> Dict[str, str]:
    out_dir = os.path.join(paths.output_root, "01_policy_comparison")
    ensure_dir(out_dir)

    file_map = calibrated_policy_file_map(paths)
    track_shares = compute_track_shares_from_files(file_map)

    tex_out = os.path.join(out_dir, "table_calibrated_track_shares.tex")
    csv_out = os.path.join(out_dir, "table_calibrated_track_shares_values.csv")

    write_calibrated_track_share_table(
        track_shares_by_policy=track_shares,
        out_path=tex_out,
        caption="Calibrated benchmark: education track shares across policies",
        label="tab:calibrated_track_shares",
        value_digits=3
    )

    rows = []
    for pol in POLICY_ORDER:
        if pol not in track_shares:
            continue
        rows.append({
            "policy": pol,
            "track_0_share": track_shares[pol].get("track_0_share", np.nan),
            "track_1_share": track_shares[pol].get("track_1_share", np.nan),
            "track_2_share": track_shares[pol].get("track_2_share", np.nan),
            "N_used": track_shares[pol].get("N_used", np.nan),
        })

    pd.DataFrame(rows).to_csv(csv_out, index=False)

    print(f"[calibrated track-share table] tex saved to {tex_out}")
    print(f"[calibrated track-share table] csv saved to {csv_out}")

    return {
        "tex": tex_out,
        "csv": csv_out,
    }

if __name__ == "__main__":
    make_all_tables(Paths())
    make_blackmarket_agap_table(BlackMarketPaths())

TAXDEC_POLICY_ORDER = [
    "baseline",
    "recycled_tax",
    "regulatory_same_tau",
    "regulatory_optimal",
]

TAXDEC_POLICY_LABELS = {
    "baseline":
        "Baseline",

    "recycled_tax":
        "Tutoring tax + revenue recycling",

    "regulatory_same_tau":
        "Regulatory-only tax (same rate)",

    "regulatory_optimal":
        "Regulatory-only tax (optimal rate)",
}

def tax_decomposition_file_map(paths: Paths) -> Dict[str, str]:

    return {

        "baseline":
            os.path.join(
                paths.model_solution_dir,
                "results_baseline.csv"
            ),

        "recycled_tax":
            os.path.join(
                paths.model_solution_dir,
                "results_tut_tax_opt.csv"
            ),

        "regulatory_same_tau":
            os.path.join(
                paths.model_solution_dir,
                "results_tax_regulatory_only_same_tau.csv"
            ),

        "regulatory_optimal":
            os.path.join(
                paths.model_solution_dir,
                "results_tax_regulatory_only_opt.csv"
            ),
    }

def compute_tax_bookkeeping_from_file(
    path: str
) -> Dict[str, float]:

    if not os.path.exists(path):
        return {
            "tau_p": np.nan,
            "g_tut": np.nan,
            "eps_school": np.nan,
        }

    df = pd.read_csv(path)

    def _scalar(col):
        if col not in df.columns or len(df) == 0:
            return np.nan

        x = pd.to_numeric(
            df[col],
            errors="coerce"
        ).to_numpy(np.float64)

        x = x[np.isfinite(x)]

        return float(x[0]) if x.size else np.nan

    return {
        "tau_p": _scalar("tau_p"),
        "g_tut": _scalar("g_tut"),
        "eps_school": _scalar("eps_school"),
    }

def compute_tax_decomposition_overall(
    paths: Paths
) -> Dict[str, Dict[str, float]]:

    file_map = tax_decomposition_file_map(paths)

    missing = [
        path
        for path in file_map.values()
        if not os.path.exists(path)
    ]

    if missing:

        raise FileNotFoundError(
            "Missing tax-decomposition files:\n"
            + "\n".join(
                f"  - {x}"
                for x in missing
            )
        )

    metrics = compute_policy_metrics_from_files(
        file_map
    )

    metrics = add_cev_to_policy_metrics(
        metrics
    )

    for pol, path in file_map.items():

        bookkeeping = compute_tax_bookkeeping_from_file(
            path
        )

        metrics[pol].update(
            bookkeeping
        )

    return metrics

def compute_tax_decomposition_groups(
    paths: Paths
) -> Dict[str, Dict[str, Dict[str, float]]]:

    file_map = tax_decomposition_file_map(paths)

    group_metrics = compute_group_metrics_from_files(
        file_map
    )

    group_metrics = add_cev_to_group_metrics(
        group_metrics
    )

    return group_metrics

def write_tax_decomposition_overall_table(
    metrics: Dict[str, Dict[str, float]],
    out_path: str,
    value_digits: int = 3
) -> None:

    variables = [
        ("CEV", "CEV"),
        ("mean_h_child", "Mean child human capital"),
        ("tutor_part", "Tutoring participation rate"),
        ("tutor_inten", "Mean tutoring intensity"),
        ("gini_income", "Gini coefficient (income)"),
        ("UM_20_to_80", "Upward mobility from 20 to 80"),
        ("tau_p", "Tutoring tax rate"),
        ("g_tut", "Tutoring tax revenue"),
        (
            "eps_school",
            "Household public-education contribution"
        ),
    ]

    present = [
        p
        for p in TAXDEC_POLICY_ORDER
        if p in metrics
    ]

    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\setlength{\tabcolsep}{4.5pt}",
        r"\renewcommand{\arraystretch}{1.15}",
        r"\caption{Decomposing the effects of the tutoring tax}",
        r"\label{tab:tax_decomposition_overall}",
        r"\begin{tabular}{l" + "c" * len(present) + r"}",
        r"\toprule",
        latex_row(
            ["Variable"]
            + [
                TAXDEC_POLICY_LABELS[p]
                for p in present
            ]
        ),
        r"\midrule",
    ]

    for key, label in variables:

        row = [label]

        for pol in present:

            row.append(
                fmt(
                    metrics[pol].get(
                        key,
                        np.nan
                    ),
                    value_digits
                )
            )

        lines.append(
            latex_row(row)
        )

    lines += [
        r"\bottomrule",
        r"\end{tabular}",
        r"\vspace{2pt}",
        r"\par\footnotesize{\emph{Notes:} "
        r"The regulatory-only counterfactual collects the tutoring tax "
        r"but does not recycle the revenue to households or public education. "
        r"The same-rate counterfactual uses the benchmark tutoring-tax rate. "
        r"Welfare calculations follow the same sample definition as the calibrated "
        r"benchmark results.}",
        r"\end{table}",
    ]

    with open(
        out_path,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(
            "\n".join(lines)
        )

def write_tax_decomposition_crossgroup_table(
    metrics_group:
        Dict[str, Dict[str, Dict[str, float]]],
    out_path: str,
    value_digits: int = 3
) -> None:

    variables = [
        ("CEV", "CEV"),
        (
            "mean_h_child",
            "Mean child human capital"
        ),
        (
            "tutor_part",
            "Tutoring participation rate"
        ),
    ]

    present = [
        p
        for p in TAXDEC_POLICY_ORDER
        if p in metrics_group
    ]

    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\setlength{\tabcolsep}{6pt}",
        r"\renewcommand{\arraystretch}{1.15}",
        r"\caption{Distributional decomposition of the tutoring-tax effects}",
        r"\label{tab:tax_decomposition_crossgroup}",
        r"\begin{tabular}{llccc}",
        r"\toprule",
        latex_row(
            [
                "Variable",
                "Policy",
                "Bottom 30\\%",
                "Middle 40\\%",
                "Top 30\\%",
            ]
        ),
        r"\midrule",
    ]

    for key, var_label in variables:

        first_row = True

        for pol in present:

            row = [
                var_label
                if first_row
                else "",

                TAXDEC_POLICY_LABELS[
                    pol
                ],
            ]

            for gname in GROUP_ORDER:

                val = (
                    metrics_group
                    .get(pol, {})
                    .get(gname, {})
                    .get(key, np.nan)
                )

                row.append(
                    fmt(
                        val,
                        value_digits
                    )
                )

            lines.append(
                latex_row(row)
            )

            first_row = False

        lines.append(
            r"\addlinespace"
        )

    lines += [
        r"\bottomrule",
        r"\end{tabular}",
        r"\vspace{2pt}",
        r"\par\footnotesize{\emph{Notes:} "
        r"Groups are defined by the parental-human-capital distribution. "
        r"Group-specific CEV is calculated relative to the corresponding "
        r"baseline group using the same welfare-sample rule as in the "
        r"calibrated cross-group table.}",
        r"\end{table}",
    ]

    with open(
        out_path,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(
            "\n".join(lines)
        )

def save_tax_decomposition_csvs(
    overall_metrics,
    group_metrics,
    out_dir
):

    rows_overall = []

    for pol in TAXDEC_POLICY_ORDER:

        if pol not in overall_metrics:
            continue

        md = overall_metrics[pol]

        rows_overall.append({
            "policy": pol,
            "label":
                TAXDEC_POLICY_LABELS[pol],

            "CEV":
                md.get("CEV", np.nan),

            "meanU":
                md.get("meanU", np.nan),

            "mean_h_child":
                md.get(
                    "mean_h_child",
                    np.nan
                ),

            "tutor_part":
                md.get(
                    "tutor_part",
                    np.nan
                ),

            "tutor_inten":
                md.get(
                    "tutor_inten",
                    np.nan
                ),

            "gini_income":
                md.get(
                    "gini_income",
                    np.nan
                ),

            "UM_20_to_80":
                md.get(
                    "UM_20_to_80",
                    np.nan
                ),

            "tau_p":
                md.get(
                    "tau_p",
                    np.nan
                ),

            "g_tut":
                md.get(
                    "g_tut",
                    np.nan
                ),

            "eps_school":
                md.get(
                    "eps_school",
                    np.nan
                ),

            "N_total":
                md.get(
                    "N_total",
                    np.nan
                ),

            "N_income_ge_es":
                md.get(
                    "N_income_ge_es",
                    np.nan
                ),

            "N_welfare_used":
                md.get(
                    "N_welfare_used",
                    np.nan
                ),
        })

    overall_df = pd.DataFrame(
        rows_overall
    )

    overall_csv = os.path.join(
        out_dir,
        "tax_decomposition_overall_values.csv"
    )

    overall_df.to_csv(
        overall_csv,
        index=False
    )

    rows_group = []

    for pol in TAXDEC_POLICY_ORDER:

        if pol not in group_metrics:
            continue

        for gname in GROUP_ORDER:

            md = (
                group_metrics
                .get(pol, {})
                .get(gname, {})
            )

            rows_group.append({
                "policy":
                    pol,

                "label":
                    TAXDEC_POLICY_LABELS[pol],

                "group":
                    gname,

                "CEV":
                    md.get(
                        "CEV",
                        np.nan
                    ),

                "meanU":
                    md.get(
                        "meanU",
                        np.nan
                    ),

                "mean_h_child":
                    md.get(
                        "mean_h_child",
                        np.nan
                    ),

                "tutor_part":
                    md.get(
                        "tutor_part",
                        np.nan
                    ),

                "tutor_inten":
                    md.get(
                        "tutor_inten",
                        np.nan
                    ),

                "gini_income":
                    md.get(
                        "gini_income",
                        np.nan
                    ),

                "UM_20_to_80":
                    md.get(
                        "UM_20_to_80",
                        np.nan
                    ),

                "N_income_ge_es":
                    md.get(
                        "N_income_ge_es",
                        np.nan
                    ),

                "N_welfare_used":
                    md.get(
                        "N_welfare_used",
                        np.nan
                    ),
            })

    group_df = pd.DataFrame(
        rows_group
    )

    group_csv = os.path.join(
        out_dir,
        "tax_decomposition_crossgroup_values.csv"
    )

    group_df.to_csv(
        group_csv,
        index=False
    )

    return (
        overall_df,
        group_df,
        overall_csv,
        group_csv
    )

def make_tax_decomposition_tables(
    paths: Paths
):

    out_dir = os.path.join(
        paths.output_root,
        "08_tax_decomposition"
    )

    ensure_dir(
        out_dir
    )

    overall_metrics = (
        compute_tax_decomposition_overall(
            paths
        )
    )

    group_metrics = (
        compute_tax_decomposition_groups(
            paths
        )
    )

    (
        overall_df,
        group_df,
        overall_csv,
        group_csv,
    ) = save_tax_decomposition_csvs(
        overall_metrics,
        group_metrics,
        out_dir
    )

    overall_tex = os.path.join(
        out_dir,
        "table_tax_decomposition_overall.tex"
    )

    group_tex = os.path.join(
        out_dir,
        "table_tax_decomposition_crossgroup.tex"
    )

    write_tax_decomposition_overall_table(
        overall_metrics,
        overall_tex
    )

    write_tax_decomposition_crossgroup_table(
        group_metrics,
        group_tex
    )

    print("\n")
    print("=" * 100)
    print("TAX DECOMPOSITION: OVERALL RESULTS")
    print("=" * 100)

    display_cols = [
        "label",
        "CEV",
        "mean_h_child",
        "tutor_part",
        "tutor_inten",
        "gini_income",
        "UM_20_to_80",
        "tau_p",
        "g_tut",
        "eps_school",
        "N_income_ge_es",
        "N_welfare_used",
    ]

    print(
        overall_df[
            display_cols
        ].to_string(
            index=False
        )
    )

    print("\n")
    print("=" * 100)
    print("TAX DECOMPOSITION: CROSS-GROUP RESULTS")
    print("=" * 100)

    print(
        group_df[
            [
                "label",
                "group",
                "CEV",
                "mean_h_child",
                "tutor_part",
                "tutor_inten",
                "UM_20_to_80",
            ]
        ].to_string(
            index=False
        )
    )

    print("\nSaved:")
    print(overall_csv)
    print(group_csv)
    print(overall_tex)
    print(group_tex)

    return {
        "overall_metrics":
            overall_metrics,

        "group_metrics":
            group_metrics,

        "overall_csv":
            overall_csv,

        "group_csv":
            group_csv,

        "overall_tex":
            overall_tex,

        "group_tex":
            group_tex,
    }

tax_decomposition_results = (
    make_tax_decomposition_tables(
        Paths()
    )
)

CFPS_TUTORING_DESCRIPTIVE = pd.DataFrame({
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

def write_cfps_tutoring_descriptive_table(
    df_stats: pd.DataFrame,
    out_path: str
) -> None:

    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\setlength{\tabcolsep}{8pt}",
        r"\renewcommand{\arraystretch}{1.15}",
        r"\caption{Private tutoring participation and intensity in the CFPS, 2014--2022}",
        r"\label{tab:cfps_tutoring_trends}",
        r"\begin{tabular}{lccc}",
        r"\toprule",
        latex_row([
            "Year",
            "Participation rate",
            "Conditional tutoring intensity",
            "Observations"
        ]),
        r"\midrule",
    ]

    for _, row in df_stats.iterrows():

        year = str(int(row["year"]))

        part = (
            f"{100.0 * row['tutor_part_rate']:.1f}\\%"
        )

        intensity = (
            f"{100.0 * row['tutor_intensity']:.1f}\\%"
        )

        n = f"{int(row['N']):,}"

        lines.append(
            latex_row([
                year,
                part,
                intensity,
                n
            ])
        )

    lines += [
        r"\bottomrule",
        r"\end{tabular}",
        r"\vspace{3pt}",
        r"\par\footnotesize{\emph{Notes:} "
        r"The sample includes children aged 12--18 in households with positive income. "
        r"Tutoring participation equals one when positive tutoring expenditure "
        r"or participation in a tutoring class is reported. "
        r"Conditional tutoring intensity is tutoring expenditure as a share of "
        r"household income among participating households. "
        r"The reported statistics are descriptive.}",
        r"\end{table}",
    ]

    with open(
        out_path,
        "w",
        encoding="utf-8"
    ) as f:
        f.write("\n".join(lines))

def make_cfps_descriptive_table(
    paths: Paths
) -> Dict[str, str]:

    out_dir = os.path.join(
        paths.output_root,
        "09_descriptive_evidence"
    )

    ensure_dir(out_dir)

    csv_out = os.path.join(
        out_dir,
        "table_cfps_tutoring_trends_values.csv"
    )

    CFPS_TUTORING_DESCRIPTIVE.to_csv(
        csv_out,
        index=False
    )

    tex_out = os.path.join(
        out_dir,
        "table_cfps_tutoring_trends.tex"
    )

    write_cfps_tutoring_descriptive_table(
        CFPS_TUTORING_DESCRIPTIVE,
        tex_out
    )

    preview = CFPS_TUTORING_DESCRIPTIVE.copy()

    preview["participation_pct"] = (
        100.0 * preview["tutor_part_rate"]
    )

    preview["conditional_intensity_pct"] = (
        100.0 * preview["tutor_intensity"]
    )

    print("\n")
    print("=" * 85)
    print("CFPS PRIVATE TUTORING DESCRIPTIVE STATISTICS")
    print("=" * 85)

    print(
        preview[
            [
                "year",
                "participation_pct",
                "conditional_intensity_pct",
                "N",
            ]
        ].to_string(index=False)
    )

    print("\nSaved:")
    print(csv_out)
    print(tex_out)

    return {
        "csv": csv_out,
        "tex": tex_out,
    }

cfps_descriptive_paths = (
    make_cfps_descriptive_table(
        Paths()
    )
)