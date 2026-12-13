# Independent referee read: Yang (2026), *Economies* 14(9), 415

Date: 13 Dec 2026. Reviewer: Claude (independent; did not open other files under `out/` or read Menefee 2026c).
Sources read: `evidence/yang/yang2026_text.txt` (PDF text), all six scripts in `evidence/yang/sup/`,
`evidence/cfps/cfps_export_v14.json`, its source script (read only, not run) and the base definitions in
`research/guangzhou-v1.2/cfps/cfps_calibration.py` (read only, not run). The earlier team inventory was used only as a
cross-check. No microdata, no model runs. The one local script I ran (Python arithmetic on Yang's published calibrated
parameters, no data) is at `/private/tmp/claude-501/s/048975553695/scratchpad/yang_T.py`.

Script line numbers: `DP` = `data_processing_submission.py`, `R` = `calibration_estimation_submission.R`,
`CP` = `calibration_pipeline_submission.py`, `PS` = `policy_simulation_submission.py`,
`FG` = `figure_generation_submission.py`, `TG` = `table_generation_submission.py`.

## Plain answer

**Probably yes, on one important number, but it looks like a data-construction slip, not a flaw in the economics.
It is not yet confirmed.**

The 2020 participation rate of 0.678 is the paper's main calibration target and the peak of its Fig. 1 story. Three
things suggest it is an artefact of how the 2020 questionnaire routes the tutoring-spending question, combined with a
fallback imputation in his code:

- In 2016 and 2022 his series is within 2-3 points of ours, which is about what our broader definition and survey
  weights should add.
- In 2020 his figure is 32 points above ours (0.678 against 0.355).
- The gap appears in exactly the wave where the child spending item is skipped for children who did not attend classes.

We cannot settle it without running his pipeline on the microdata. The test that would settle it is simple (see A1).

Does it matter for his conclusions?

- **What survives:** the qualitative policy ranking (tax at least as good as baseline, ban worst) is largely structural.
- **What depends on 0.678:** the magnitudes (ban CEV of -30%, a 22% fall in child human capital), the group incidence
  under the black market, and the "pre-2020 boom, 2022 reversal" narrative.

Several smaller code-text inconsistencies are listed below. Most are of low materiality. One, the mapping from the
regression ratio to ω, pushes in the direction of making bans look less costly.

## 1. Fig. 1 participation series (2014-2022)

### 1a. Can it be reproduced from his code paths?

**No.** The five values are hard-coded literals:

- `FG:2211-2240` (0.286, 0.265, 0.550, 0.678, 0.375; intensities 0.113, 0.125, 0.0901, 0.0350, 0.0541; N values).
- The same literals appear in `TG:1946-1948`.

No shipped script computes a per-wave series. The only function that computes a participation target,
`estimate_tutoring_targets` (`R:422-454`), filters `year >= 2018 & year <= 2020`, so it pools 2018 and 2020. Using the
Fig. 1 Ns, that pooling gives about 0.61, not 0.678; and the pooled intensity cannot be 0.035, since 2018 is 0.090.

The text says the target comes from the 2020 wave (p.27, after eq. A25), and 0.678 equals the 2020 point exactly. So
the text is probably right and the shipped R function is a different version.

**Grade:** undocumented / cannot verify (the replication package is incomplete for Fig. 1 and the participation and
intensity targets).

### 1b. Definition his code implies

Implied by `DP` plus `R:422-454`:

- **Unit:** child-level rows, ages 12-18, household net income > 0 (`R:426-428`). No household collapse and no
  in-school filter.
- **Weights:** none for the participation rate (`R:449`, plain `mean`). The income gradient is weighted by `w_ind_xs`
  (`R:666-670`). The text calls it "the share of households" (p.9), which is a different object.
- **Indicator:** `tutor_any = (tutor_expenditure_std > 0) | (tutor_class_part == 1)` (`R:431-434`).
  - `tutor_class_part` is `wt1` in 2018-2022, `pt1` in 2016 and `wg2` in 2012/2014 (`DP:70-77`).
  - It is recoded to 0/1, and other codes become missing (`DP:85-94`).
  - `wt1` is 0/1 coded in CFPS (our `cfps_calibration.py:150-151` keeps 0/1 and finds substantive values), so the
    `2 -> 0` recode is harmless.
