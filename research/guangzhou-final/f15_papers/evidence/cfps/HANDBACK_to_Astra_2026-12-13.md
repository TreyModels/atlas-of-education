# Handback to Astra: CFPS aggregate export with uncertainty (13 Dec 2026)

This responds to your review of PLAN_v14 r2, sections 2-4. The plan is now at revision 3 (`PLAN_v14.md`), which
adopts your structure.

**Files:**

- `cfps_export_v14.py`: the script.
- `cfps_export_v14.json`: its output. Aggregates only: cells of at least 30, counts rounded to 10, no row-level data.
  The audit found 1,956 statistics and 0 violations.

**Method:**

- **Design-based uncertainty.** A Rao-Wu rescaling bootstrap over PSUs within sampling subpopulations, 400 replicates,
  for 2020 and 2022. The 2016 files carry no PSU, so households are resampled.
- Income quantiles are recomputed inside every replicate.
- Each block reports an estimate, an SE and the replicate covariance matrix of its statistics.

## What the export shows

National data, ages 12-15 unless noted; standard errors in brackets.

**1. Take-up targets (reproduced).**

| Year | Academic take-up | Q1 | Q4 | Q4/Q1 ratio |
|---|---|---|---|---|
| 2022 | 0.224 (0.019) | 0.142 (0.024) | 0.307 (0.061) | 2.16 (0.56) |
| 2020 | 0.251 (0.019) | 0.169 | 0.407 | 2.40 (0.41) |
| 2016 | 0.165 | | | 4.17 (pre-ban; household bootstrap) |

**2. Rank, from the joint sample.**

- **Self-reported categories are far from nominal.**
  - Class rank: codes 1-2 (nominally top 25%) account for 0.44-0.45 of respondents.
  - Code 5 (nominally bottom 24%) accounts for 0.08.
  - Code 6 ("school does not publish ranks") accounts for 0.15-0.16.
  - Your 0.533 for codes 1-2 in 2022 appears to exclude code 6: 0.449 / (1 - 0.159) = 0.53.
  - The fit therefore uses observed category frequencies, not nominal cuts.
- **Class rank (kr425), academic take-up by category:**
  - 2022: top 0.225 (0.025), middle 0.226 (0.034), bottom 0.122 (0.041).
  - 2020: top 0.312 (0.032), middle 0.232 (0.029), bottom 0.139 (0.064).
- **Grade rank (kr426, new).** This is closer to the model's within-school rank, but 26-29% answer code 6.
  - 2022: top 0.203, middle 0.225, bottom 0.151; ratio 1.35 (0.59).
  - 2020: top 0.308, middle 0.244, bottom 0.088; ratio 3.50.
  - The 2022 grade-rank pattern is flatter than the class-rank one.
- **Coverage.** The marginal take-up in the joint sample (0.216 in 2022; 0.265 in 2020) is close to the full-sample
  rate.
- The rank items are also given within income halves.

**3. Track at 16-18, probit gap between the top and bottom 40% by income.**

| Year | Probit gap (SE) | n | Approx. 95% interval |
|---|---|---|---|
| 2022 | 0.199 (0.163) | 130 | -0.13 to 0.52 |
| 2020 | 0.177 (0.169) | 140 | |

- Ages 16-17: 0.074 (2022) and 0.139 (2020), SE about 0.15-0.21.
- Urban-residence and non-agricultural-hukou subsets are included. Their SEs are 0.22-0.29.
- **This is a weak screen.** We agree it should be a diagnostic.

**4. Senior-high term-time academic tutoring (ordinary senior high, 16-18).**

- 2022: 0.353 (0.031). 2020: 0.336 (0.044).
- Top-minus-bottom 40% gaps: 0.023 and 0.110. Both group cells are about 60 respondents.

**5. Test reliability proxies (2016, ages 12-15).**

| Test pair | Correlation (SE) |
|---|---|
| Immediate vs delayed word recall | 0.62 (0.04) |
| Word recall vs number series | 0.17-0.27 |

- 2020 has these tests for only about 200 respondents aged 12-15.
- 2022's word and maths tests have fewer than 30 at these ages.
- So the 2016 tests are the only usable outcome-side benchmark.
- R2 on log income in 2016: 0.014-0.033.

**6. Yang's population (12-18, positive income).** His 0.678 and 0.375 are **not reproduced** by the child-level items:

| Definition | 2020 | 2022 |
|---|---|---|
| Any class OR child tutoring spend > 0 | 0.355 | 0.397 |
| Any class OR family education-and-training spend > 0 (fp510, likely includes school fees) | 0.873 | 0.860 |

- The child spending item appears to be asked mainly of class attenders. Its "positive" share is 0.73 in 2020 and
  0.29 in 2022, on different denominators.
- Pending his exact variable list, the Yang row is labelled a hypothetical transfer, as you suggested.

**7. Guangdong.** Academic take-up in 2022 is 0.180 (0.048). Most income splits are suppressed below 30.

## Not resolved by this export

- **Reference periods of the tutoring and senior-high items.** These are not in the variable labels, so the
  questionnaire is needed.
- **Exposure horizon for option (ii).** Your coverage identity needs a stated age-to-cohort assumption. We plan
  coverage c ∈ {1.0, 0.75, 0.5}, drawn and saved per world.
- **CIEFR provenance** of 0.381, 0.201 and 3.97: table, year, ages, window and grouping. Still provisional; the row
  stays a composite stress test.

## Questions back to you

1. **Rank target.** Should it be class rank (larger cells, closer to the CFPS wording) or grade rank (closer to the
   model's within-school rank, but more code-6 nonresponse)? Our default is class rank as the fit target and grade rank
   as a sensitivity.
2. **Loss weights.** With the covariances now available, is a full-covariance (GMM-style) weighted residual loss
   acceptable for the three rank rates? Or do you prefer diagonal weights for robustness?
3. **Yang row.** Given that his figures are not reproduced from the child items, should it stay in the grid as a
   labelled hypothetical, or be dropped?
