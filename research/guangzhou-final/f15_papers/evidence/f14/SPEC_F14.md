# F14: external CFPS checks and tutoring-efficacy sweep on the frozen model (spec, 13 Dec 2026)

Status: frozen before any F14 run. Posted to the Atlas Bridge with a timestamp before the first model run.

**Origin.** Astra's review of 13 Dec 2026 (relayed by Trey) recommended stopping v1.4 and running a bounded F14 on the
frozen 342 settings. Trey agreed ("yes, do F14"). The v1.4 plan and its reviews are parked in
`research/guangzhou-v1.4/` as the design for a later methods paper.

**Model.** The frozen main model, unchanged:

- the 342 settings of `final_common.kept_rows()`;
- inputs from `final_common.main_setting(i)`;
- each setting's own cohort seed.

Nothing is recalibrated, and nothing is filtered on the checks below. The model is allowed to fail them.

## Experiment A: can the frozen model reproduce the new CFPS observations?

Each setting runs two arms:

- **base**: with the ban. Compared with CFPS 2022.
- **nored** (`BAN_RED = 0`): no ban. Compared with CFPS 2020.

The model statistic and its CFPS benchmark (from `research/guangzhou-v1.4/cfps/cfps_export_v14.json`, national
unless noted):

| Model statistic | CFPS 2022 (2020 for the nored arm) | Definition gap |
|---|---|---|
| Pre-exam take-up, whole cohort | 0.224 (0.251); Guangdong 0.180 | Model flag covers junior high; CFPS is a past-year academic class at ages 12-15 |
| Take-up Q4/Q1 by true wealth | 2.16 (2.40) | CFPS uses survey income (noisy); model uses true wealth |
| Take-up by realised class rank (zk within class) | top / middle / bottom 0.225 / 0.226 / 0.122 (0.312 / 0.232 / 0.139) | Categories follow CFPS conditional reporting frequencies (below); rank at 15 includes all pre-exam tutoring |
| Take-up by realised grade rank (zk within junior school) | 0.203 / 0.225 / 0.151 (0.308 / 0.244 / 0.088) | As above |
| Term-time tutoring among academic pupils | 0.353 (0.336) | CFPS: ordinary senior high, ages 16-18, academic class |
| Top-minus-bottom 40% gap in term-time tutoring among academic pupils (wealth within academic) | +0.023 (+0.110) | As above |
| Academic-track probit gap, top vs bottom 40%, locals | 0.199 (0.177); SE about 0.16 | CFPS counts current ordinary senior high past junior high, nationally |
| Same, all pupils | as above | |

**Reported-rank categories.** Within each class (or school), pupils are ranked on zk. A pupil is "top" if their
within-unit percentile is at or above 1 − top share, "bottom" if it is below the bottom share, and "middle" otherwise.
The shares are CFPS's conditional frequencies, excluding code 6:

| Wave | Class rank (top / middle / bottom) | Grade rank (top / middle / bottom) |
|---|---|---|
| 2022 | 53.33 / 36.98 / 9.69 | 38.17 / 50.37 / 11.47 |
| 2020 | 52.80 / 37.66 / 9.54 | 43.87 / 48.18 / 7.95 |

**Rank-shape loss.** Computed afterwards on the Mac from the saved rates, following Astra's two-contrast form:
L = [D(m − m̂)]ᵀ (D Σ̂ Dᵀ)⁻¹ [D(m − m̂)], with D = [[1, −1, 0], [0, 1, −1]] and Σ̂ the CFPS replicate covariance of
the three rates. The three rate residuals are also reported.

- The loss is **descriptive**: no significance threshold is used, because the reference distribution has not been
  validated.
- The class-rank loss is primary; the grade-rank loss is a sensitivity.

**2016 test check.** The model's R2 of zk on log wealth among locals is converted into an "observed" R2, assuming a
test-skill correlation r ∈ {0.35, 0.45, 0.55, 0.65} under independent error: R2_obs = r² × R2zk. This is compared with
the CFPS 2016 range of 0.014-0.033. The result is reported as which r values are compatible. It is not a screen.

## Experiment B: efficacy sweep with purchasing held fixed

