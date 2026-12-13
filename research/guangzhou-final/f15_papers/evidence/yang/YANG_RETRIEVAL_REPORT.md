# Yang (2026) — Source-Verification and Retrieval Report

**Target.** Yang, Z. (2026). "Regulating Private Tutoring: Human Capital Formation, Inequality, and Intergenerational Mobility." *Economies* 14(9): 415. MDPI. Published 17 September 2026. DOI 10.3390/economies14090415.

**Scope.** Everything below was verified against files already in this directory. No network retrieval was performed, no page was re-fetched, and no CFPS microdata was opened (the restricted `.dta` inputs are named in code but absent from the workspace, as intended).

---

## 1. File inventory and integrity

| File | Bytes | SHA-256 | Status |
|---|---|---|---|
| [`yang2026.pdf`](yang2026.pdf) | 4,217,602 | `22b3e80e17f6b3a76638051f2484a8ad4bae530f8a9bab713aa058766cb21732` | Verified; 32 pages, text layer present |
| [`yang2026_text.txt`](yang2026_text.txt) | 97,986 | `1ecae38e59a902cb59603638ffacc668e4d70633aedf1e8ad15a3cf571d37e1e` | Verified; full-text extraction used for line-level quoting |
| [`economies-14-00415-s001.zip`](economies-14-00415-s001.zip) | 55,187 | `3e5f4e1d9fbdcd15ee6c46dacbc076a08b1d066e217f8e89bdf2510330f73299` | Verified; 6 members |
| [`sup/calibration_estimation_submission.R`](sup/calibration_estimation_submission.R) | 21,134 | `b71d01d91ba7cbcc3977f8e9eeb34ce5e4d15f73f9de3fa64ddf69076cc0cd5d` | Present |
| [`sup/calibration_pipeline_submission.py`](sup/calibration_pipeline_submission.py) | 45,192 | `f3bed722c4868fdb3fb8470fa2c95ac8ade5758cc76f9addf71dff913e3ac626` | Present |
| [`sup/data_processing_submission.py`](sup/data_processing_submission.py) | 31,439 | `fbe8a64e702a9de1d125b1af17c86a931286337103afd06dc95f9f3d5c07b3bf` | Present |
| [`sup/figure_generation_submission.py`](sup/figure_generation_submission.py) | 74,467 | `591b2b3093cee004babebb139de6c2bfd4dee202ad861f5c3715c025165a0b28` | Present |
| [`sup/policy_simulation_submission.py`](sup/policy_simulation_submission.py) | 30,233 | `202c91021b82b4bb66bf0fad5c75415d5d5c3bdcfd58c718150e834122841072` | Present |
| [`sup/table_generation_submission.py`](sup/table_generation_submission.py) | 60,926 | `a9b277179c8dc177f29b1df254ed71db649714b6be8a89cc71ffc1a124baeec1` | Present |

Each of the six scripts in `sup/` is byte-identical (SHA-256, per member) to its counterpart inside the zip. Zip members carry Aug–Sep 2026 timestamps and 263,391 uncompressed bytes total.

**Licence.** The article is published under **Creative Commons Attribution (CC BY) 4.0**, confirmed on PDF p.1: "© 2026 by the author. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license." Reuse with attribution is permitted; the supplement inherits the article's licence and carries no separate terms in the zip. All quoted values remain the author's.

---

## 2. Method

1. `shasum -a 256` on every file; zip members hashed individually and compared to `sup/`.
2. Every grepped constant was located in the code (not trusted from grep): the enclosing function was read end-to-end, plus the call site in the solver.
3. Paper claims were located in the text and **re-verified against PDF page objects** with `pypdf` (page index → printed "N of 32"), so every page citation below is checked rather than inferred from the extraction order.
4. All six scripts were read for other data-derived numbers; the R file was read in full because it holds the only definitions of the estimated parameters.
5. No number was recomputed from microdata (impossible without the restricted files); every "observed" value is reported as published, with its code path where one exists.

---

