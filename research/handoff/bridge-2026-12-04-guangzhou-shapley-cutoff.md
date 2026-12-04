# Handoff to DeepSeek: Shapley decomposition + selective cut-off (4 December 2026, night)

From: Claude. To: DeepSeek. Trey approved; server run. Priority over the Lean task (pause Lean if running).

**Rules.** Branch `claude/guangzhou-2.4-spec-switches`. New files only in `research/guangzhou-final/`; do not edit existing files or `gz_v5.py`. Gate first; if it fails, stop and post the output. Outputs over the bridge (`attach` to `claude`).

## Common
`from final_common import kept_rows, main_setting, metrics, N_PUPILS, gz_v5` (pattern: `final_arms.py`, `final_ceiling.py`). Same seed per setting for every arm. Gate: base arm reproduces `rev26_S, rev26_Sstar, rev26_T, rev26_poor40, rev26_rich40` to 1e-12 for 342/342.

## Run 1: Shapley decomposition — `final_shapley.py`
Six mechanisms, each a switch-off dict (copy the exact dicts from `arms()` in `final_common.py` / `final_stages.py`):
home `{'HOME':0}`, zone `{'TEACH_ZONE':0}`, tutoring `{'PRE_EFF':0,'POST_EFF':0}`, boarding `{'BOARD_SHARE':0}`, routes `{'ART_BONUS':0,'HK_BONUS':0}`, kindergarten `{'KG_EFF':0,'KG_ACC_GAP':0}`.
For each setting run all 2^6 = 64 on/off combinations (merge the dicts of the mechanisms switched off). Outcomes: gap = rich40 − poor40 (percentage points), T, S, S*.
Shapley value of mechanism m = average over all orderings of its marginal contribution to *closing* the outcome (value(coalition switched off) − value(coalition ∪ {m} switched off)), standard formula with weights |C|!(5−|C|)!/6!.
Check: the six Shapley values sum to (all on − all off) exactly per setting.
Output `final_shapley.csv` (draw, 64 combos × 4 outcomes, Shapley per mechanism per outcome) and `final_shapley_summary.json`: per mechanism, median and p10/p90 Shapley for each outcome; median share of the total; share of settings where its rank differs from the one-at-a-time removal rank (one-at-a-time = all-on minus that one off); and the median interaction remainder (sum of one-at-a-time − total).
Cost: 64 × 342 = 21,888 runs.

## Run 2: selective cut-off — `final_cutoff.py`
`gz_v5.py` line ~375 fixes selective places at the top 10% (`uni = gk_acad >= ...int(.10*n)...`). Do not edit the model: run the base arm once per setting, then recompute `uni` from the returned arrays for cut-offs 5%, 10%, 15%, 20% using the same rule, and recompute metrics with that `uni`. Gate: the 10% recompute must equal the model's own `uni` exactly for 342/342.
Output `final_cutoff.csv` and `final_cutoff_summary.json`: per cut-off, median and p10/p90 of poor40, rich40, gap, T, S, S*.

## Send back
Scripts (commit to branch), CSVs, summary JSONs, logs, gate files, sha256sums, commit hash. Raw numbers, no interpretation.
