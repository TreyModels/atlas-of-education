# Yang (2026) — Verified Inventory: Data, Model, and Every Reportable Number

**Paper.** Zixiao Yang, "Regulating Private Tutoring: Human Capital Formation, Inequality, and Intergenerational Mobility", *Economies* **2026**, 14(9), 415. Published 17 Sep 2026. Affiliation: Graduate School of Economics and Business, Hokkaido University. Licence: CC BY 4.0 (verified on PDF p.1). DOI: 10.3390/economies14090415.

**Purpose of this file.** Establish, from the local PDF and supplement only, (a) what the data are, (b) what the model is, and (c) the epistemic status of every number the paper reports. Companion files: [`moments_crosswalk.csv`](moments_crosswalk.csv) (48 candidate validation/calibration quantities) and [`YANG_RETRIEVAL_REPORT.md`](YANG_RETRIEVAL_REPORT.md) (provenance, verification log, 7-row lead table).

**Type vocabulary used below and in the CSV**

| Type | Meaning |
|---|---|
| OBS | Raw survey moment computed from CFPS microdata (or a fixed statistic measured from data). Legitimate observation. |
| EST | Reduced-form regression estimate computed from CFPS, then frozen as a model parameter. An estimate, not a survey moment, and not a structural primitive. |
| SIM | Model output (calibrated or simulated). **Never an observation.** |
| ASM | Assumption, normalization, or benchmark scenario value. Not estimated from any data. |
| INIT | Numerical initialization choice in the solver. Not data, not a parameter of interest. |
| DER | Derived arithmetically from reported numbers (stated explicitly where used). |

Page numbers are the printed journal pages (`N of 32`), verified against the PDF page objects with `pypdf` (see retrieval report §4).

---

## 1. Files and provenance

| File | Bytes | SHA-256 | Role |
|---|---|---|---|
| [`yang2026.pdf`](yang2026.pdf) | 4,217,602 | `22b3e80e17f6b3a76638051f2484a8ad4bae530f8a9bab713aa058766cb21732` | Publisher PDF, 32 pages, CC BY 4.0 |
| [`yang2026_text.txt`](yang2026_text.txt) | 97,986 | `1ecae38e59a902cb59603638ffacc668e4d70633aedf1e8ad15a3cf571d37e1e` | Extracted text, all pages |
| [`economies-14-00415-s001.zip`](economies-14-00415-s001.zip) | 55,187 | `3e5f4e1d9fbdcd15ee6c46dacbc076a08b1d066e217f8e89bdf2510330f73299` | MDPI supplement, 6 scripts |
| [`sup/calibration_estimation_submission.R`](sup/calibration_estimation_submission.R) | 21,134 | `b71d01d91ba7cbcc3977f8e9eeb34ce5e4d15f73f9de3fa64ddf69076cc0cd5d` | Builds targets and estimates (definitions live here) |
| [`sup/calibration_pipeline_submission.py`](sup/calibration_pipeline_submission.py) | 45,192 | `f3bed722c4868fdb3fb8470fa2c95ac8ade5758cc76f9addf71dff913e3ac626` | Model solver + internal calibration |
| [`sup/data_processing_submission.py`](sup/data_processing_submission.py) | 31,439 | `fbe8a64e702a9de1d125b1af17c86a931286337103afd06dc95f9f3d5c07b3bf` | CFPS 2010–2022 harmonization |
| [`sup/figure_generation_submission.py`](sup/figure_generation_submission.py) | 74,467 | `591b2b3093cee004babebb139de6c2bfd4dee202ad861f5c3715c025165a0b28` | Figures (incl. Fig. 1 descriptive series) |
| [`sup/policy_simulation_submission.py`](sup/policy_simulation_submission.py) | 30,233 | `202c91021b82b4bb66bf0fad5c75415d5d5c3bdcfd58c718150e834122841072` | Scenario engine |
| [`sup/table_generation_submission.py`](sup/table_generation_submission.py) | 60,926 | `a9b277179c8dc177f29b1df254ed71db649714b6be8a89cc71ffc1a124baeec1` | Tables (incl. hardcoded CFPS descriptive series) |

The six scripts in `sup/` are byte-identical to the six members of the zip (SHA-256 checked member-by-member).