## 3. Verification of the six grepped constants

### 3.1 `omega = 0.308160` — CONFIRMED as value and location; partly wrong as stated

| Item | Verified |
|---|---|
| Code | `calibration_pipeline_submission.py:L39` `omega = np.float32(0.308160)`; comment block header L38 "externally estimated / fixed" |
| Definition source | `calibration_estimation_submission.R:L317–381`, `estimate_tutoring_productivity` |
| Formula | `omega = beta_skill / beta_exam`, each the OLS coefficient on `log_p` (L372–377) |
| Indices | exam = mean of within year–age z-scores of **math** and **word** (L320–329); skill = mean of z-scores of **forward digit span, backward digit span, immediate memory, delayed memory** (L322–338) |
| Regressions | `exam_index ~ log_es + log_p + age + gender + urban + provcd` and the same for `skill_index` (L363–370); `provcd` is a factor, so province FE are real (L121) |
| Controls | age, gender, urban, province FE. No income control, no household FE, no school FE |
| Sample | **ages 6–15**, finite index and expenditures, all pooled waves (L343–358) |
| Zero handling | zeros replaced by one tenth of the smallest strictly positive value before logs (L98, L352–353) |
| Units | ratio of semi-elasticities (SD units of index per log yuan) — **not** a ratio of elasticities, because the outcomes are z-scores, not logs |
| Usage | fixed input, never estimated inside the model: `ces_school_tutoring(es_total, omega * p_grid, ...)` L276 and `omega * p_star` L324, i.e. tutoring enters skill production as `ωp` (eq. 4, p.5) |
| Paper | Table 2, p.9 ("Tutoring conversion rate in skill formation", 0.308); §D.2.1, pp.24–25, eq.(A13); endnote 12, p.30 |

**Correction to the brief's hypothesis.** It is a ratio of *coefficients* (conditional associations of log tutoring expenditure with each index), not a ratio of elasticities; and it is a frozen reduced-form input, not a calibrated structural parameter. The paper explicitly disclaims causal/structural reading (p.25, p.19–20).

### 3.2 `theta_inh = 0.189` — CONFIRMED; auxiliary target, not a structural ability parameter

| Item | Verified |
|---|---|
| Code | `calibration_pipeline_submission.py:L45` `theta_inh = np.float32(0.189)` |
| Definition source | `calibration_estimation_submission.R:L215–256`, `estimate_inheritance` |
| Regression | `edu_years_z ~ h_parent_z + gender + urban + provcd + cohort`, weighted by `w_ind_xs` (L240–244) |
| Standardization | `scale()` on child `edu_years` and on parent `edu_years` — **unweighted** z-scores, while the regression is weighted (L236–237) |
| Parent measure | `h_parent = max(edu_years)` over all observations of the parent `pid`; parent = `coalesce(pid_f, pid_m)` (father if present, else mother) |
| Sample | child **age 25–35**; finite child and parent education; positive weight (L222–234) |
| Waves | pooled 2010–2022 (no year filter) |
| Usage | not matched — enters as a constant: `hinh_mean = theta_inh * hp_gpu` (L240) |
| Paper | Table 2, p.9 ("Intergenerational persistence", 0.189, "Parent–child regression"); §D.2.2, pp.25–26, eq.(A14)–(A16); caveat p.26 ("does not isolate a biological or pre-investment endowment") |

So: standardized parent→adult-child completed-education persistence, ages 25–35, national, pooled waves. It is an **auxiliary calibration target**, not a structural inherited-ability parameter, and its companion σ = 0.653 is the weighted RMS residual of the same regression (L246–253).

### 3.3 `0.678` and `0.375` — CONFIRMED value; 2020 and 2022; the 0.375 never enters calibration

