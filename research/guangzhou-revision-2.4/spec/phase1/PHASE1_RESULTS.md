# Revision 2.4 Phase 1 results (spec-aligned runs)

Run 4 December 2026 on the AutoDL server (container quota 12 CPUs; `nproc` reports 96), Python 3.10.8,
NumPy 2.2.6, pandas 2.3.3. Code is the frozen branch `claude/trusting-cori-i0tk4y` (commit `196a76e`); no
.py file was edited on this branch. Every number below is copied from a saved output file
(`summary_full.json`, `summary_big.json`, `sobol_summary.json`, `scaling_check_all.csv`) in this folder.

Scope note: the sweep computes six model versions in one pass. Only **baseline** (Revision 2.3) and **v24**
(the 3 December changes: charater-trait learning weight; post-gate tutoring allowed to be harmful) match
Trey's Revision 2.4 spec. The other four columns (`floor_only_`, `boardtal_only_`, `full_`) came from switches
since judged mis-specified and are labelled **"superseded: switch mis-specified"**. They are kept here for
traceability only and are not interpreted below. (The corrected floor/boarding switches are Phase 2,
`research/guangzhou-revision-2.4/spec/` on branch `claude/guangzhou-2.4-spec-switches`.)

---

## 1. In plain English

**1. Do the 3 December changes move the main fairness findings?**
Among the 708 settings that pass the 0.90 admission screen and were accepted in the baseline, the median
paired change in *how richer and poorer students with the same entrance score compare* (1.00 = equal) was
**+0.0033**; across settings the 5th–95th percentile range was **−0.0399 to +0.0509**. For *the same score and
the same ability*, the median change was **+0.0068** (−0.0579 to +0.0765). In the model these changes are small
and centred close to zero; they do not overturn the headline fairness findings.

**2. Which of the three new ideas matters most?** Not answered here. Those three columns come from the
superseded switches and are excluded from interpretation (see the scope note). The corrected versions are
Phase 2.

**3. Are the changes bigger than chance?**
- With **5 fresh groups** of pupils, the median setting-level change was **0.0058**, while the typical
  within-setting spread of that change across groups was **0.0149** — the change is smaller than the
  difference between two random groups of pupils.
- With **50 fresh groups**, the median change was **0.0055**, the within-setting spread **0.0165**, and the
  mean change exceeded twice its standard error in **85.3%** of settings. So the *average* direction is
  reasonably consistent, but any single pair of pupil groups can move the number by more than the change
  itself.
- With the **real cohort size (151,000 pupils, 10 groups)**, the median change was **0.0055**, the
  within-setting spread **0.0098**, and the mean change exceeded twice its standard error in **78.7%** of
  settings. Same reading.
- In short: the 3 December changes are small and their sign is mostly consistent in the average, but they are
  not larger than cohort-to-cohort chance variation for any one setting. The plain reading is "a small
  positive central shift, not a decisive effect".

**4. Does the admission screen matter?**
| Screen threshold | Settings simulated | Baseline-accepted | Median change, same-score | Median change, same-score-and-ability |
|---|---|---|---|---|
| 0.80 | 17,398 | 619 | +0.0041 | +0.0071 |
| 0.85 | 18,803 | 678 | +0.0033 | +0.0068 |
| 0.90 | 19,710 | 708 | +0.0033 | +0.0068 |
| 0.95 | 20,205 | 727 | +0.0037 | +0.0069 |
| none | 20,480 | 735 | +0.0034 | +0.0069 |

The threshold changes how many settings are admitted but not the qualitative answer: the median shift stays
between +0.003 and +0.004 on the same-score comparison. The 0.90 guard is not driving the findings.

**5. Is the scaling flaw big enough to worry about?**
On all 735 accepted settings the gaokao scaling proxy differs from the zero-tutoring version by a median
**−0.000009** (5th–95th percentile **−0.0034 to +0.0034**); the relative difference is **−0.000006**
(−0.0026 to +0.0025); the share of pupils whose academic-track membership changes has median **0.65%**
(0.07%–1.6%). This is small; the scaling convention is not distorting the headline comparisons.