**Restricted input, not present and not accessed:** `CFPS_DATA_ROOT` (default `<PROJECT_ROOT>/data`) containing `CFPS2010-2022/CFPS20xx/…dta` and `CPI by province.csv`. No CFPS microdata file exists in this workspace; every data-derived number below is reproduced from the paper or read off the code path, never recomputed.

---

## 2. Data

### 2.1 Waves and source files (`data_processing_submission.py` L112–L252)

| Wave | Family config | Family econ | Adult / person | Child / child proxy |
|---|---|---|---|---|
| 2010 | `ecfps2010famconf_nat072016.dta` | `ecfps2010famecon_201906.dta` | `ecfps2010adult_201906.dta` | `ecfps2010child_201906.dta` |
| 2012 | `ecfps2012famconf_092015.dta` | `ecfps2012famecon_201906.dta` | `ecfps2012adult_202505.dta` | `ecfps2012child_201906.dta` |
| 2014 | `ecfps2014famconf_170630.dta` | `ecfps2014famecon_201906.dta` | `ecfps2014adult_201906.dta` | `ecfps2014child_201906.dta` |
| 2016 | `ecfps2016famconf_201804.dta` | `ecfps2016famecon_201807.dta` | `ecfps2016adult_201906.dta` | `ecfps2016child_201906.dta` |
| 2018 | `ecfps2018famconf_202008.dta` | `ecfps2018famecon_202101.dta` | `ecfps2018person_202012.dta` | `ecfps2018childproxy_202012.dta` |
| 2020 | `cfps2020famconf_202306.dta` | `cfps2020famecon_202306.dta` | `cfps2020person_202306.dta` | `cfps2020childproxy_202306.dta` |
| 2022 | `cfps2022famconf_202410.dta` | `cfps2022famecon_202410.dta` | `cfps2022person_202410.dta` | `cfps2022childproxy_202410.dta` |

Note the naming break: 2010–2016 are `e…adult` / `e…child`; 2018–2022 are `…person` / `…childproxy`. Province CPI is read from `CPI by province.csv` (L722).

### 2.2 Construction

1. **Stacking**: adult + child records concatenated, `drop_duplicates(subset="pid", keep="first")` (L33–34). Household id attached from the family-configuration file, then household economics merged on `fid` (L52–57). Output is an individual-level pooled repeated cross-section with household variables attached — so a household's education expenditure is replicated on every member row.
2. **Tutoring indicators** (L67–109): binary `tutor_class_part` from year-specific class variables (2012/2014 `wg2`; 2016 `pt1`; 2018–2022 `wt1`) and `tutor_school_part` from school-based variables (2016 `pt2`; 2018–2022 `wt2`). No 2010 class variable. Codes 8/9/96/97/98/99/−8/−1 set missing; 2 recoded to 0.
3. **Monetary variables** (Appendix C, pp.23–24; code L722–L800): province CPI chain-linked to 2010 = 100; OECD-modified equivalence scale `1 + 0.5·(extra adults) + 0.3·(children <16)`; then normalized by the **weighted median of 2010 household wage income** (`scale_main`). All `*_real2010_eqpc` variables are divided by this scale to give `*_std`.
4. **Expenditure decomposition** (R L136–166): `school_expenditure` = reported school expenditure, else `edu_total − edu_tutor` (floored at 0); `tutor_expenditure` symmetric. So the two inputs to the ω regressions are sometimes residual-derived rather than directly reported.
5. **Public education spending** `es = 0.1826` (data_processing L806–846): weighted median of `edu_school_real2010_eqpc_std` among households where **all** children are in public school (`edu_public` min = max = 1) and expenditure > 0, pooled over 2016–2022.
6. `panel_clean_processed.csv` is the single export consumed by the R estimation script (`CALIBRATION_DATA_PATH`).

### 2.3 Sample restrictions actually used