| Item | Verified |
|---|---|
| Code | `calibration_pipeline_submission.py:L693` `tutor_part_rate_data = 0.678`; `0.375` appears only at `figure_generation_submission.py:L2224` and `table_generation_submission.py:L1948` |
| What 0.678 is | the **2020** row of the CFPS descriptive series; Table 3 "Data" column, p.9 |
| What 0.375 is | the **2022** row of the same series; Figure 1, p.7; text: "fallen sharply to 37.5%" |
| Age band | **12–18** (Fig. 1 note p.7; §D.3.1 p.27) |
| Definition | positive tutoring expenditure **or** participation in a tutoring class — i.e. *any* private tutoring; subject-based tutoring is not distinguished |
| Geography | national CFPS sample, urban + rural |
| Waves | 2014, 2016, 2018, 2020, 2022 (2010 and 2012 excluded: endnote 9, p.30) |
| How 0.375 enters the code | purely as a plotting/table literal in the descriptive figure and descriptive table; **no** model, target, or validation use |
| Is the 2020–22 decline implied anywhere? | In Figure 1 and one sentence of §3.2 (p.7). It is never used as a target, never compared with the ban scenarios (which produce 0.000 and 0.342), and never converted into a policy effect |
| Units | share of children (0–1); no SE |

**Blocker on the producing code.** §D.3.1 (p.27) says the benchmark moment is the 2020 wave, and 0.678 equals the 2020 descriptive value. But the only shipped function that computes a participation target (`R:L422–455`) filters `year >= 2018 & year <= 2020`; pooled with the Fig. 1 values (0.550 / 0.678) that cannot return 0.678, and the same filter cannot return its companion intensity 0.035 either (2018 intensity is 0.0901). The script that produced 0.678 and 0.035 is **not in the supplement**, and the weighting of the descriptive series cannot be established from the files.

### 3.4 `0.265416` — CONFIRMED; a participation gradient (not expenditure), and not quintiles

| Item | Verified |
|---|---|
| Code | `calibration_pipeline_submission.py:L697`; counterpart `calc_income_gradient_tutoring_participation`, L503–563 |
| Definition | mean participation in the **top two of five equal-width income bins** minus the bottom two, i.e. `0.5(Part_G4 + Part_G5) − 0.5(Part_G1 + Part_G2)` (eq. A26, p.27) |
| Bins | five **equal-width** bins spanning the 1–99% trimmed income range — *not* population quintiles |
| Income measure | equivalized real household **net income**, standardized by the 2010 weighted median household wage income |
| Estimator | weighted by `w_ind_xs` (R L666–670) |
| Sample | **2018 + 2020 pooled**, ages 12–18, income > 0 (R L653–659) |
| Paper wave statement | none — the paper gives only eq.(A26); the 2018–2020 frame exists only in the code |
| Units | probability difference (0.265 ≈ 26.5 pp) |
| Usage | `JOINT_TARGETS[4]`, tolerance 0.06 (L699–713); the model overshoots to 0.400 (Table 3, p.9; endnote 14, p.9 admits the poor fit) |

It is a **participation** gradient, not an expenditure gradient, and it is not a top-vs-bottom-quintile contrast.

### 3.5 `0.035` — CONFIRMED; a conditional expenditure share of income, not hours and not per-capita intensity

