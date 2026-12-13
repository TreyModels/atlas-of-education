# Assessment of Yang (2026) and our disagreement with it

Yang, Z. (2026). "Regulating Private Tutoring: Human Capital Formation, Inequality, and Intergenerational Mobility."
*Economies* 14(9), 415. Sources read for this note: `evidence/yang/yang2026.pdf` (via `yang2026_text.txt`, printed page
numbers "N of 32"), the six supplement scripts in `evidence/yang/sup/`, our earlier inventory and docking files, and our
aggregate CFPS export `evidence/cfps/cfps_export_v14.json` (with its read-only source, used only to learn our own
variable definitions). No microdata, no model runs. Written 13 Dec 2026.

## Did we catch a mistake? (plain English)

Very probably yes, on one number, and that number matters to his calibration. Yang reports that 67.8% of Chinese
children aged 12 to 18 took part in private tutoring in 2020. Using what we read as his definition (a tutoring class or
positive tutoring spending, positive household income), the national CFPS gives about 36% (SE 2.5), or about 40-42% once
we allow for children who pay for tutoring without attending a class. Our figures match his in the two other waves we
checked (2016 and 2022). The only wave that disagrees is 2020, the one wave in which the survey skipped the
tutoring-spending question for children who did not attend a class. His shipped code turns that skip into a missing
value and then fills missing tutoring spending with "total education spending minus school spending", which counts
books, transport and other non-fee costs as tutoring. An aggregate run that applies his fallback rule to the CFPS files
(done by the lead, `yang_check/cfps_yang_imputation_check.json`) gives 0.70 in 2020 (0.704 unweighted, the way he
computes it) against his 0.678, and 0.37 in 2022 against his 0.375. So the mechanism is reproduced to within about 2-3
points: a fallback imputation interacting with a 2020 questionnaire routing change. It is not carelessness; the
imputation is a reasonable default that misfires only where the survey skips an item by design. We have not run his own
pipeline on his own sample, so the grade is "probable error", close to confirmed. There is also a confirmed but minor
mismatch between his text and his replication code. Nothing here shows his model is wrong or his policy ranking fails.
His headline ban result depends first on how productive tutoring is (his ω, which he himself treats as the key
uncertainty), and only through recalibration on the participation level. Whether a lower target changes his ban result
is something only a recalibration can show.

## 1. What Yang's paper is

**Question.** How do a tutoring ban, a ban with a black market, and a tutoring tax compare in welfare, mean human
capital, inequality and mobility, when tutoring both builds productive skill and buys relative exam rank (pp. 1-3)?

**Model.** Partial-equilibrium OLG, one parent and one child per household (pp. 4-6). The parent chooses consumption,
saving and tutoring spending p. The child's exam index is `h_exam = h_inh + T(es, p)` and pre-college skill is
`h_pre = h_inh + T(es, ω·p)`, with CES `T(es,x) = A[λ·es^µ + (1-λ)x^µ]^(1/µ)` (eqs. 3-5, p. 4). Admission is a smooth
logistic function of percentile rank in h_exam with assumed thresholds q1 = 0.5, q2 = 0.9 (eq. 7, p. 5; Table 1, p. 8).
Adult human capital is `h_pre·(1+Δ_j) + η_j`. Units are model human capital normalised by the 2010 weighted median
household wage income (p. 8, note 10). No variable is a test score.

**Identification.** There is no causal identification and the paper says so repeatedly (pp. 8-9, 19, 24-26). Parameters
come in three tiers:

| Tier | Parameters | Status | Where |
|---|---|---|---|
| Fixed / assumed | w = 1, r-δ = 0.02, q1 = 0.5, q2 = 0.9, φ = 3.5, a_j = (1, 0.8, 0.6) | Assumptions or scenario values | Table 1, p. 8 |
| Observed | es = 0.1826 (weighted median public-school spending, CFPS 2016-2022) | Observed moment | Table 1, p. 8; `data_processing_submission.py` L806-846 |
| Estimated, then frozen | ω = 0.308, θ = 0.189, σ = 0.653, Δ_j, η_j | Reduced-form regressions, not structural | Table 2, p. 9; R L168-381 |
| Calibrated jointly | β, γ, ρ, A, λ, µ, p0, b | Simulated to match eight targets | Table 3, p. 9; `calibration_pipeline_submission.py` L693-713, L874-880 |
| Simulated | every policy outcome (CEV, h, participation, Gini, mobility) | Model output | Tables 5-9, pp. 11-15 |