| Moment / estimate | Restriction in code | In paper |
|---|---|---|
| Tutoring participation & intensity target | `year >= 2018 & year <= 2020`, `age 12–18`, income > 0 (R L422–429) | "benchmark moment is taken from the **2020 wave** for children aged 12–18" (p.27); Fig. 1 note: 12–18, positive income (p.7) |
| Participation/intensity descriptive series | Hardcoded 2014–2022 arrays (figure L2211–2246; table L1934–1972); no computing code shipped | 12–18, positive income, 2014–2022; 2010/2012 excluded (endnote 9, p.30) |
| Income gradient | `year >= 2018 & <= 2020`, age 12–18, income > 0, 1–99% trimmed, 5 equal-width bins, weighted (R L652–728) | p.27 eq.(A26); wave frame **not** stated in the paper |
| Admission sensitivity ΔHL | all waves; exam at age 6–18 & in school; college at age ≥22 for the same `pid`; weighted (R L456–515) | p.28 eq.(A27); wave frame **not** stated |
| θ, σ | age 25–35, parent = father else mother, `max(edu_years)` per parent pid, weighted by `w_ind_xs` (R L215–256) | p.25–26, eq.(A14)–(A17) |
| ω | age 6–15, finite index and expenditures; two separate OLS (R L317–381) | p.24–25, eq.(A8)–(A13) |
| Δ_j, η_j | employed, age 25–55, positive labor income, weighted (R L168–213) | p.26, eq.(A18)–(A22) |
| Saving rate | household-year, positive income & consumption, consumption ≤ income, 1–99% trim | p.27 eq.(A23) |
| Education share | age 12–18, in school, income > 0, income 5–95% trim, share 1–99% trim, weighted median | p.27 |
| c/c′ | heads 35–45, log consumption 1–99% trim | p.27 eq.(A24) |
| Mean human capital | employed, age 22–60, positive income, 1–99% trimmed mean of log income | p.28 |

"National" means the CFPS national sample (urban + rural, all provinces) in every case. **There is no city-level or provincial estimate anywhere in the paper** (no occurrence of "Guangzhou" or "Guangdong" in the text).

### 2.4 Descriptive series (Fig. 1, p.7; §3.2, p.7–8)

| Wave | Participation | Conditional intensity | N |
|---|---|---|---|
| 2014 | 0.286 | 0.113 | 3,103 |
| 2016 | 0.265 | 0.125 | 2,865 |
| 2018 | 0.550 | 0.0901 | 2,986 |
| 2020 | 0.678 | 0.0350 | 2,461 |
| 2022 | 0.375 | 0.0541 | 2,454 |

These five rows are **hardcoded literals** in the figure and table scripts. No shipped script computes them from microdata, and the estimation script's own participation function (pooled 2018–2020) cannot reproduce 0.678 or 0.035 (see §6). Their weighting is therefore not reconstructable from the files.

---

## 3. Model structure (brief)

Partial-equilibrium OLG, heterogeneous households, one parent and one child per generation.

- **Preferences** (§2.1, p.4): CRRA over parent consumption today and tomorrow plus altruism weight γ on child consumption; β discount factor; ρ CRRA; 1/ρ = EIS.
- **Income**: `y = w·hp·ξ`, ξ log-normal with σ_y = 0.25 (`calibration_pipeline` L61, L242–252).
- **Inheritance** (eq. 2, p.4): `h_inh = θ·h_parent + ε`, `ε ~ N(0, σ²)` in the paper. **Code uses Student-t with 5 d.f.** (`eps_df = 5`, L47; `cp.random.standard_t(df=eps_df)` L321). This is a paper–code discrepancy in the shock distribution (variance is finite either way, but tails differ).
- **Pre-college human capital** (eq. 3–5): `h_exam = h_inh + T(es, p)`; `h_pre = h_inh + T(es, ω·p)`; `T(es,x) = A[λ·es^µ + (1−λ)·x^µ]^(1/µ)` (code L140–146).
- **Admission** (Appendix A.2): percentile rank κ of `h_exam` against a reference distribution; three-track probabilities from a two-threshold logistic in κ with thresholds q1, q2 and smoothness b (code L148–156); π renormalized. Track j ∈ {0,1,2}.
- **Post-college** (code L283–289, L351–354): `h_child = A_u·h_pre·(1 + Δ_j) + η_j·noise`, A_u = 1.
- **Tutoring choice**: p on a grid {0} ∪ [0.07, 0.60], cost = p·(1 + p0) in the baseline; ban = grid {0}; ban + black market = p·(1 + p0 + φ·a_j) with φ = 3.5 and a_j = (1, 0.8, 0.6); tax = p·(1 + p0)(1 + τ). (policy_simulation L204–232.)
- **Equilibrium**: iterate the human-capital distribution to a fixed point; reference exam distribution updated with weight α_ref = 0.1 (L337).
- **Calibration** (Appendix D.3.2): Step 1 (β, γ, ρ) to saving rate, education share, c/c′; Step 2 (A, λ, µ, p0, b) to participation, intensity, mean h, ΔHL, income gradient; Step 3 all eight jointly (`JOINT8_TARGETS`, L874). θ, σ, ω, Δ_j, η_j are **fixed inputs**, never optimized.
- **Initialization** (INIT, not data): `hp_parent ~ lognormal(0.05, 0.4)`; `jp_parent` thirds 50/40/10%; `hexam_ref ~ N(5,1)` sorted (L76–86). N0 = 4,000 (env-overridable).