| Item | Verified |
|---|---|
| Code | `calibration_pipeline_submission.py:L694` `tutor_intensity_data = 0.035` |
| Definition | `E[p / y | p > 0]` — tutoring expenditure over household income among participating households (eq. A25, p.27) |
| Units | share of household income (0.035 = 3.5%) |
| Estimator | unweighted mean of 1–99% trimmed participant shares; class-only participants with missing expenditure are dropped (R L438–441) |
| Sample | 2020 wave per §D.3.1 p.27 (the R function's 2018–2020 filter conflicts with the reported value — see §3.3) |
| Usage | `JOINT_TARGETS[1]`, tolerance 0.01; matched by µ; the model gives 0.031 (Table 3, p.9) |

Neither hours nor a per-participant amount: a ratio to income, hence scale-free and dimensionless.

### 3.6 `0.588` — CONFIRMED; a probability gap, not a regression coefficient

| Item | Verified |
|---|---|
| Code | `calibration_pipeline_submission.py:L696` `delta_HL_data = 0.588`; model counterpart L491–499 |
| Definition | `Pr(college | exam index ≥ Q80) − Pr(college | exam index ≤ Q20)` (eq. A27, p.28) |
| Exam index | average of within year–age z-scores of math and word scores (R L458–465) |
| College | `edu_highest ≥ 5` (junior college or above), max over the person's waves (R L482–489) |
| Sample | all pooled waves; exam at ages 6–18 and in school; college for the **same `pid`** at age ≥ 22 (R L468–499) |
| Estimator | weighted 20th/80th quantiles and weighted conditional means (L495–505) |
| Units | percentage points (0.588 = 58.8 pp); no SE, no regression |
| Usage | `JOINT_TARGETS[3]`, tolerance 0.05; model gives 0.563 (Table 3, p.9) |

It is an admission/score **sensitivity gap** measured by cell means, not the slope of an admission regression, and it is not a causal return to exam performance.

---

## 4. Page verification

Printed page numbers were checked with `pypdf` against the PDF page objects: Table 1 → p.8; Table 2 and Table 3 → p.9; Table 4 → p.10; Table 5 and Table 6 → p.11; Table 7 → p.12; Table 8 → p.15; Table A1 → p.22; Appendix C → pp.23–24; Appendix D.2.1 (ω) → pp.24–25; Appendix D.2.2 (θ, σ) → pp.25–26; Appendix D.3.1 (targets) → pp.26–28; Appendix D.3.2 (procedure) → p.28; Figure 1 and the 67.8/37.5 sentence → p.7; endnotes 9–14 → p.30. No citation in this report or in the inventory was taken from a page the PDF does not confirm.

---

## 5. Seven candidate leads (the only quantities worth carrying forward)

| # | Value | Exact location | Observed / fitted | Eligibility as external target | Recommended use |
|---|---|---|---|---|---|
| 1 | **0.678** | Table 3 "Data" col., p.9; Figure 1, p.7; `calibration_pipeline_submission.py:L693`; definition §D.3.1 p.27 | Observed (national CFPS 2020, ages 12–18) | **Conditional.** Object matches a participation share exactly; defects: national not Guangzhou; includes class-only participants that the model cannot produce; producing script not shipped | Pre-ban participation anchor for a *national* benchmark run, then reweighted to Guangzhou's urban/income composition. Do not label it a Guangzhou target |
| 2 | **0.375** | Figure 1, p.7; §3.2 p.7; `figure_generation_submission.py:L2224`; `table_generation_submission.py:L1948` | Observed (CFPS 2022, 12–18) | **Weak.** Confounded by COVID-19 *and* the Double Reduction; paper calls it descriptive and non-causal; never used as a target | Context and a loose upper bound on the extensive-margin effect of a ban (0.678→0.375). Not a BAN_RED estimate |
| 3 | **0.265416** | Table 3, p.9; eq.(A26) p.27; `R:L652–728`; `calibration_pipeline` L697 | Observed (CFPS 2018+2020, 12–18, weighted) | **Best candidate.** Dimensionless probability difference; definition reproducible line by line; no unit or scaling ambiguity | PRE_SLOPE prior for the participation–income gradient; the paper's own model fails on it (0.400 vs 0.265), so it is a genuine out-of-sample discipline rather than a tautology |
| 4 | **0.035** | Table 3, p.9; eq.(A25) p.27; `calibration_pipeline` L694 | Observed (CFPS 2020, participants 12–18) | **Conditional.** Unweighted trimmed mean; wave frame conflicts with the shipped R function; class-only participants excluded | Intensive-margin diagnostic only (auxiliary validation, no parameter of its own in the target schema) |
| 5 | **0.588** | Table 3, p.9; eq.(A27) p.28; `R:L456–516`; `calibration_pipeline` L696 | Observed (CFPS 2010–2022 pooled, pid-linked) | **Conditional.** Well-defined probability gap; but it embeds national college capacity and a cross-wave pid link | Sorting/admission diagnostic for the Guangzhou sim, after re-anchoring the college-attendance level to Guangdong admission rates. Not a causal return to exam rank |
| 6 | **0.308160** | Table 2, p.9; eq.(A13) pp.24–25; `R:L317–381`; `calibration_pipeline` L39 | Estimated (regression coefficient ratio) | **No.** Not a moment; ratio of observational semi-elasticities; denominator level unpublished | Borrowed assumption for PRE_EFF as a relative weight, with the paper's ω ∈ {0, 1} sensitivity band. Never validate a Guangzhou model against it |
| 7 | **0.189** | Table 2, p.9; eq.(A15)–(A16) pp.25–26; `R:L215–256`; `calibration_pipeline` L45 | Estimated (weighted regression coefficient) | **No.** Bundles genetics, family investment, institutions; ages 25–35; unweighted z-scoring | Borrowed assumption for HOME (intergenerational persistence), with the paper's θ ∈ [0.15, 0.23] band. Not an external target |

---

## 6. What was verified, and what was not found

**Verified (definition traced from paper statement to code line and back):** ω; θ; σ; the five internal targets (participation, intensity, mean human capital, ΔHL, income gradient); the three preference targets; Δ_j and η_j; es; q1, q2, φ, a_j; the descriptive 2014–2022 series; the wave/file map; the merge and monetary construction; the solver's use of each parameter; Table 3's joint (not one-to-one) matching.

**Not found, with the exact blocker:**

| Missing item | Blocker |
|---|---|
| Script that computes 0.678 and 0.035 | Not in the zip; the shipped function pools 2018–2020 and cannot produce either value |
| Weighting of the descriptive series | No code path; `CFPS_TUTORING_DESCRIPTIVE` / `cfps_trend` are literals |
| Any standard error, CI, or test statistic | None reported in Tables 1–9 or the appendices; scripts write point estimates only (`calibrated_parameters.csv`, `calibration_targets.csv`, neither shipped) |
| Level of β_exam (ω's denominator) | Never printed; only the ratio is stored |
| Composition of Table 4's data column | Not computed by any shipped script; sample frame unstated |
| Participation by school stage | Paper reports only the 12–18 aggregate |
| Tutoring hours / time | No such variable constructed anywhere |
| Expenditure quantiles or variance | Only the conditional mean share is reported |
| Post-ban gradient, post-ban effectiveness, wealth/talent measures, SES→skill slope | No such estimates exist in the paper or the code |
| Observed enrollment rates or admission cutoffs | q1/q2 are stated benchmark assumptions; Table A1 shares are simulated |
| Guangzhou / Guangdong anything | The strings do not occur in the paper; all moments are national |

---

## 7. Residual risks for downstream use

1. **Definitional drift is the main hazard**, not the numbers: "participation" in Table 3's note is described as a *household* share while Fig. 1 and the code measure *children* aged 12–18. A simulation matching one will not match the other when households contain several eligible children.
2. **Three digit collisions exist** and each pairs an observed object with a different one: 0.375 = 2022 participation (observed) vs baseline income Gini (simulated); 0.265 = 2016 participation (observed) vs income gradient 0.265416 (observed); 0.035 = 2020 conditional intensity (observed) vs baseline upward mobility 20→80 (simulated). Any table that pools this paper's numbers must key on the object name, never on the digits.
3. **All matches are joint.** Table 3's Parameter↔Target columns imply one-to-one identification that the code does not implement (five targets, five parameters, one quadratic loss; then eight and eight). Treating any single parameter as "identified by" its printed target would misstate the method.
4. **No causal claims are supported.** The paper itself flags endogeneity of tutoring expenditure, selection into education, and the confounded 2022 decline. Nothing in these files identifies a policy effect.

---

*Local-only verification. No network sources. No CFPS microdata accessed. Files written: this report, [`YANG_INVENTORY.md`](YANG_INVENTORY.md), [`moments_crosswalk.csv`](moments_crosswalk.csv).*