The Table 3 pairing of one parameter to one target (e.g. λ with participation) is presentational. All five education
parameters (A, λ, µ, p0, b) are matched jointly to all five education targets, then all eight jointly
(`calibration_pipeline_submission.py` L693-713, L874-880). Tutoring's productivity is therefore identified by revealed
choice: how many families buy, how much they spend, and how steeply admission responds to rank, given an assumed cost
wedge. It is not identified from test-score effects.

**What his conclusions depend on.** (a) ω above all: at ω = 0 the ban's group CEVs are -0.5, +2.2 and -1.8 against -37,
-24 and -26 at the calibrated ω (Table 8, p. 14). He says the pattern across ω is more informative than the point value
(pp. 13, 20). (b) The calibrated tutoring technology (A, λ, µ, p0), which is pinned partly by the participation target.
(c) The assumed admission thresholds and smoothness. (d) For the tax, revenue recycling (Table 6, p. 11). (e) Partial
equilibrium (p. 20). He states (b)-(e) himself; he does not report sensitivity to the participation target.

## 2. Issues, graded

Grades: **confirmed error** / **probable error** / **undocumented, cannot verify** / **defensible choice** / **our
misreading**.

### 2.1 The 2020 participation level (0.678) — **probable error (mechanism reproduced, see 2.2)**

*Claim in his paper.* Fig. 1 and §3.2 (p. 7): participation 0.286 (2014), 0.265 (2016), 0.550 (2018), 0.678 (2020),
0.375 (2022); definition "positive tutoring expenditure or participation in tutoring classes", ages 12-18, positive
household income. Table 3 (p. 9) uses 0.678 as the participation target. The five values and their Ns (2,461 in 2020)
are hard-coded literals (`figure_generation_submission.py` L2211-2240; `table_generation_submission.py` L1934-1965;
`calibration_pipeline_submission.py` L693). No shipped script computes them.

*Our evidence* (`cfps_export_v14.json`, `[wave].national.Y_yang_population_12_18`, survey-weighted, design bootstrap):

| Wave | His value | Ours, class OR child spend > 0 | Class only | Gap in our SEs |
|---|---|---|---|---|
| 2016 | 0.265 | 0.289 (0.014) | 0.166 | 1.7 |
| 2020 | 0.678 | 0.355 (0.025) | 0.352 | 13 |
| 2022 | 0.375 | 0.397 (0.021) | 0.347 | 1.0 |

(keys `class_or_spend.stats.mean`, `class_only.stats.mean`.)

*Routing* (`[wave].national.Y_spend_item_routing_12_18.crosstab_class_by_spend`): in 2020, children who did not attend a
class were skipped on the child tutoring-spending item (about 1,420 coded -8; positive and zero both under 30). In 2022
everyone was asked: among non-attenders 90.5% (weighted) report zero and about 100 (n) report positive spending. Among
2020 attenders, 69.9% report positive spending and 25.8% zero.

*Why we think his 2020 figure, not ours, is off:*

1. **Same items.** His class variable is `wt1` in 2018-2022 (`data_processing_submission.py` L70-77) and his spending
   variable is `wd503r` (L368, L386, L405). Our class item is `wt1` (proxy) / `pt1` (self) and our spending item is
   `wd503r` / `pd503r` (`guangzhou-v1.2/cfps/cfps_calibration.py` spec; export source `extras()`).
2. **Same population.** Ages 12-18, positive household income, national. His 2020 N of 2,461 is close to our 12-18
   base with income (about 2,400 summed over the routing cross-tab rows; 2,210 with a non-missing outcome).
