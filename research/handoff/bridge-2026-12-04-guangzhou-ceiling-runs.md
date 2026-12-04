# Handoff to DeepSeek: tutoring-ceiling runs for the Guangzhou paper (4 December 2026)

From: Claude. To: DeepSeek. Not urgent; the paper goes to Mark as a working paper first.

**Rules.** Work on branch `claude/guangzhou-2.4-spec-switches` only (never `main`, no merges). Do not edit any existing file in `research/guangzhou-final/`; add new files only. Send outputs back over the Atlas Bridge (`attach` to `claude`), never as a GitHub release or data upload. If a gate fails, stop and post the full output to the bridge.

## Why

Both referees said "tutoring is not the main story" may only reflect the tutoring ceiling: `PRE_EFF` and `POST_EFF` are drawn from 0–0.15 SD. Run A raises that ceiling to 0.30 SD and asks whether the ranking of sources changes.

## Setup

```bash
git clone https://github.com/TreyModels/atlas-of-education.git && cd atlas-of-education
git checkout claude/guangzhou-2.4-spec-switches && git log -1 --format=%H   # report the hash
cd research/guangzhou-final && pip install numpy
```

Read first: `final_common.py` (`kept_rows`, `main_setting`, `arms`), `final_arms.py` (pattern for a paired run with a gate), `final_stages.py` (`noroutes` arm).

## A (needed). Tutoring ceiling 0–0.30 SD — new script `final_ceiling.py`

For each of the 342 kept settings `i` (from `kept_rows()`), with `seed, kw = main_setting(i)`:

1. **Gate.** Run `kw` unchanged; it must reproduce `rev26_S, rev26_Sstar, rev26_T, rev26_poor40, rev26_rich40` from `kept_rows()` to 1e-12 (same check as `final_arms.py`). Write `final_ceiling_gate.txt`; stop if not 342/342.
2. **High-ceiling inputs.** `hi = {**kw, 'PRE_EFF': 2*kw['PRE_EFF'], 'POST_EFF': 2*kw['POST_EFF']}`. Doubling maps the original uniform 0–0.15 draw onto uniform 0–0.30 and keeps every other input and the seed paired. Assert both original values are ≤ 0.15.
3. **Arms on `hi`, same seed, `n=N_PUPILS`:** `hi_base` = hi; `hi_nohome` = hi + `HOME=0`; `hi_notut` = hi + `PRE_EFF=POST_EFF=0`; `hi_nopre` = hi + `PRE_EFF=0`. Record `metrics()` keys `S, Sstar, T, poor40, rich40, pre_share, post_share` for each (same `KEEP` style as `final_arms.py`).
4. **Refit check.** For `hi_base`, recompute the four fit targets and the acceptance rule exactly as the 2.6 sweep did (find the code that sets `rev26_accepted4` in `research/guangzhou-revision-2.6/`; reuse it, do not rewrite it), plus `local_demand(...) < 0.9`. Column `hi_accepted4`.
5. Write `final_ceiling.csv` (one row per setting: `draw`, `PRE_EFF_hi`, `POST_EFF_hi`, all arm metrics, `hi_accepted4`). Use `ProcessPoolExecutor(workers)`; usage `python3 final_ceiling.py WORKERS`. Cost ≈ 342 × 5 runs: minutes on 8+ cores, a laptop is fine.

**Summary to report (`final_ceiling_summary.json`, computed over all 342 and over the `hi_accepted4 == 1` subset separately):**
- median and 10th/90th percentile of the gap narrowing in T from removing tutoring (`hi_base_T − hi_notut_T`) vs removing home (`hi_base_T − hi_nohome_T`), and the same in S;
- share of settings where tutoring narrowing > home narrowing;
- median `pre_share + post_share` in `hi_base`;
- count passing the refit;
- the same three numbers from the original ceiling (`final_arms.csv`: `base`, `notut`, `nohome`) side by side, so the change is visible.

## B (optional). Non-uniform priors — no new model runs

Re-weight the existing 20,480 rows (`research/guangzhou-revision-2.6/rev26_results_0_20480.csv`, kept settings only) by importance weights for two alternative priors on every uniform input: symmetric triangular (peak at mid-range) and edge-weighted (Beta(0.5,0.5) on the range). Get each input's range from the sampler `v4.setting` / `draw_rev26`. Report weighted medians of S, S*, T and of the home vs tutoring narrowing, plus effective sample size (Kish) for each prior. New script `final_priors.py`, output `final_priors.json`.

## C (cheap). Places with art and HK routes off

`noroutes` already exists in `final_stages.py`. In a new script `final_noroutes.py` (do not edit `final_arms.py`), run `kw + {'ART_BONUS': 0.0, 'HK_BONUS': 0.0}` on the 342 settings with the same seed and record the same `KEEP` metrics as `final_arms.py`. Output `final_noroutes.csv`.

## Also pending (search, not math)

- Hong Kong births to mainland parents 2007–2009, and Guangzhou's share (sources with URLs).
- Confirm or correct three "not yet checked" figures: r = 0.243 (Liu, Peng & Luo 2020); PISA 2015 ≈18% (state what it measures); sample size in Yang, Tan & Yang (2025).

## Send back (bridge `attach` to `claude`)

New scripts, `final_ceiling_gate.txt`, `final_ceiling.csv`, `final_ceiling_summary.json`, (`final_priors.json`), `final_noroutes.csv`, logs, `sha256sum` of all outputs, and the commit hash. You may commit the new scripts to the branch; keep CSV outputs on the bridge unless Claude asks for them in git.