- **Missing values:** `-8` and `-1` become NaN in all variables (`DP:418`).
- **Key step, the fallback imputation** (`R:145-151` and `R:159-165`): if the tutoring expenditure `edu_tutor`
  (`wd503r`) is missing but total education spend (`wd5total`) and school spend (`wd501b`) are present, then
  `tutor_expenditure = max(total - school, 0)`. Any non-school, non-tutoring education spending (books, transport,
  boarding, other) then becomes "tutoring".
- **Monetary units:** real 2010 provincial CPI, OECD-modified equivalence scale, divided by the 2010 weighted median of
  equivalized household wage income (`DP:645-801`).
  - The participation indicator is unit-free.
  - Intensity is an unweighted 1-99% trimmed mean of tutoring spend over household income among participants (`R:438-441`).
- **Coverage risk:**
  - `DP:33-34` concatenates the person file before the proxy file and keeps the first record per `pid`.
  - The 2018-2022 maps use only proxy-file names (`wt1`, `wd503r`, `wd5total`, `wd501b`; `DP:368-410`). Person-file
    respondents aged 16-18 probably carry no class or spend items, so they drop out of the mean as NA.
  - In 2014/2016 the maps use `pt1`/`pd503r`, which exist in both files.
  - So the age coverage may differ by wave. This cannot be verified.

### 1c. Comparison with our aggregates

`[wave]['national']['Y_yang_population_12_18']`: ages 12-18, income > 0, survey-weighted, design-bootstrap SEs.

| Wave | Yang Fig. 1 | Ours: class OR child spend > 0 (`class_or_spend.stats.mean`) | Ours: class only (`class_only`) | Ours: class OR family edu/training spend > 0 (fp510) |
|---|---|---|---|---|
| 2016 | 0.265 | 0.289 (0.014) | 0.166 | 0.900 |
| 2020 | **0.678** | **0.355 (0.025)** | 0.352 | 0.873 |
| 2022 | 0.375 | 0.397 (0.021) | 0.347 | 0.860 |

Ages 12-15, `T_tutoring_12_15.any.stats.mean` (our "any class" measure): 0.208 (2016), 0.349 (2020), 0.343 (2022).
Academic tutoring, `acad.stats.mean`: 0.165, 0.251, 0.224.

### 1d. Routing evidence (`[wave]['national']['Y_spend_item_routing_12_18'].crosstab_class_by_spend`)

| Wave | How the child tutoring-spend item is routed |
|---|---|
| 2020 | Asked of attenders only. Class-yes: 70% positive, 26% zero. Class-no: **n = 1,420 structural skip (-8)**, fewer than 30 answered. |
| 2022 | Asked of everyone. Class-no: zero 90.5% (n = 1,240), positive about 100. Class-yes: 440 positive, 230 zero. |
| 2016 | Inverse routing. Class-no answered (1,730 zero, 310 positive). Class-yes mostly skipped (n = 320). |

Under Yang's code:

- **2022:** class-no children have spend = 0, so no fallback fires. His 0.375 is close to our 0.397.
- **2016:** the skipped rows are class attenders, who count as participants anyway. His 0.265 is close to our 0.289.
- **2020:** every class-no child has `edu_tutor` = NaN, so the fallback `max(wd5total - wd501b, 0)` fires. Any
  residual education spending turns a non-attender into a "participant". To reach 0.678 from a class share of
  0.30-0.40, the residual only needs to be positive for 46-54% of non-attenders. That is very plausible, given that our
  fp510 measure shows about 87% of these children's families report some education or training spending.

The same mechanism predicts what he reports for intensity. Many small residual amounts are added to the participant
pool, so conditional intensity falls from about 12% to 3.5% in exactly the same wave. He reads this as an
"extensive-margin expansion" (p.8). 2018 (0.550) is not in our export; the hypothesis predicts the same routing there.

### 1e. Could our definitions be the ones that differ?

Yes, in small ways. None of them can produce a 32-point shortfall confined to 2020:

1. **Our class indicator is broader.** It counts `wt1` OR any academic (`wt2`, `wt3`, `wt8`) OR non-academic class
   (`cfps_calibration.py:153-158`). His is `wt1` only, so ours should be higher.
2. **Our spend item has more sources.** Proxy `wd503r` first, then self-report `pd503r` (`SOURCE:52-66`). His has
   fewer, so again ours should be higher.
3. **We weight; he does not.** Our weights are `rswt_natcs`. CFPS oversamples five provinces, so weighting can move a
   rate a few points either way.
4. **Our income is per capita** (fincome1 / family size); his is equivalized. This affects only the income > 0 filter,
   which is identical in sign.
5. **We do not impute tutoring as total minus school.**

Items 1-4 explain our being about 2.3 points higher in 2016 and 2022. Only item 5 is a candidate for 2020. If one
argues his broader imputed concept is right, then it is not "tutoring". A non-tutoring spending residual of that kind
would make the 2016 and 2022 numbers far higher (compare fp510 at about 0.86-0.90), and they are not.

**Grade: probable error**: the 2020 (and probably 2018) participation level is inflated by routing plus imputation.
It is not confirmed.

**What would settle it:** in his `panel_clean_processed.csv`, for 2020, ages 12-18, income > 0, tabulate `tutor_any`
by (`tutor_class_part`, `is.na(edu_tutor_real2010_eqpc)`) and count how many `tutor_any == 1` cases come only from the
imputed `total - school`. Repeat for 2018. Our side could add 2018 to the routing cross-tab.

## 2. Do the headline policy conclusions depend on the 2020 level?

### Which parameters it disciplines

- Step 2 and the final joint step fit (A, λ, μ, p0, b) to five moments (`CP:693-713`, `CP:874`). Three of those
  moments come from the affected waves:
  - participation 0.678 (tolerance 0.02, the tightest relative weight);
  - intensity 0.035;
  - the income gradient 0.265 (2018 and 2020 pooled, `R:652-731`).
- Table 3 pairs λ with participation, but the matching is joint, not one-to-one.
- At the corrected level (about 0.36), the old fit's participation error would be about 16 tolerance units (a loss of
  about 250), so the joint solution would have to move substantially.

### What the moment actually pins down

- With μ = 0.519 < 1, the marginal product of tutoring at p = 0 is unbounded: dT/dp is 148 at p = 1e-4 (script).
- The only reason any household chooses p = 0 is the grid gap between 0 and an unreported minimum purchase
  `p_min_pos` = 0.07 (`CP:36`, `CP:158-168`; `PS:35`, `PS:146-156`).
- So the model's participation rate is set by how many households find the lump p = 0.07 (cost 0.131 after the p0
  wedge) worth buying. Matching 0.68 rather than about 0.36 requires tutoring to be more valuable, or cheaper, relative
  to income.
- At the calibrated values, that minimum purchase raises exam human capital by 1.00. This is 1.18 standard deviations
  of the inheritance shock, which is t(5)·σ with SD 0.84. It raises productive human capital by 0.50, about +44% over
  school-only T(es, 0) = 1.15 (script).
- This revealed-preference value of tutoring is the engine of the ban's -30% CEV and of the fall in human capital from
  3.54 to 2.77 (Table 5, p.11).

### What survives a lower target

- The tax ranks at or above baseline by construction, because 0 is in the tax grid (note 16, p.30).
- A strict ban removes a privately valued option. It is costly whenever ω > 0 and tutoring is valued.
- His own robustness to b (Fig. 9, p.19) lowers participation and leaves the ranking unchanged.
- **So the ordering ban < black market < baseline ≤ tax very likely survives.**

### What does not obviously survive

- The size of the ban losses: the "large" in the abstract.
- The tax's welfare gain, whose revenue scales with tutoring spending (Table 6 already shows that the gain is the
  recycling channel).
- The black-market group pattern (0.004 / 0.205 / 0.809, Table 7). This rests on a baseline of 0.130 / 0.815 / 0.989;
  at an overall rate near 0.36 the middle group would look very different.
- Mobility effects.