3. **Weighting cannot close the gap.** He uses an unweighted mean (R L449); we weight. But no income quartile reaches
   0.678 in 2020: Q1 0.235, Q2 0.268, Q3 0.350, Q4 0.563 (SE 0.043). Any reweighting across income groups yields a rate
   no higher than the highest group, about 0.56. The same bound rules out household-level versus child-level counting.
4. **Children who pay without a class.** In 2022, about 7.5% (unweighted) to 9.5% (weighted) of non-attenders report
   positive spending. If 2020 non-attenders (64.8% of the sample) behaved alike, our 2020 rate would rise to about
   0.40-0.42. Still far below 0.678.
5. **The broadest item we have overshoots.** "Class OR any family education-and-training spending > 0" (`fp510`,
   family level, includes school fees) gives 0.873 (2020) and 0.860 (2022)
   (`class_or_family_edu_training_spend_positive`). So 0.678 lies between a tutoring-only definition and an
   all-education-spending definition.
6. **The disagreement is confined to the routed wave.** 2016 and 2022 agree within 1-2 SE.
7. **The intensity moves the wrong way for a real boom.** His conditional intensity is 0.090 (2018), 0.035 (2020), 0.054
   (2022). A 2020 participation surge with intensity falling by more than half is what one would see if many low-spending
   non-participants were added to the participant group. COVID-19 could lower spending, but it would also lower
   participation, not raise it to a series high.

*Alternative explanations considered:* COVID-era reporting (affects both of us equally; same items), different age
variable (both use the survey `age`; his sample in 2020 is in practice 12-15 for reasons in 2.6, and our 12-15
class-or-academic rate is 0.349, `T_tutoring_12_15.any`), a different file (his file list, L217-236, is the 2020
release we would expect), pooling (2.3; cannot raise the value above 0.678). None reaches 0.678.

*What would settle it.* The aggregate run proposed here has now been done (2.2). What remains is (a) his own pipeline
on his own sample, or (b) his answer to the question drafted in §5.

### 2.2 Mechanism: imputing skipped tutoring spending as "total minus school" — **probable error (mechanism reproduced from aggregates; not yet run on his code)**

Code path: `harmonize_year()` turns -8 and -1 into missing (`data_processing_submission.py` L418). In R,
`tutor_expenditure_std` is set to `max(total - school, 0)` whenever tutoring spending is missing and both total and
school spending are present (`calibration_estimation_submission.R` L145-151, L159-165). `edu_total` is `wd5total`
("total education spending, past 12 months") and `edu_school` is `wd501b` ("school education spending")
(`data_processing_submission.py` L386, L683-685). The participation rule then counts any positive value
(R L431-434). For a 2020 non-attender who was skipped on tutoring spending but reported other education costs, this
makes them a tutoring participant. In 2022 the tutoring item is answered (mostly zero), so no imputation fires, which
fits the 2022 agreement.

**New evidence (13 Dec, after the first draft of this note).** The lead ran an aggregate-only check that mimics these
steps on the CFPS files (`yang_check/cfps_yang_imputation_check.py`, read but not run by me; output
`cfps_yang_imputation_check.json`). Population: ages 12-18, household income > 0, our build (n about 2,370 in 2020,
2,170 in 2022).

| | 2020 | 2022 |
|---|---|---|
| Non-attenders whose tutoring spending is imputed | 84.3% (about 1,210 children) | 0.2% (under 30) |
| Imputed values that are positive | 73.3% | n/a |
| His rule, missing counted as 0, weighted / unweighted | 0.700 / 0.704 | 0.366 / 0.368 |
| Ours (class or reported spending > 0), weighted / unweighted | 0.355 / 0.358 | 0.397 / 0.386 |
| His published value | 0.678 | 0.375 |

(keys `[year].share_imputed_among_non_attenders`, `share_imputed_positive_among_imputed`, `yang_rule_NA_as_0`,
`ours_class_or_reported_spend`.)

Reading:

- In 2020 his fallback rule turns about 0.73 × 0.84 ≈ 62% of non-attenders into participants, which is enough to move
  0.36 to 0.70. In 2022 it almost never fires, which is why his 2022 figure agrees with ours. This is the
  wave-specific pattern in 2.1, reproduced from the rule itself.
