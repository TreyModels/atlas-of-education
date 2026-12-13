# F14 results (13 Dec 2026)

**Setup.** The frozen model's 342 settings, unchanged; no recalibration or filtering. Spec: `SPEC_F14.md`, including
Amendment 1, frozen on the Bridge before any result was read. Run on AutoDL 816 with NumPy 2.5.5.

**Gates: all pass.**

| Gate | Result |
|---|---|
| Base arm reproduces the archived metrics to 1e-12 | 342/342 |
| Class membership rebuilt from the seed | 342/342 |
| Same pre-exam takers across the effect grid | 2,736/2,736 |
| Shapley values sum to the total | 2,736/2,736 |
| Rerun in a fresh process is bit-identical (settings 40, 9306, 20325) | PASS |

**Data.** `f14_ab.csv` (3,420 rows), `f14_c.csv` (2,736 rows), `f14_summary.json`. Throughout, figures are medians
across the 342 settings, with the 5th-95th percentile range in brackets.

## A. Does the frozen model reproduce CFPS?

Ages 12-15: the with-ban model is compared with CFPS 2022, and the no-ban model with 2020. Ages 16-18: the no-ban model
is compared with both waves, because those cohorts sat the zhongkao before July 2021.

| Statistic | Model | CFPS | Settings within 2 SE |
|---|---|---|---|
| Pre-exam take-up, with ban | 0.231 [0.164, 0.292] | 0.224 (SE 0.021) | 58% |
| Pre-exam take-up, no ban | 0.337 [0.218, 0.532] | 0.251 (2020) | 28% |
| Q4/Q1 take-up ratio, with ban | 3.92 [2.69, 5.82] | 2.16 (SE 0.51) | 24% |
| Q4/Q1 take-up ratio, no ban | 2.72 [1.46, 4.85] | 2.40 | 71% |
| Any senior-high tutoring, academic pupils | 0.342 [0.225, 0.394] | 0.353 (2022) / 0.336 (2020) | 73% / 86% |
| Top-minus-bottom 40% gap in senior-high tutoring | +0.211 [0.153, 0.278] | +0.023 (2022) / +0.110 (2020) | 28% / 86% |
| Academic-track probit gap, locals | 0.705 [0.564, 0.823] | 0.199 / 0.177 (SE about 0.17) | **0%** |
| Take-up by class rank (top / middle / bottom), 2022 | 0.254 / 0.209 / 0.185 | 0.225 / 0.226 / 0.122 | rank-shape loss median 2.8 |
| Take-up by grade rank (top / middle / bottom), 2022 | 0.266 / 0.214 / 0.184 | 0.203 / 0.225 / 0.151 | loss median 4.3 |
| 2016 test R2 | latent 0.126 locals | 0.014-0.033 observed | see note below |

**2016 test R2.** The latent value is compatible with the observed CFPS range if the test-skill correlation is 0.35-0.45
(62-92% of settings). It is not compatible at 0.65.

**Reading:**

- **What fits.** The model matches the level of tutoring at both stages.
- **The rich/poor take-up gradient is too steep under the ban.** In the model the ban steepens it (poorer families
  comply more). In CFPS it flattened between 2020 and 2022.
- **The clear failure is the academic-track wealth gradient:** about 3.5 times the national CFPS figure in every
  setting. CFPS is national and counts current enrolment, not first admission among Guangzhou locals, so the comparison
  is not like-for-like. Either Guangzhou's gradient really is steeper, or the model overstates sorting at the first
  gate. That is the discrepancy to report.
- **Rank.** The model's bottom-rank take-up is too high: 0.185 against 0.122. CFPS shows a drop at the bottom with a
  flat top and middle. Frozen demand depends only on wealth.

## B. Efficacy sweep (pre-exam purchasing held fixed)

| PRE_EFF (SD) | Gap (pp) | Paired change vs own value | Class-rank top / bottom take-up | Rank-shape loss (median) | Share changing academic seat |
|---|---|---|---|---|---|
| 0 | 25.1 | −0.6 | 0.245 / 0.196 | 2.5 | 0.6% |
| 0.05 | 25.6 | −0.2 | 0.251 / 0.187 | 2.6 | 0.3% |
| 0.10 | 26.0 | +0.2 | 0.257 / 0.178 | 3.0 | 0.3% |
| 0.15 | 26.1 | +0.8 | 0.263 / 0.169 | 3.7 | 0.7% |
| 0.30 | 27.9 | +2.2 | 0.278 / 0.150 | 7.3 | 2.0% |
| 0.60 | 30.0 | +3.9 | 0.306 / 0.111 | 19.3 | 4.1% |
| 1.00 | 32.4 | +5.5 | 0.333 / 0.073 | 38.9 | 6.3% |
| 1.50 | 32.4 | +5.6 | 0.359 / 0.045 | 61.8 | 8.3% |

The paired changes in the third column have 5th-95th ranges, e.g. [−1.2, 6.2] at 0.30 and [1.3, 11.8] at 1.00.

- **The gap is robust at literature-sized effects.** From 0 to 0.15 SD it moves by under 1 point.
- **Rank data are inconsistent with large effects under the frozen purchasing rules.** At Yang-sized effects (1.0-1.5),
  tutoring pushes takers so far up the class that bottom-rank take-up falls to 4-7%, against CFPS's 12%. The rank loss
  rises from about 2.5 to 40-60.
- **Caveat.** This holds only for wealth-only purchasing. Remedial purchasing (weaker pupils buying more) could offset
  it. That is the alternative demand function Astra suggested, and it is not run here.
- **Regressions.**
  - The pre-exam regression bias is about 0 at every effect size (−0.002 to −0.010 SD). Frozen pre-exam demand depends
    only on wealth, which the regression controls for.
  - The senior-high regression stays below the true gain in 99.4-100% of settings at every PRE_EFF.

## C. When does tutoring overtake teachers or home?

Median Shapley shares of the 40/40 gap; all 342 settings at each PRE_EFF.

| PRE_EFF | Home | Teachers (zone) | Tutoring | Tutoring > teachers | Tutoring > home |
|---|---|---|---|---|---|
| 0 | 63% | 19% | 5% | 16% | 2% |
| 0.05 | 62% | 18% | 8% | 23% | 3% |
| 0.10 | 61% | 18% | 10% | 26% | 4% |
| 0.15 | 59% | 17% | 12% | 34% | 6% |
| 0.30 | 56% | 17% | 17% | 51% | 14% |
| 0.60 | 51% | 15% | 24% | 76% | 22% |
| 1.00 | 46% | 14% | 30% | 89% | 32% |
| 1.50 | 43% | 13% | 36% | 94% | 42% |

The two right-hand columns are shares of settings.

**Answer to Astra's question.**

- Tutoring overtakes neighbourhood teachers at about **0.3 SD** (in half of settings).
- It does not overtake home advantage in most settings even at 1.5 SD.
- At 0.3 SD the CFPS class-rank pattern already fits worse: the loss roughly triples relative to zero effect.
- At effects where tutoring rivals home, the model's rank gradient is far steeper than anything CFPS shows.

These conclusions are conditional on the frozen purchasing rules.