**6. Which five assumptions drive the results most?**
Formal variance ranking (first-order and total shares; full description in the technical appendix):

- *Same-score comparison:* early-advantage fade (total share 0.227), self-productivity / compounding (0.173),
  continuing family input (0.156), exam-day noise (0.147), junior teacher-quality inequality (0.132).
- *Same-score-and-ability comparison:* continuing family input (0.473), uneven teacher quality (0.150),
  exam-day noise (0.131), early-advantage fade (0.088), self-productivity (0.086).

The quicker one-way ranking in `summary_full.json` agrees on the same families of drivers (fade,
self-productivity, noise, teacher inequality, and the talent-wealth link), so the two methods tell the same
story. The designed sweeps of the two superseded switches rank far down the list (total shares 0.0002–0.003),
so excluding them from interpretation does not change the ranking.

*Design check:* the top-five total-share intervals for both the same-score and the same-score-and-ability
comparisons do **not** overlap heavily (e.g. same-score: 0.213–0.241, 0.165–0.181, 0.148–0.164, 0.139–0.154,
0.126–0.138), so the 4,096-base design was adequate and the 8,192 rerun was not needed. The sum of first-order
shares is 0.962 for the same-score comparison (inside the 0–1.2 sanity guide) but 1.325 for the
same-score-and-ability comparison, 1.266 for the overall gap and 1.349 for the richer-pupils' share — slightly
above the guide, which points to estimator noise or strong interactions for those outcomes; read their
individual shares as approximate.

**7. Fact checks (step 8 of the handoff).**

*(a) Executable line count of `research/guangzhou-revision-1.6-home-input/gz_v5.py`.*
Command: `python3 /tmp/count_gz.py research/guangzhou-revision-1.6-home-input/gz_v5.py` where the script
parses the module with `ast`, drops the module docstring, blank lines and comment-only lines, and counts the
rest.
- On this branch (`196a76e`): total 332 lines, 6 blank, 42 comment-only, 9 module-docstring → **275
  executable**.
- At commit `32849bd` (`git show 32849bd:research/guangzhou-revision-1.6-home-input/gz_v5.py`, same command):
  total 318, 6 blank, 41 comment-only, 9 module-docstring → **262 executable**.
- The supplied methodology draft says "271 lines of executable code". That matches neither count; at the
  Revision 2.3 commit the file had 262 executable lines, and the 4 December edits brought it to 275.

*(b) The 183-equation inventory.* **No file listing 183 reference equations exists in the repository.**
`git grep -n "183"` returns only incidental matches (hex digests, unrelated numbers, other documents). The
only 183-related content is the paper's Appendix B summary in `public/guangzhou-explorer/paper.html`
("Appendix B. The inventory mapping in summary"), which gives counts by section and class (26 + 68 + 11 + 78
= 183), lists the 26 class-A equation numbers and the 11 class-C items, and points to the math/code page.
The full 183-entry taxonomy is summarised there, not stored as a separate list; it was **not found** as a
file.