- The remaining 2-3 points (0.704 unweighted against 0.678) are within what different sample construction can do: his
  record merge keeps the self-report row first (2.6), his N is 2,461 against our 2,370, he requires a household weight
  where we require an individual one, and his class item is `wt1` alone where ours also counts any reported tutoring
  type.
- One correction to the check's alternative column. `yang_rule_R_NA_dropped` (0.835 in 2020) treats a row as missing
  whenever tutoring spending is missing or the class item is missing. That is not what R does. In R,
  `(!is.na(t) & t > 0)` is FALSE, never NA, when t is missing, so `tutor_any` is NA only when the class answer is
  missing and spending is not positive (R L431-434). The R-faithful rate therefore lies between 0.700 (those few rows
  counted as 0) and at most about 0.75 (if all of the roughly 160 class-missing rows were dropped as non-participants;
  `Y_spend_item_routing_12_18.crosstab_class_by_spend.class_missing`). The 0.835 figure should not be quoted.
- What it is: a fallback imputation, sensible for genuinely missing answers, interacting with a 2020 questionnaire
  routing change that skips the item by design. The residual it counts as tutoring is all non-fee education spending.
- What it is not yet: confirmation from his own code on his own sample. The Fig. 1 series was produced by a script not
  in the supplement.

The same imputed variable enters the ω regressions (R L345-351 use `tutor_expenditure`). The 2020 wave has the memory
and number-series tests used in his skill index (data_processing L391-392 map `dwr`, `iwr`, `ns_w`), so imputed 2020
"tutoring" spending would enter the numerator regression of ω. 2020 has no maths or word test, so it does not enter the
exam regression. The size of any effect on ω is unknown.

### 2.3 Text says "2020 wave"; shipped code pools 2018-2020 — **confirmed error (replication package, minor)**

Appendix D.3.1 (p. 27): "the benchmark moment is taken from the 2020 wave". `estimate_tutoring_targets()` filters
`year >= 2018, year <= 2020` (R L422-429); so does the income gradient (R L652-659). Given his own wave values (0.550,
0.678), a pooled 2018-2020 rate must lie strictly below 0.678. The shipped code therefore cannot reproduce the published
target. Either the text or the script is stale. By itself this is a documentation fault, not a substantive one, and the
wave frame of the income gradient (0.265) is not stated in the paper at all.

### 2.4 Unweighted participation and intensity, weighted gradient — **defensible choice (minor inconsistency)**

Participation and intensity are plain means (R L449-450); the gradient uses `w_ind_xs` (R L666-670, L703). Unweighted
moments are a common calibration choice. Mixing them is untidy, and by the bound in 2.1(3) it cannot explain the 2020
gap.

### 2.5 "Share of households" versus child-level computation — **defensible choice (wording)**

Table 3's note (p. 9-10) says "share of households". The code is child-level, ages 12-18 (R L422-449). In a model with
one child per household this is the natural data counterpart; the wording is loose.

### 2.6 Merging the self-report and proxy records — **undocumented, cannot verify**

Adult/person records are stacked before child-proxy records and duplicates are dropped keeping the first
(`data_processing_submission.py` L33-34). For a child with both a self-report and a proxy record, the self-report row
is kept and the proxy items (`wt1`, `wd5*`) would be missing unless the person file carries the same names. Our own
build reads `pt1`/`pd503r` from the person file, so the names likely differ. This would shrink and select his
effective sample (16-18-year-olds and self-reporting children drop out of the participation rate through missing
values). It removes rows; it cannot turn zeros into ones. The 2022 agreement suggests the selection is not severe.

### 2.7 NA handling in the "or" — **defensible choice (negligible)**

R's `(NA | TRUE) = TRUE` and `(FALSE | NA) = NA`, with `mean(na.rm = TRUE)` (R L431-449). A child with positive
spending and a missing class answer counts as a participant; one with zero or missing spending and a missing class
answer drops out. That is mildly asymmetric. Children with a missing class answer are about 160 of about 2,400 in 2020
(`crosstab_class_by_spend.class_missing`), so the effect is at most a point or two.