No reported robustness exercise varies the participation target, p0, λ, A, μ or p_min.

**Grade:** undocumented / cannot verify (material for magnitudes and incidence, probably not for the ranking).

**What would settle it:** recalibrate with the participation target at 0.36 (and the intensity and gradient
recomputed) and rerun Tables 5-7.

## 3. Other issues

| # | Issue | Evidence | Grade | What would settle it |
|---|---|---|---|---|
| B1 | **Fig. 1 "reversal" narrative.** If 2020 is inflated, the national data show no collapse after the Double Reduction. Our 12-15 "any class" is 0.349 in 2020 and 0.343 in 2022; academic tutoring is 0.251 and 0.224; his population is 0.355 and 0.397. He does hedge (p.7: "descriptive ... rather than causal"). | p.7; JSON keys in 1c | probable error (inherits A1) | as for A1 |
| B2 | **Wave of the target.** The text says 2020 only (p.27); the code pools 2018-2020 for participation, intensity and gradient (`R:425`, `R:655`). The gradient's wave is not stated in the paper. | `R:422-454`, `R:652-731` | probable error (in the package; low materiality on its own) | ship the script that produced 0.678 and 0.035 |
| B3 | **ω mapping is not internally consistent.** ω = β_S/β_E is a ratio of semi-elasticities in log p (eq. A13, `R:317-381`). The model applies ω to the level of p inside a concave CES (`CP:276`). With ω = 0.308, the model's own skill/exam semi-elasticity ratio is 0.43-0.51 over p in 0.01-0.4 (about ω^μ = 0.54). To reproduce a ratio of 0.308 requires ω of about 0.15-0.17 (script). The two indices are also z-scored separately, so the ratio compares different units. The direction is toward ω = 0, where bans cost little (Table 8). He does present the full ω range and calls it central (pp.13, 16). | eq. A13 p.25; note 4 p.30; `CP:276`, `CP:324` | probable error (mapping); moderate materiality, partly covered by his ω sweep | indirect inference: simulate the model, run his regression on simulated data, check it returns 0.308 |
| B4 | **Unreported minimum purchase `p_min_pos` = 0.07** governs the whole extensive margin (see section 2). It is absent from the paper and its tables. | `CP:36`, `CP:158-168`; `PS:35`, `PS:146-156` | undocumented (confirmed omission) | report it and show sensitivity |
| B5 | **Inheritance shock is Student-t(5) in the code but Normal in the paper.** Its effective SD is σ·1.29. | eq. 2 p.4; `CP:47`, `CP:321`; `PS:39`, `PS:388` | confirmed error (code-text discrepancy); low to moderate materiality | correct the text or rerun with Normal |
| B6 | **c/c′ direction.** R computes exp(E log c[40-45] − E log c[35-39]), i.e. old/young (`R:640-647`, labelled `consumption_ratio_40_45_vs_35_39`). The paper (A24) and the model moment (`CP:463`, mean c_t / mean c_tt) are young/old. The target 1.058831 (`CP:589`) is matched by the model's young/old 1.065 (I reproduce 1.0647 from the Euler equation). If the target is the R output, it is inverted: young/old would be 0.944, needing β(1+r−δ) > 1. This mainly affects β and the welfare weights. The R also selects individuals aged 35-45, not household heads as the text says. | `R:606-650`; p.27 eq. A24; `CP:589`, `CP:463` | probable error (cannot verify which way the number runs) | print `young_mean` and `older_mean` from his R |
| B7 | **2022 household key.** The 2022 block renames `fid20`, not `fid22`, to `fid` (`DP:252-255`); every other wave uses its own year's id. This looks like a copy-paste slip. It would merge 2022 children to 2020 family ids, which affects household economics, equivalence scales, and households that split or are new. The 2022 values agree with ours within about 2 points, so the impact may be small. | `DP:252-255` vs `DP:230-233` | probable error (code), materiality unknown | check whether the 2022 famconf/famecon files carry `fid20`, and merge rates |
| B8 | **Unit of observation and weights.** The data rate is an unweighted child-level mean. The text says "share of households". The model has one child per household. The gradient is weighted while the level is not. | p.9-10; `R:449`, `R:666` | undocumented (low materiality) | state the definition |
| B9 | **Data vs model participation definition.** The data count any class (including arts or interest classes, and zero-spend attenders) or any positive yuan. The model counts p ≥ 0.07 of exam-relevant tutoring. | p.7, p.27; `CP:477-479` | defensible simplification, but it widens the gap | report an academic-only series |
| B10 | **Education share: median target vs mean model moment.** Data 0.106 is a weighted median (`R:596-600`); the model computes a mean (`CP:462`). | p.27 | probable error (moment mismatch), low materiality | compute both on the same statistic |
| B11 | **Mixed units in the human capital target.** Mean human capital 3.493 is individual non-equivalized labour income (`DP:800-801`, `R:518-543`). Model income is household income, and e_s and intensity are equivalized household amounts. | Table 3; A, p.28 | undocumented / defensible as a proxy | state and test |
| B12 | **Welfare sample.** The CEV uses income ≥ e_s and drops the lowest 1% of utility separately in each scenario (`TG:217-233`, `TG:253-279`). Groups are re-cut on each scenario's own human capital quantiles (`TG:235-251`), and comparisons are across steady states. None of this is in Appendix B. With ρ = 2.39 the low-utility tail weighs heavily in mean U. | Appendix B p.23 | undocumented | rerun with no trimming and fixed groups |
| B13 | **National vs regional.** All claims are national and he does not claim regional validity (pp.19-20). Labelling his numbers as Guangzhou would be our error, not his. | p.20 | defensible (a critic's misreading if alleged) | none |
| B14 | **Identification of the tutoring effect.** The exam-effect level comes from revealed preference, not causal evidence. The implied effect is large (about 1.2 inheritance-shock SDs for the minimum purchase) compared with the "limited or heterogeneous" effects he cites (p.2). The endogeneity of ω is clearly disclosed (p.8, note 12, p.19). | section 2; pp.8-9, 19 | defensible choice, but the implied magnitude is unreported | report the implied exam effect in SD units |

## 4. What is solid and valuable

- **The model** separates exam-relevant from productive tutoring and uses endogenous rank-based admission. Writing the
  positional channel down explicitly is a real contribution.
- **Candour about the tax result.** Table 6 shows the tax's welfare gain comes from revenue recycling, not from the
  price channel. Many authors would not volunteer this.
- **Treatment of ω.** It is treated as central, with the full 0-1 range reported (Table 8, Fig. 4). The policy ranking
  is stated as conditional throughout (abstract; pp.3, 19).
- **Black-market access ordering.** It is labelled as an assumption, with a sweep of the access gap (Table 9).
- **Sharing.** He shared the code, so these checks were possible at all.
- **Fit to other waves.** His 2016 and 2022 participation numbers agree with our independent aggregates within about
  2-3 points, which supports his general data handling.

## 5. Graded summary

| Issue | Grade |
|---|---|
| A1. 2020 (and likely 2018) participation inflated by routing plus total−school imputation | probable error |
| A2. Fig. 1 and the targets are not reproducible from the shipped code | undocumented / cannot verify |
| A3. Policy magnitudes and incidence depend on 0.678; the ranking largely does not | undocumented / cannot verify |
| B1. Post-2021 "reversal" narrative | probable error |
| B2. Wave of the target (text vs code) | probable error (package) |
| B3. ω mapping | probable error |
| B4. Hidden minimum purchase | undocumented |
| B5. Student-t shock vs Normal | confirmed error (documentation) |
| B6. c/c′ direction | probable error |
| B7. `fid20` used for 2022 | probable error |
| B8. Unit of observation and weights | undocumented |
| B9. Participation definition, data vs model | defensible |
| B10. Median vs mean education share | probable error (minor) |
| B11. Mixed income units | undocumented / defensible |
| B12. Welfare trimming and groups | undocumented |
| B13. National vs regional | defensible (critic's misreading if alleged) |
| B14. Identification of the tutoring effect | defensible, magnitude unreported |

Not done: the Atlas Bridge was not read or posted to, to keep this read independent and per the task's no-posting rule.