---

## 4. Numerical inventory

### 4.1 Internally calibrated parameters and their targets — Table 3, p.9 (SIM parameters, OBS/SIM targets)

| Parameter | Value (code) | Target moment | Data | Model | Type of target |
|---|---|---|---|---|---|
| β | 0.84412301 | Saving rate | 0.422 | 0.420 | OBS / SIM |
| γ | 0.62733618 | Education expenditure share | 0.106 | 0.119 | OBS / SIM |
| ρ | 2.38847978 | c/c′ | 1.058831 | 1.065 | OBS / SIM |
| A | 16.13835442 | Mean child human capital | 3.493 | 3.537 | OBS / SIM |
| λ | 0.61297529 | Tutoring participation rate | **0.678** | 0.679 | OBS / SIM |
| µ | 0.51933245 | Tutoring intensity | **0.035** | 0.031 | OBS / SIM |
| p0 | 0.8726899 | Income gradient in participation | **0.265416** | 0.400 | OBS / SIM |
| b | 0.29626305 | Admission sensitivity | **0.588** | 0.563 | OBS / SIM |

Targets are in `calibration_pipeline_submission.py` L587–L601 (preferences) and L693–L713 (education). Loss = sum of squared normalized deviations (L629–630, L785–786). The Table 3 parameter↔target pairing is **presentational**: all five education targets are matched jointly to all five parameters (and in Step 3 all eight targets to all eight parameters, L874–L880), so no single target identifies a single parameter.

### 4.2 Parameters disciplined by estimation — Table 2, p.9 (EST, frozen inputs)

| Parameter | Value (paper) | Code value | Empirical discipline | Location |
|---|---|---|---|---|
| ω | 0.308 | 0.308160 | Ratio of tutoring associations: exam index vs skill index | Table 2 p.9; §D.2.1 pp.24–25 |
| θ | 0.189 | 0.189 | Parent–child regression in completed education | Table 2 p.9; §D.2.2 pp.25–26 |
| σ | 0.653 | 0.6534557 | Residual dispersion of that regression | Table 2 p.9; §D.2.2 p.26 |
| Δ0 | 0 | 0.0 | Normalization | Table 2 p.9 |
| Δ1 | 0.714 | 0.714 | Wage regression, junior college | Table 2 p.9 |
| Δ2 | 0.974 | 0.974 | Wage regression, bachelor+ | Table 2 p.9 |
| η0 | 0.887 | 0.887 | Within-group residual SD, `delta_sd[0]` | Table 2 p.9 |
| η1 | 1.320 | 1.32 | Within-group residual SD | Table 2 p.9 |
| η2 | 1.470 | 1.47 | Within-group residual SD | Table 2 p.9 |

### 4.3 Externally fixed and benchmark parameters — Table 1, p.8

| Parameter | Value | Source given | Type |
|---|---|---|---|
| w | 1 | Normalization | ASM |
| r − δ | 0.02 | Government bond yields | ASM |
| es | 0.1826 | CFPS 2016–2022 weighted median public-school spending | OBS |
| q1 | 0.5 | "Benchmark value" | ASM |
| q2 | 0.9 | "Benchmark value" | ASM |
| φ | 3.5 | Scenario value | ASM |
| a0, a1, a2 | 1, 0.8, 0.6 | Scenario values | ASM |

### 4.4 Non-targeted observed moment — Table 4, p.10 (OBS data vs SIM model)