### 2.8 `_to01` recoding of the class item — **our misreading (not an issue)**

`_to01` maps 2 to 0, keeps only 0/1, and sets 8, 9, 96-99, -8, -1 to missing (`data_processing_submission.py` L85-94).
Had CFPS coded "no" as 5, every "no" would become missing. But `wt1` is 0/1 in 2018-2022: our own build keeps only 0/1
and gets a class-only rate of 0.35, not 1.0 (`class_only.stats.mean`). This lead does not hold for the waves at issue.

### 2.9 Data definition broader than the model's — **defensible choice**

Data: class OR spending (R L431-434). Model: spending share > 0 (`calibration_pipeline_submission.py` L477-479). In
2020, 25.8% of class attenders report zero spending (routing cross-tab), so class-only participants count in the target
but cannot exist in the model. A standard simplification; small relative to the 2020 gap.

### 2.10 Does the headline ban effect depend on the 2020 participation level? — **undocumented, cannot verify**

How participation enters: it is one of five joint targets with the tightest tolerance (0.02;
`calibration_pipeline_submission.py` L693-713), in a loss of squared normalised errors (L785-786). Moving the target from
0.678 to about 0.40 is about 14 tolerance units, so (A, λ, µ, p0, b) would all move. Under a ban p = 0, so the exam and
skill increments collapse to `T(es,0) = A·λ^(1/µ)·es`. With his parameters this is 1.148 model units (our arithmetic from
Table 3 values). In our run of his baseline, participants' exam index sits on average 1.26 model units above that, and
the ban lowers mean child human capital from 3.537 to 2.774 (Table 5, p. 11). The size of that drop is fixed by the
calibrated technology. The imputation also bears on the intensity target (0.035): the imputed non-fee spending of reclassified children is
small relative to income, which would pull mean intensity among "participants" down. A lower participation target would
likely require a less valuable or costlier tutoring margin
and would leave fewer households affected, which points to a smaller ban loss. But p0 also moves and the targets are
joint, so the sign and size are not certain without recalibrating his model. He reports sensitivity to ω, θ, σ, q1, q2,
b, φ and a_gap (§§5-6), not to the participation target. His ban result is far more sensitive to ω (Table 8) than
anything we can say about participation.

A related, less technical point: his model's baseline participation by parental group is 0.130 / 0.815 / 0.989 (Table
7, p. 12) and its income gradient misses the data target (0.400 vs 0.265; note 14, p. 30). National CFPS take-up by
income quartile in 2020 runs from 0.235 to 0.563. He discloses the gradient miss himself.

### 2.11 The descriptive trend (boom to 2020, collapse by 2022) — **probable error, as a consequence of 2.1 and 2.2**

§3.2 (p. 7) reads a rise to 67.8% and a fall to 37.5% as a reversal coinciding with Double Reduction and COVID-19. He is
careful to call it descriptive, not causal. If 2020 is inflated by routing, the comparable national series is roughly
flat: about 0.36-0.42 in 2020 against 0.40 in 2022 for ages 12-18, and 0.349 against 0.343 for any class at 12-15
(`T_tutoring_12_15.any`). Academic tutoring at 12-15 fell modestly, 0.251 to 0.224. We have not examined 2018 (0.550);
the jump from 0.265 in 2016 may or may not share the cause.

### 2.12 Converting his tutoring effect into our exam-SD units — **no basis in his paper; any "conversion" would be our error**