*(c) What `PARAMETER_PROVENANCE.md` marks as sourced vs assumed.* The register's audit column uses four
grades. For institutional inputs it marks as **reported source or informant (not independently checked)**:
- the zhibiao share (`ZHIBIAO`: "2026 rule: at least 50% (official)");
- the non-local seat cap (`QUOTA`: "2026 rules: 8–15% core districts, 8–18% outer, 8–20% from 2027
  (official)");
- the boarding share (`BOARD_SHARE`: "2026 public inventory beds / plan = 0.846 (official)");
- the cohort size (`COHORT`: "official figure", 151,000; used only when real school structure is on);
- reported academic-track places (`ACAD_PLAN`: "official figure", 101,720; same condition).
Everything else institutional is marked **guess / design choice** or **implementation choice**, including the
academic-seat share (`ACAD`, an informant estimate), the zhibiao score floor (`ZB_FLOOR`: the 2026 rules
require a floor, but its level is an assumption), class re-banding (`REBAND`, informant), tutoring take-up and
effect sizes, and all behavioural parameters. The register itself warns that a named citation is not a
measurement of the coefficient, and that its last column is a triage, not a completed source audit.

---

## 2. Technical appendix

### Environment
| Item | Value |
|---|---|
| Server | AutoDL `region-42.seetacloud.com`, container `autodl-container-bbbc11ba52-be6be596` |
| CPU quota | 12 CPUs (`cpu.cfs_quota_us` 1,200,000 / period 100,000); `nproc` reports 96 host CPUs |
| RAM / disk | 375 GB / 50 GB free on `/root/autodl-tmp` |
| Python / NumPy / pandas | 3.10.8 / 2.2.6 / 2.3.3 |
| Workers | `W=10` for Phase 1 (12 CPUs total) |
| Branch / base commit | `claude/trusting-cori-i0tk4y`, commit `196a76e` (working tree copied to the server; no .py edits) |

### Gates
- **Gate 1** (`test_defaults_reproduce.py 400`): `checked 400 settings; PASS`
  (numpy 2.2.6 reproduces the Revision 2.3 and 2.4 exploratory values exactly; tolerance 1e-9).
- **Gate 2** (from `summary_full.json`):
  - `check_baseline_vs_2.3_max_abs_diff` = 0.0 for all five checked outcomes (< 1e-9) — PASS;
  - `check_v24_vs_exploratory_max_abs_diff` = 0.0 for all three checked outcomes (< 1e-9) — PASS;
  - `nonfinite`: all 30 counts are 0 — PASS;
  - `by_screen["0.9"].accepted.baseline` = **708** — PASS.

### Runs and wall times (logs in `logs/`)
| Step | Command | Wall time |
|---|---|---|
| Task A shard 0 | `full_sweep.py 0 5120 10` | 303 s |
| Task A shard 1 | `full_sweep.py 5120 10240 10` | 309 s |
| Task A shard 2 | `full_sweep.py 10240 15360 10` | 311 s |
| Task A shard 3 | `full_sweep.py 15360 20480 10` | 315 s |
| Merge | `merge_full.py` | `merged 20480 draws, no errors` |
| Task B, 5 cohorts | `repeat_cohorts.py 10` | 110 s (715 settings, 6 arms incl. baseline k=0) |
| Task B, 50 cohorts | `repeat_cohorts.py 10 50 40000` | 1,092 s |
| Task B, full cohort | `repeat_cohorts.py 10 10 151000` | 814 s |
| Task D, scaling | `scaling_check_all.py 10` | completed 735 |
| Summarise | `summarize_full.py` + `summarize_big.py` | ~10 min (bootstrap in the importance ranking) |
| Sobol part A | `sobol_run.py 4096 0 90112 10` | 917 s |
| Sobol part B | `sobol_run.py 4096 90112 180224 10` | 901 s |
| Sobol analyse | `sobol_analyze.py 4096` | finalised `sobol_summary.json` |
| Total Phase 1 wall | 01:42 → 03:18 CST | ≈ 96 min |

### Sweep design
20,480 draws × six paired arms (baseline, v24, `floor_only`, `boardtal_only`, `compinv_only`, `full`) on the
original cohort seeds; 0.90 local-demand screen applied afterwards, with 0.80/0.85/0.95 also reported.
`baseline` reproduces Revision 2.3 exactly; `v24` reproduces the 3 December exploratory run exactly.

### Formal importance ranking (Sobol, Saltelli/Jansen; 4,096 base rows × 44 runs = 180,224 runs)
42 swept inputs, one fixed group of 40,000 pupils for every run. First-order = input alone; total = input
including interactions. Top totals:

| Rank | Same-score comparison | same-score-and-ability comparison |
|---|---|---|
| 1 | early-advantage fade 0.227 | continuing family input 0.473 |
| 2 | self-productivity/compounding 0.173 | uneven teacher quality 0.150 |
| 3 | continuing family input 0.156 | exam-day noise 0.131 |
| 4 | exam-day noise 0.147 | early-advantage fade 0.088 |
| 5 | junior teacher-quality inequality 0.132 | self-productivity/compounding 0.086 |

Sum of first-order shares: 0.962 (same-score), 1.325 (same-score-and-ability), 1.266 (overall able gap),
0.580 (poorer able pupils reaching a selective university), 1.349 (richer able pupils reaching one).
The three values above the 0–1.2 guide are reported as approximate (interactions/estimator noise).

**Caveat on the Sobol step.** It was run with the shipped `sobol_run.py`/`sobol_design.py`, as the job
instructed. That design varies **all 42 swept inputs of the full model, including the two superseded switches**
(`TUT_FLOOR`, `BOARD_TAL`, plus `COMP_INV`), so it is a ranking for that combined configuration, not a
baseline-versus-v24-only design. A strictly baseline/v24 Sobol would require a code change, which is out of
scope (run-only). The superseded switches rank 32nd, 37th and 41st of 42, so the ranking is not materially
driven by them.

### Files in this folder
- `summary_full.json` — Tasks A–E summaries, screen thresholds, quick importance ranking, checks, SHA-256.
- `summary_big.json` — 50-cohort and full-cohort-size repeat summaries.
- `sobol_summary.json` — formal importance ranking.
- `scaling_check_all.csv` — 735 accepted settings, scaling proxy and track-change share.
- `repeat_results.csv`, `repeat_results_K50_N40000.csv`, `repeat_results_K10_N151000.csv` — cohort repeats.
- `full_results.csv` — all draws × six arms (49.4 MB; committed because it is under the 50 MB release
  threshold).
- `sobol_N4096_0_90112.csv`, `sobol_N4096_90112_180224.csv` — raw Sobol runs.
- `logs/` — every run log.
- `SHA256SUMS.txt` — checksums for all of the above.

### Gate command list (reproductive)
```bash
cd research/guangzhou-revision-2.4/full
python3 test_defaults_reproduce.py 400
python3 full_sweep.py 0 5120 $W; python3 full_sweep.py 5120 10240 $W
python3 full_sweep.py 10240 15360 $W; python3 full_sweep.py 15360 20480 $W
python3 merge_full.py
python3 repeat_cohorts.py $W; python3 repeat_cohorts.py $W 50 40000; python3 repeat_cohorts.py $W 10 151000
python3 scaling_check_all.py $W
python3 summarize_full.py
python3 summarize_big.py
python3 sobol_run.py 4096 0 90112 $W
python3 sobol_run.py 4096 90112 180224 $W
python3 sobol_analyze.py 4096
```

---

## 2b. Battery addendum — 100 fresh cohorts

After the main Phase 1 publication, a final robustness battery re-ran the 715 screened accepted settings on
**100 fresh groups of pupils** (40,000 pupils each), instead of 5 or 50. Compared with the earlier repeats:

| 3 December changes (baseline vs v24) | Median setting-level change | Within-setting SD | Mean change beyond 2 SE | Settings with positive mean |
|---|---|---|---|---|
| same-score comparison | +0.0051 | 0.0166 | 89.4% | 60.1% |
| same-score-and-ability | +0.0085 | 0.0263 | 87.0% | 61.7% |

This is consistent with the 5-, 50- and full-size-cohort results above: the central shift stays small and
positive, roughly 90% of settings show a mean change beyond twice its standard error, but the shift remains
smaller than the spread between two random groups of pupils. The superseded `full` arm is also included in
the output for traceability but is not interpreted. Files: `battery/` (logs and checksums),
`summary_big.json` (updated), and the release asset `repeat_results_K100_N40000.csv.gz` (54 MB raw, >50 MB
commit threshold).

## 3. What this does not show

> These are sensitivities of a stylized model with guessed ranges. Acceptance by the three screening windows is not empirical validation. The intervals describe variation across parameter settings, not statistical confidence. Nothing here is calibrated to CFPS or CEPS, and nothing here should be quoted as a fact about Guangzhou.

The four columns labelled "superseded: switch mis-specified" are not evidence for or against the 2.4 spec
ideas; their replacement is Phase 2. The Sobol ranking is for the combined full-model configuration described
above, not a baseline-versus-v24-only ranking. All numbers are model outputs on synthetic pupils.