| | P10 | P20 | P30 | P40 | P50 | P60 | P70 | P80 | P90 |
|---|---|---|---|---|---|---|---|---|---|
| Data (OBS) | −0.991 | −0.821 | −0.654 | −0.476 | −0.276 | −0.046 | 0.248 | 0.666 | 1.415 |
| Model (SIM) | −1.023 | −0.824 | −0.648 | −0.463 | −0.251 | −0.001 | 0.318 | 0.728 | 1.375 |

Units: standardized income (real, equivalized, divided by the 2010 weighted median household wage income). Sample frame for the data column (waves, ages, weighting) is not stated; no shipped script computes it.

### 4.5 Simulated policy outputs (all SIM — no observational counterpart)

| Object | Value | Location |
|---|---|---|
| CEV, baseline / ban / ban+BM / tax | 0.000 / −30.141 / −16.587 / 1.292 | Table 5, p.11 |
| Mean child human capital, same four | 3.537 / 2.774 / 3.153 / 3.522 | Table 5, p.11 |
| Participation, same four | 0.679 / 0.000 / 0.342 / 0.661 | Table 5, p.11 |
| Intensity, same four | 0.031 / 0.000 / 0.024 / 0.031 | Table 5, p.11 |
| Income Gini, same four | 0.375 / 0.381 / 0.384 / 0.375 | Table 5, p.11 |
| Upward mobility 20→80, same four | 0.035 / 0.110 / 0.058 / 0.030 | Table 5, p.11 |
| CEV, tax with / without recycling | 1.292 / −2.194 | Table 6, p.11 |
| Tax rate / revenue / contribution | 0.06 / 0.007 / 0.183 (0.176 with recycling) | Table 6, p.11 |
| Track shares (no college / non-selective / selective) | 0.481 / 0.264 / 0.255 (baseline) | Table A1, p.22 |
| ω-variant outcomes | ω ∈ {0, 0.308, 1} | Table 8, p.15 |
| θ robustness grid | {0.15, 0.17, 0.19, 0.21, 0.23}, reference 0.189 | figure L423, L2352 |

**Three numeric collisions to guard against** (all distinct objects that share digits):

| Value | Object A | Object B | Risk |
|---|---|---|---|
| 0.375 | 2022 participation rate (OBS, Fig. 1 p.7) | baseline income Gini (SIM, Table 5 p.11) | A simulated inequality statistic can be mistaken for an observed participation moment |
| 0.265 | 2016 participation rate (OBS, Fig. 1 p.7) | income gradient in participation 0.265416 (OBS, Table 3 p.9) | Two *different observed* moments; the gradient is not "the 2016 participation rate" |
| 0.035 | 2020 conditional intensity (OBS, Table 3 p.9) | baseline upward mobility 20→80 (SIM, Table 5 p.11) | A simulated mobility statistic can be mistaken for an observed spending share |

### 4.6 Absent from the paper (NOT FOUND)

Participation by school stage; tutoring hours/time; tutoring-expenditure quantiles or variance; post-ban income gradient; post-ban/underground tutoring effectiveness; any wealth or talent measure; parental-SES→child-skill slope; observed college enrollment rates or admission cutoffs (q1/q2 are assumptions); level of the exam semi-elasticity (denominator of ω); standard errors or confidence intervals for anything; any Guangzhou/Guangdong estimate.

---

## 5. Exact mapping code: moment → parameter

| Moment | Code that computes the model counterpart | Code that consumes it |
|---|---|---|
| participation | `calc_education_moments`, `part_rate = mean(p_share > 0)` (L479) | `JOINT_TARGETS[0]` (L699) |
| intensity | trimmed mean of `p_share` among positives, `p_share = (1+p0)p/income` (L477–485) | `JOINT_TARGETS[1]` |
| mean_h | `mean(h_child)` (L489) | `JOINT_TARGETS[2]` |
| ΔHL | college rate above exam-z Q80 minus below Q20 (L491–499) | `JOINT_TARGETS[3]` |
| income gradient | top-2 minus bottom-2 of 5 equal-width income bins, 1–99% trim (L503–563) | `JOINT_TARGETS[4]` |
| θ | not simulated — used directly: `hinh_mean = theta_inh * hp` (L240) | fixed input |
| ω | not estimated in the model — applied as `ces_school_tutoring(..., omega * p_grid, ...)` (L276) and `omega * p_star` (L324) | fixed input |
| es | fixed public input in `T(es, ·)` and in the budget (L222, L262) | fixed input |