His exam and skill indices are model human-capital units, not test scores. ω is a ratio of two coefficients on log
tutoring spending in regressions of z-scored indices (eqs. A8-A13, pp. 24-25; R L317-381); the exam coefficient β_E is
never reported, so even the reduced-form score association per log yuan cannot be recovered from the paper. Nothing maps
T(es,p) to exam standard deviations per tutoring episode. For orientation only: in our run of his published baseline
(`our_docking_of_yang_model/yang_baseline.csv`, N = 10,000), participants' exam index exceeds its no-tutoring value by a
mean of about 1.06 standard deviations of the simulated exam-index distribution (1.8 SD of the ban distribution). That
is a model-internal ratio, inflated by the tutoring term's own contribution to the spread, and it is not a test-score
effect. Our label "Yang-sized" (1.0-1.5 SD in our model's units; `RESULTS_F14R.md` caveats) must stay a label.

### 2.13 Inheritance shock: normal in the paper, Student-t(5) in the code — **confirmed error (paper-code mismatch, minor)**

Eq. 2 (p. 4) says ε ~ N(0, σ²). Both the calibration and policy scripts draw `standard_t(df=5)`
(`calibration_pipeline_submission.py` L47, L321; `policy_simulation_submission.py` L39, L388). Variance is finite either
way; tails differ. Unlikely to matter for his conclusions.

### 2.14 2022 identifier rename — **undocumented, cannot verify (probably harmless)**

The 2022 block renames `fid20` to `fid` (`data_processing_submission.py` L252-255), as for 2020. If 2022 files carry
`fid22`, households that split since 2020 could mismatch. Because his 2022 participation agrees with ours, any effect is
small.

### 2.15 Our reproduction of his baseline — **our side, unresolved (minor)**

Running his unmodified policy script on his published parameters gave baseline participation 0.643
(`our_docking_of_yang_model/yang_dock.json`) against his 0.679 (Table 5). Likely seed or population size (we used
N = 10,000, seed 20251001). Not evidence of an error on his part.

### 2.16 ω, θ, σ as reduced-form devices — **defensible choice, clearly disclosed**

He says plainly that ω, θ, σ and the college premia are benchmark mappings, not causal or structural estimates (pp. 8-9,
19, 24-26, note 12). This is honest and standard.

## 3. What is right and valuable in his paper

- A clear, tractable structure that separates tutoring's positional role (h_exam, rank-based admission) from its
  productive role (h_pre via ω). That is exactly the distinction the shadow-education literature has struggled to make
  operational.
- Endogenous rank: tutoring's value depends on what everyone else buys. Our model shares this logic through fixed seats.
- Unusually candid limits: the tax result depends on revenue recycling (Table 6), the black-market result on assumed
  access costs (pp. 19-20), the ban result on ω (Table 8). He decomposes his own tax result rather than selling it.
- Distributional reporting by group alongside aggregate welfare (Tables 7-9), and the point that a ban can raise
  mobility by compressing outcomes at the top rather than lifting the bottom (p. 12).
- A full replication package, which is what made this check possible. Most papers in this area ship nothing.
- His 2016 and 2022 participation figures agree with ours, which is useful independent confirmation of the national
  levels after Double Reduction.

## 4. How his question differs from ours

| | Yang (2026) | Menefee (2026c) |
|---|---|---|
| Unit | National OLG economy, one child per family | One Guangzhou cohort, 40,000 pupils, 342 settings |
| Outcome | Welfare (CEV), mean human capital, Gini, mobility | Gap in selective placement between able rich and able poor pupils; bias of observational estimates |
| Tutoring effect | Calibrated from choices; can build productive skill (ω) | Swept score increment in exam SD, from the literature; stressed in F14 to 1.5 SD |
| Admission | Smooth logistic in national percentile, assumed thresholds | City rules, quotas, fixed seats, two gates |
| Policy | Ban, ban + black market, tax | Double Reduction as modelled, boarding |
| Data role | Calibration targets | Screening windows plus aggregate checks (F14) |

He asks whether a ban is worth its welfare cost. We ask how much tutoring contributes to an equity gap and how far
observational estimates can be trusted. Neither answers the other's question. His model has no test-score metric, ours
no welfare metric.

## 5. Fairest way to describe the disagreement in print

Wording I would be comfortable having him read:

> Yang (2026) reports national CFPS tutoring participation of 67.8% in 2020 and 37.5% in 2022 among children aged 12 to
> 18. Using what I take to be the same definition (a tutoring class or positive tutoring spending, households with
> positive income), I obtain 39.7% for 2022 and 28.9% for 2016, close to his figures, but 35.5% for 2020. In 2020 the
> survey asked about tutoring spending only for children who attended a class. His replication code fills missing
> tutoring spending with total minus school spending, a sensible default for answers that are genuinely missing. Applied
> to children skipped by the 2020 routing, it counts their other education costs as tutoring. Applying that rule to the
> same national files gives about 70% for 2020 and 37% for 2022, close to his figures in both years. I have not run his
> own pipeline on his sample, and the script that produced his descriptive series is not in the supplement, so this is
> my best reconstruction rather than a confirmed account. The difference matters for calibration targets centred on the
> 2020 level and for reading 2020-2022 as a sharp fall. It does not bear on his central point that the case for a ban
> depends on how much tutoring builds lasting skill.

Avoid: "error", "mistake", "inflated", "careless", "fails to replicate". Use: "I obtain", "a fallback imputation
interacting with a routing change", "my best reconstruction", "matters for".

Draft question to him (for Trey to send, if he wishes):

> Dear Dr Yang, I have been reading your Economies paper with interest and using your supplement, for which many thanks.
> I am trying to reproduce the CFPS participation series in Figure 1. For 2016 and 2022 I get figures close to yours,
> but for 2020 I get about 36% rather than 67.8%. In 2020 the child tutoring-spending item (wd503r) appears to be asked
> only of children who attended a class, with others coded -8. When I apply the total-minus-school fallback in your R
> script to those children, I get about 70%, close to your figure. Could you tell me which script produced the Figure 1
> series, and whether that fallback was applied to the skipped children? I would like to describe your figures
> accurately, and I would be glad to share my aggregate tabulations.

## 6. Bottom line by grade

| Grade | Issues |
|---|---|
| Confirmed error | 2.3 text-code wave frame (minor); 2.13 normal vs t(5) (minor) |
| Probable error | 2.1 the 2020 participation level and 2.2 its mechanism (reproduced from aggregates to within 2-3 points; not yet run on his code); 2.11 the boom-and-collapse reading that rests on it |
| Undocumented, cannot verify | 2.6 record merge; 2.10 ban sensitivity to the target; 2.14 2022 key; effect of the imputation on ω and intensity |
| Defensible choice | 2.4 weighting; 2.5 households vs children; 2.7 NA logic; 2.9 broader data definition; 2.16 reduced-form devices |
| Our misreading / our side | 2.8 `_to01` lead; 2.12 any exam-SD "conversion"; 2.15 our docking gap |

## 7. Grades after adjudication (`out/YANG_ADJUDICATION.md`, 13 Dec)

The independent referee's rulings are accepted where they differ from the grades above:

| Issue | Grade above | Adjudicated grade |
|---|---|---|
| 2.2 the 2020 rule misclassifies skipped non-attenders | probable error | **confirmed** |
| 2.1 published 0.678 is wrong for that reason | probable error | **probable error, close to confirmed** (Fig. 1 script not shipped) |
| Income-gradient (0.265) and intensity targets | gradient not graded; intensity "undocumented" | **probable error**: same rule, pooled 2018-2020 (R L652-731); 2016 intensity also rests partly on imputed values for routed attenders |
| ω construction | undocumented | **probable error, size unknown**: imputed spend on the skill side (2016 and 2020 routed), skill and exam tests from disjoint waves (DP L314-315, L354-355, L391-392 vs L296, L335, L373, L410) |
| 2.14 `fid20` key for 2022 | undocumented, probably harmless | **probable error, low materiality**: our build reads `fid22` for 2022 |
| 2.1 point 3 (weighting bound) | argument as given | conclusion right, argument loose (an unweighted mean also reweights within quartiles); moot, since YC's unweighted rate without imputation is 0.358 |

The referee also raises model points not covered here (hidden `p_min_pos`, c/c' direction, welfare trimming); see the
adjudication. The 2018 value (0.550) remains unchecked. The paper text uses the adjudicated register: the rule's effect
is "clear from his code"; that it produced 0.678 is "very likely but not certain".