- For each setting: PRE_EFF ∈ {0, 0.05, 0.10, 0.15, 0.30, 0.60, 1.00, 1.50} (SD of zk; TUT_STD is True in all 342).
- POST_EFF and every demand parameter stay at the setting's own values, with the same seed. That is 2,736 runs.
- **Saved per run:**
  - the primary gap, 100 × (rich40 − poor40) among local top-tenth-ability pupils;
  - T, S, S*, poor10, rich10 and the top-5% versions;
  - every experiment A statistic, including realised rank take-up;
  - `estimate()` from `naive_vs_true.py`: the pre-exam regression (est_iii vs true_pre) and the senior-high regressions
    (est_i, est_ii vs true_post).
- **Reported:** per-setting changes relative to that setting's own PRE_EFF run (the base arm), and quantiles of those
  changes. Every setting is kept.

## Experiment C: could tutoring overtake teachers or home?

- The full 64-coalition Shapley decomposition (six mechanisms, as in `final_shapley.py`) at PRE_EFF ∈ {0.05, 0.15,
  0.30} on **all 342 settings**. This is Astra's design, extended from 100 settings to all 342 because runs are
  cheap.
- Also at PRE_EFF ∈ {0, 0.10, 0.60, 1.00, 1.50}, also on all 342, to locate the crossover.
- **Reported, at each PRE_EFF:**
  - the share of settings in which tutoring's Shapley value exceeds teachers' (zone) and home's;
  - the median shares;
  - the CFPS class-rank loss alongside, to show which rank gradient accompanies the crossover.
- If timing on the server makes the full design exceed 2 hours on one 16-core machine, C falls back to Astra's
  predeclared 100-setting sample: `numpy.random.default_rng(14).permutation(sorted ids)[:100]`.

## Gates (all must pass before results are read)

1. The base arm reproduces each setting's saved Revision 2.6 metrics to 1e-12 (S, S*, T, poor40, rich40), as in
   `final_shapley.py`.
2. Class membership reconstructed from the seed matches the model: `jteach == tq_j[jr, jcls]` for every local pupil.
3. Shapley values sum to (all on − all off) within 1e-9 for every setting and PRE_EFF.
4. At PRE_EFF = 0, pre-exam take-up is unchanged and the pre-exam true effect is 0.
5. Reruns of three settings in a separate process are bit-identical.

## Not changed

The frozen 342, every existing result, F11 and F13. F14 adds a section to the technical companion and evidence for the
shadow-education paper.

## Amendment 1 (13 Dec 2026, after blind Opus review; before any F14 result was read)

The timing run and the start of the full run had happened; no output had been inspected.

1. **Arm mapping.**
   - Ages 12-15 statistics (take-up, Q4/Q1, rank): base ↔ CFPS 2022 and nored ↔ CFPS 2020, as before.
   - Statistics at 16-18 (track probit gaps, senior-high tutoring) and the 2016 test R2: compared with the **nored**
     arm for both waves. Those cohorts took the zhongkao before the July 2021 ban, and the model's ban never touches
     senior-high tutoring.
   - 2020 fieldwork fell in a COVID year.
2. **Senior-high tutoring counterpart.** CFPS "acad" at 16-18 is any school-subject class, competition class or home
   tutor, with no term-time reference period in the labels. The primary model counterpart is therefore any senior-high
   tutoring among academic pupils (`any_post_acad`, `any_gap40_acad`); term-time is a sensitivity.
3. **Experiment B wording.** "Pre-exam purchasing held fixed". PRE_EFF moves zk, and through zk it changes seats,
   school and class assignment, senior-high take-up and the gaokao SD unit. The new columns `chg_acad`, `chg_post`,
   `sd_gk0` and `sd_zk0` record how much.
4. **Track gap.** Also computed excluding non-locals who qualify but get no seat (`all_noexit`).
5. **Gates.**
   - Gate 4 holds by construction (pre-exam takers do not depend on PRE_EFF). It is kept as a code check only.
   - Gate 5 is implemented: `f14.py 1 rerun IDS` reruns settings 40, 9306 and 20325 in a fresh process and compares
     every saved field.
6. **Engineering.** Failed tasks no longer drain the pool. Resume counts only complete keys and drops partial lines.
7. **Reruns.** Experiment A+B is rerun under the amended script. Experiment C's code is unchanged except for a numpy
   column, so its run continues. Its numpy version is recorded from the A+B rows on the same machine.