The mapping is therefore: **θ and ω are not matched moments at all** — they enter as constants. Only the five `JOINT_TARGETS` are matched, and they are matched jointly.

---

## 6. Verified internal inconsistencies (relevant to any reuse)

1. **ω is a ratio of coefficients, not of elasticities.** Both regressions use the same regressor `log p`; the dependent variables are z-scored indices (not logged). ω is therefore a ratio of semi-elasticities in SD units per log yuan. Calling it an elasticity ratio would be wrong.
2. **ω's denominator level is unreported.** Only `β_S/β_E = 0.308` is published. Without `β_E` the tutoring effect cannot be converted into score units, so ω cannot be used as an effect size — only as a relative weight.
3. **θ is an auxiliary reduced-form coefficient, not an inherited-ability parameter.** The paper says so explicitly (pp.9, 26, 19–20); it bundles family investment and institutions, and the z-scoring is unweighted while the regression is weighted.
4. **Wave-frame conflict on the participation and intensity targets.** §D.3.1 (p.27) says the benchmark moment is the **2020 wave**; the shipped R function (L422–429) filters **2018 ≤ year ≤ 2020**. With the Fig. 1 wave values (0.550 in 2018, 0.678 in 2020) that pooled filter cannot return 0.678, nor 0.035 for intensity (0.0901 in 2018). The reported values equal the 2020 wave values exactly. Either the text is authoritative and the R filter is stale, or the value was produced by code not included in the supplement. Blocker: the script that produced 0.678/0.035 is not in the files.
5. **Participation definition is broader than the model's.** Data: positive tutoring expenditure **or** class participation (R L431–435). Model: positive tutoring **expenditure** only (L479). Class-only participants count as participants in the data target but cannot exist in the model.
6. **Intensity is unweighted and drops participants with missing expenditure** (finite `tutor_share` only, R L438–441); class-only participants whose reported spending is zero enter the mean as zeros. It is a trimmed unweighted mean, not a weighted moment.
7. **Unit of observation.** Fig. 1 and the targets are child-level (12–18); Table 3's note calls participation "the share of households". The two are not the same object when households contain several 12–18-year-olds.
8. **Inheritance shock distribution.** Paper: normal. Code: Student-t(5) (L47, L321).
9. **No standard errors anywhere**, and no clustering despite repeated observations of the same `pid` across waves in the θ and ΔHL samples.

---

## 7. Bearing on an independent Guangzhou school-sorting microsimulation

- Every observed moment here is a **national** CFPS moment for 2010–2022. None is Guangzhou- or even Guangdong-specific. Guangzhou is richer, more urban, and has a different school-admission regime, so each level moment transports with an unknown bias; gradients and ratios transport better than levels.
- The **best-transporting objects** are dimensionless: the participation–income gradient (0.265) and the admission-sensitivity gap (0.588). Both are differences in probabilities, both are defined precisely enough to reproduce in a Guangzhou simulation, and both can be re-estimated on a Guangzhou sample if one is ever obtained.
- The **worst-transporting objects** are levels tied to the national income distribution: participation 0.678, intensity 0.035, mean human capital 3.493, the standardized income deciles.
- **θ and ω must be borrowed, not validated.** They are estimated coefficients that the paper itself refuses to call structural (pp.9, 19–20, 25); they can only enter a Guangzhou model as priors with the paper's own sensitivity ranges (θ ∈ [0.15, 0.23], ω ∈ [0, 1]).
- The paper itself sets the transfer condition: "the numerical effects should not be extrapolated directly without recalibration to local institutional and educational conditions" (§7, p.20). Read this as explicit permission to treat its moments as priors and explicit refusal to let them stand as Guangzhou targets.
- The **0.678 → 0.375 decline is not a policy effect estimate.** The paper says the reversal coincides with both the Double Reduction policy and COVID-19, and is descriptive only (p.7). It can bound the plausible range of a ban's extensive-margin effect but cannot identify BAN_RED, and the paper never compares it to its own ban scenarios (which give 0.000 and 0.342).

---

*Compiled from local files only. No network sources used. No CFPS microdata accessed. No file outside `atlas-discovery/reports/gz-cfps/yang/` was created or modified.*
