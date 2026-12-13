# Adjudication: Yang (2026) reviews, the imputation check, and the 2026c text

Date: 13 Dec 2026. Adjudicator: Claude, the author of `out/YANG_REVIEW_independent.md`, so I am adjudicating my own
review against the other analyst's.

**Read for this note** (no scripts run, no microdata):

- `out/YANG_ASSESSMENT.md` (the other analyst's assessment);
- `out/2026c_CHANGELOG.md`;
- the inserted and deleted runs in `out/2026c_tracked.docx` (`word/document.xml`), extracted to a scratch folder;
- `yang_check/cfps_yang_imputation_check.py` and `.json`.

Abbreviations:

- **IND** = my independent review. **ASSESS** = `YANG_ASSESSMENT.md`. **YC** = `cfps_yang_imputation_check.json`.
- Script prefixes as in IND: `DP` data processing, `R` the R estimation script, `CP` calibration pipeline,
  `PS` policy simulation.

## Verdict

**Yes, we very probably caught a real mistake. It is a data-construction slip, not a flaw in the model.**

Yang's shipped fallback rule fills missing tutoring spending with "total minus school" spending. CFPS 2020 skipped the
child tutoring-spend question for non-attenders. Together, the two turn most 2020 non-attenders into "tutoring
participants".

Applied to the CFPS files, the rule reproduces his published figures:

| | His published value | Rule applied, weighted / unweighted (YC) | Ours, no imputation, weighted |
|---|---|---|---|
| 2020 | 0.678 | 0.700 / 0.704 | 0.355 |
| 2022 | 0.375 | 0.366 / 0.368 | 0.397 |

The mechanism is now confirmed. That it produced his exact 0.678 is still probable, not proven, because the script
behind his Fig. 1 and Table 3 target is not in his supplement.

His qualitative policy ranking is unlikely to change. The size of his benchmark losses is calibrated to this number.

## 1. Where the two reviews disagree, and who is right

| Point | IND | ASSESS | Ruling |
|---|---|---|---|
| Text says "2020 wave"; code pools 2018-2020 (`R:425`, `R:655`; p.27) | probable error (package) | confirmed error (package, minor) | **ASSESS is right.** Any positive-weight pool of his own wave values (0.550, 0.678) lies strictly below 0.678. The shipped function therefore cannot return the published target. That is a confirmed text-code inconsistency, of low materiality. |
| 2022 household key: `fid20` renamed to `fid` (`DP:252-255`) | probable error, materiality unknown | undocumented, "probably harmless", "if 2022 files carry fid22" | **Split.** The conditional in ASSESS is already answered: our own build reads `fid22` from the 2022 famconf and famecon (`guangzhou-v1.2/cfps/cfps_calibration.py:142-145`). So the 2022 block uses the previous wave's family id where every other wave uses its own. That is a probable copy-paste slip (IND). On materiality ASSESS is right: his 2022 rate agrees with YC (0.375 against 0.366-0.368), so the effect on participation is small. **Final: probable error, low materiality.** |
| Weighting cannot explain the 2020 gap (ASSESS 2.1, point 3: "no quartile reaches 0.678") | not argued this way | bound argument | **The conclusion is right, the argument is loose.** A mixture across income quartiles is bounded by the highest quartile, but an unweighted mean also reweights within quartiles. The point is moot: YC's unweighted rate without imputation is 0.358. |
| NA logic in the participation indicator | negligible | defensible, negligible (2.7) | Agree. See section 2. |
| Model points raised only in IND: ω mapping (B3), hidden minimum purchase `p_min_pos` (B4), c/c′ direction (B6), median-vs-mean education share (B10), mixed income units (B11), welfare trimming (B12) | raised | not raised | **No conflict, just omission.** I stand by them. Recheck: `CP:36` and `PS:35` set `p_min_pos`, which is absent from the paper. `R:640-647` computes old/young against young/old in eq. A24 and `CP:463`. `TG:217-233` trims 1% of utility in each scenario. |
| Imputed spending enters ω (ASSESS 2.2, last paragraph) | not raised | raised | **ASSESS is right, and the point is larger than it says.** See section 4. |

Points where both reviews agree and the evidence supports them:

- the Fig. 1 values are hard-coded;
- the Student-t(5) inheritance shock is a confirmed paper-code mismatch of low materiality;
- the `_to01` recode is harmless because `wt1` is coded 0/1;
- the ban-cost magnitudes depend on the recalibration and cannot be verified;
- the post-2021 "boom and collapse" reading is a probable error inherited from the 2020 value.

## 2. Does the check settle 2020? R semantics and the right grade

### R semantics (`R:431-434`, `R:449`)

The code is `tutor_any = as.integer((!is.na(t) & t > 0) | tutor_class_part == 1)`, then
`mean(tutor_any, na.rm = TRUE)`.

- **First term, when t is missing.** `!is.na(NA)` is FALSE, and `FALSE & NA` is FALSE, so the first term is never NA.
  It is TRUE only for t > 0.
- **The OR.** `TRUE | NA` is TRUE and `FALSE | NA` is NA. So `tutor_any` is NA **only** when spending is not positive
  **and** the class answer is missing. `as.integer` keeps that NA.
- **The mean.** `na.rm = TRUE` drops those rows from numerator and denominator.
- **A non-attender (class = 0) with missing spending** therefore counts as **0, not NA.**

YC's `yang_rule_R_NA_dropped` (`.py`, `yang_na` line) sets NA whenever spending **or** class is missing. That
mislabels every class-0 child whose spending stayed missing as NA. In 2020 that is about 16% of non-attenders, the
cases where total or school spending was also missing. Dropping them inflates the rate to 0.835.

**The other analyst is right: do not quote 0.835.** The R-faithful rate is at least 0.700. It is at most about 0.75,
which is 0.704 × 2,370 / (2,370 − 160), if all of roughly 160 class-missing rows were non-positive and dropped
(`2020.national.Y_spend_item_routing_12_18.crosstab_class_by_spend.class_missing`: 90 skip, 70 other missing, two cells
under 30).

### Does it settle the 2020 issue?

It settles the mechanism, for three reasons:

1. **The rule is mechanical.** Given `R:145-151` and `DP:418` (-8 becomes NaN), it must fire for skipped children who
   report total and school spending.
2. **It fires on a large scale only in 2020.** YC shows it is imputed for 84.3% of 2020 non-attenders and for 0.2% in
   2022, and 73.3% of the imputed values are positive.
3. **It reproduces both years.** It moves 0.36 to 0.70 in 2020 and leaves 2022 near his 0.375.

It does not prove the published 0.678 came from this path:

- the script that made Fig. 1 and the 0.678 target is not shipped;
- YC uses our build, which differs from his sample in four ways:
  - our broader class indicator (`any`, not `wt1` alone);
  - proxy-first merging (his `DP:33-34` keeps person rows first);
  - person-file `pd5total`/`pd501b`/`pd503r` for 16-18-year-olds, which his 2018-2022 maps do not use;
  - an individual-weight filter where he uses a household-weight filter (`DP:532-536`).

These differences plausibly explain 0.70 against 0.678. No alternative path to 0.678 is visible in his code.

### Grade

| What | Grade |
|---|---|
| The defect itself (his shipped rule misclassifies 2020 non-attenders) | **confirmed** |
| The published 2020 participation 0.678 is wrong for this reason | **probable error, close to confirmed** |

The "my best reconstruction rather than a confirmed account" wording in 2026c is the right public register.

**What would upgrade the grade to confirmed:** his reply to the drafted question (ASSESS section 5), or his own
`panel_clean_processed.csv` tabulated for 2020 by imputed against reported spend.

## 3. The 2026c tracked changes: Yang sentences

Overall the tone is fair and collegial. There is no "error" or "mistake", the default is called sensible, and the
limits are stated. The deletion of "Yang, 2026" from the §2.1 list of local studies of demand shifting is correct: he
models a black market with assumed access costs (pp. 5-6, note 6) and documents no local shifts.

Page cites in the changelog check out:

- p.7 for Fig. 1 and §3.2;
- p.27 for the 2020 wave and ages 12-18;
- pp.13-14 for Table 8;
- pp.24-25 for eqs. A8-A13.

No page or line is mis-cited in the inserted text, which carries no page cites.

### Must fix

1. **§5.4 new para 1:** "which I have since been unable to reproduce **from the items his paper names**".
   - His paper names no CFPS items. Only his code does (`DP:70-83`, `DP:386`).
   - Suggested: "...from the definition his paper gives".
2. **§5.4 new para 2:** "This does not touch the central argument of Yang's paper."
   - Too strong. His benchmark magnitudes (ban CEV −30%, human capital 3.54 to 2.77; Table 5, p.11) are calibrated
     with 0.678 as the tightest-weighted target (`CP:693-713`).
   - Suggested: "This does not bear on the central qualitative argument of Yang's paper, although the size of his
     benchmark losses was calibrated to the 2020 level."
3. **§5.4 new para 2:** "calibrated from family choices, not test scores".
   - Inaccurate. His ω comes from test-score associations (eqs. A8-A13, pp.24-25). Only the scale of the tutoring
     technology (A, λ, µ, p0) is pinned by choices.
   - Suggested: "its scale is calibrated from family choices; only the skill-to-exam ratio ω draws on test-score
     associations".
4. **§5.4 new para 1, consequences: Calibration B is omitted.**
   - The text says only Calibration A is affected. But Calibration B uses Yang's 26.5-point income gap. His shipped code
     computes that gap with the same participation rule on 2018 and 2020 pooled (`R:652-731`), so it is exposed to the
     same imputation.
   - Add one clause: "Calibration B's income-gap band comes from the same constructed rule and should be read the same
     way."
   - The changelog's "weakens" list already says both; the inserted text should match.

### Should fix

5. **"In 2020 the survey asked about tutoring spending only for children who attended a class".**
   - This is inferred from not-applicable codes on the child item; the questionnaire was not checked (JSON `notes`).
     The family-level item fp510 was asked of all.
   - Suggested: "In 2020 the child tutoring-spending question was skipped, coded not applicable, for children who had
     not attended a class."
6. **"not a fall of 30 points".**
   - Accurate, but it reads as a rebuttal.
   - Suggested: "rather than the fall of about 30 points in his series".
7. **Optional, and fair to him:** add "the script that produced his Figure 1 series is not in the supplement". This
   explains why the account is a reconstruction.

Not Yang-related, but noticed: §5.4 new para on F14-A says the model "matches the level of tutoring at both stages",
while the no-ban 2020 comparison is 33.7% against 25.1%, within 2 SE in only 28% of settings. The 2022 match
(58% within 2 SE) supports "matches"; 2020 does not. Consider "matches the post-ban level".

## 4. What both reviews missed

1. **ω uses imputed spending, and its numerator and denominator come from different waves.**
   - In his maps, skill tests (`dwr`, `iwr`, `ns_w`) exist only in 2012, 2016 and 2020 (`DP:314-315`, `DP:354-355`,
     `DP:391-392`). Exam tests exist only in 2010, 2014, 2018 and 2022 (`DP:296`, `DP:335`, `DP:373`, `DP:410`).
   - So β_S and β_E in eq. A13 are estimated on disjoint waves.
   - The skill side includes both routed waves:
     - in 2020, non-attenders' spend is imputed;
     - in 2016, the inverse routing skips **attenders** (`2016...crosstab_class_by_spend.class_yes`,
       structural skip n = 320), so their spend is also imputed as total minus school.
   - The tutoring regressor is therefore built differently on the two sides of the ratio. With the CES-mapping point
     (IND B3: a consistent ω would be about 0.15-0.17), this makes ω = 0.308 doubly uncertain. He does sweep ω over
     0-1, which covers the range.
   - **Grade: probable error (construction), size unknown.**
2. **2016 intensity (12.5%) also rests partly on imputed values** for attenders, for the same reason. 2016 participation
   is unaffected because attenders count anyway.
3. **The income-gradient target (0.265) inherits the 2020 (and probably 2018) misclassification.** It uses the same
   rule pooled over 2018 and 2020 (`R:652-731`). Both reviews treated it as the cleanest Yang moment. It is
   contaminated, and this matters for 2026c Calibration B (must-fix 4).
4. **His effective 2018-2022 sample is probably 12-15, not 12-18.** His maps use proxy-file names only, and his merge
   keeps person rows first, so 16-18-year-olds lose class and spend items. YC keeps 16-18 via person-file items. This
   is one more reason YC is a reconstruction, not a replay.
5. **2018 (0.550) remains unchecked.** Neither review nor 2026c should assert anything about it. 2026c correctly does
   not.

## 5. Final grades

| Issue | Grade |
|---|---|
| 2020 rule misclassifies skipped non-attenders | confirmed |
| Published 0.678 wrong for that reason | probable error, close to confirmed |
| 2022 "collapse" narrative (rests on 0.678) | probable error |
| Text "2020" vs code pooling 2018-2020 | confirmed (package, minor) |
| Gradient and intensity targets contaminated by the same rule | probable error |
| ω built on imputed spend and disjoint waves; CES mapping inconsistent | probable error, size unknown |
| t(5) shock vs Normal in text | confirmed (minor) |
| c/c′ target direction | probable error (cannot verify) |
| `fid20` key for 2022 | probable error, low materiality |
| Hidden `p_min_pos`; welfare trimming; record merge | undocumented |
| Ban magnitudes depend on 0.678; ranking largely structural | undocumented / cannot verify without recalibration |
| Weighting, households vs children, broader data definition, reduced-form devices, national framing | defensible |
| `_to01` lead; YC's 0.835 column; any exam-SD "conversion" | our misreading or our side |
