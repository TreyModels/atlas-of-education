# Guangzhou model v2.1: tutoring chosen by families (Yang 2026 household decision), spec

Written 13 Dec 2026 before any v2.1 run. Base: v2 (`V2_SPEC.md`, amendments 1 to 4), the 297 filter-B settings.

## Why

In v1 and v2, pre-gate tutoring take-up is imposed: `P(tutor) = PRE_SHARE (1 + PRE_SLOPE (2 wealth rank - 1))`,
cut by `BAN_RED`, tuned to CFPS participation. Shadow education does not emerge from anything, and a ban removes
tutoring mechanically. The v2 output-to-output docking with Yang (2026) could only show that two models differ.
v2.1 asks the docking question properly: do our findings survive when families choose tutoring the way Yang's
published model has them choose it?

## What changes (one block; everything else in v2 is unchanged)

Pre-gate tutoring (before the zhongkao) is chosen by each family by Yang's decision rule, with his published
parameters (`policy_simulation_submission.py`, lines 18-56, values copied verbatim):

- Income: family wealth rank mapped to Yang's parent human capital, `hp = exp(0.05 + 0.4 z(rank))`, times his wage
  shock `xi = exp(N(-0.25^2/2, 0.25))` (new seeded stream, `SeedSequence(seed).spawn(12)[11]`); `y = w hp xi`, w = 1.
  Parent tier `jp` from wealth rank, bottom 50 / next 40 / top 10 % (his initial shares).
- Choice set: tutoring spending p on his grid {0} and 499 points on [0.07, 0.60].
- Cost: `(1 + p0 + phi a_j[jp]) p`, p0 = 0.8726899; phi = 0 without a ban; ban with black market: phi = 3.5,
  a_j = (1.0, 0.8, 0.6); full ban: grid {0}.
- Parent utility: his CRRA two-period consumption (beta 0.84412301, rho 2.38847978, r 0.05, deltaK 0.03) on
  `y - es - cost`, es = 0.1826; infeasible choices excluded.
- Child value: `gamma u(child lifetime consumption)`, gamma = 0.62733618, child human capital
  `(theta hp + T(es, omega p)) x sum_j pi_j (1 + delta_j)`, theta 0.189, omega 0.308160, delta = (0, 0.714, 0.974);
  child consumption from his generation-0 (bootstrap) policy, interpolated on his initial parent sample exactly as
  his code does (`np.interp`, clamped).
- Admission probabilities: his two-threshold logistic in percentile rank, smoothness b = 0.29626305, applied to OUR
  zhongkao: the family's expected score (starting ability, home, teachers, kindergarten, plus the tutoring effect of
  p; not the exam-day noise) ranked against the realised score distribution. Thresholds are our gate, not his:
  q1 = 1 - ACAD (academic track), q2 = 1 - ELITE (elite high school). His q1 = 0.5, q2 = 0.9 are his stated
  "benchmark values" for college; ours follow the Guangzhou gate. The three tracks carry his delta_j.
- Equilibrium: as in his code, the reference score distribution is updated with weight alpha_ref = 0.1 until the
  mean absolute change of the sorted distribution falls below his tolerance (0.01 in his exam units, converted to
  ours), cap 100 iterations (his 10 generations x 10 inner steps). Non-convergence is recorded, not hidden.

Effect of tutoring on our zhongkao score, two variants (both reported; neither is primary):

- **Y (his technology):** `sd_zk0 x [T(es, p) - T(es, 0)] / 0.69657`, where T is his CES school-tutoring function
  (A 16.13835442, lambda 0.61297529, mu 0.51933245) and 0.69657 is the SD of his exam index with no tutoring (his
  full-ban run, seed 20251001, computed 13 Dec). At his mean taker spend (p = 0.105) this is about 1.8 SD.
- **O (our size, his shape and choice):** `PRE_EFF x eff_mult x s_pre x [T(p) - T(0)] / [T(0.10545) - T(0)]`:
  a taker spending his mean taker amount gets exactly v2's calibrated effect, with v2's ability/wealth heterogeneity.

Post-gate tutoring (term, holidays) keeps the v2 rule. This is a known limit: Yang models one tutoring decision.

## Runs (server, NumPy 2.5.5), each variant on each of the 297 settings, paired on seed

- noban (phi 0), bm (black-market ban, phi 3.5: the 2021 policy analogue and the base), fullban (grid {0},
  post-gate term and holiday shares 0).
- Three-mechanism Shapley on the gap under bm: home (`HOME = 0`), neighbourhood teachers (`TEACH_ZONE = 0`),
  tutoring (grid {0} and `POST_EFF = 0`); 8 coalitions, families re-choose in every coalition.

## Outputs, declared now

1. Tests of emergence against CFPS (bands as in v2, +-25 %): pre-ban any-stage participation 0.678 (noban),
   post-ban 0.375 (bm), income gradient top-40 minus bottom-40 0.265 (noban). Count of settings passing each and all.
   These were targets in v2; in v2.1 they are predictions.
2. Equal-ability gap (rich40 minus poor40, pp) under bm; paired change against v2.
3. Ban effects: gap and participation, bm minus noban and fullban minus noban.
4. Shapley shares of home, teachers, tutoring; whether home still ranks above tutoring.
5. Selection on gains (Paper C): correlation of chosen p with the individual tutoring effect and with starting
   ability; observational coefficient of zhongkao score on any pre-gate tutoring (controls log wealth, starting
   ability) against the true mean effect among takers.
6. Convergence: iterations, share converged.

No threshold here is a pass/fail for the paper; results are reported as graded effects.

## Correction 1 (after a 2-setting smoke test, before the full run)

The first port mapped families onto Yang's *initial* parent distribution, lognormal(0.05, 0.4) (mean about 1.1),
and his generation-0 consumption policy. His code uses that only to start the iteration; in his converged baseline
parents' human capital has mean 3.49 (median 2.96). At initial incomes almost no family could afford tutoring:
smoke-test participation was 0.3 to 2.6 % against 64 % in his own baseline. The port now uses his converged
baseline (final generation of his own run, seed 20251001): wealth rank maps to the quantiles of his parents' human
capital, parent tier is the tier of the household at that quantile, and the child-consumption policy is the one his
code carries into the next generation (his final generation's hp, c_t, c_tt). The same parent cohort is used in all
three regimes (a policy change for one cohort, matching our paired design). Nothing else changed. The smoke-test
file is kept as `v2_1/results/v21_smoke_initial_dist.csv`.

## Plan for amendment 1 (PROPOSED, not yet coded or run; awaiting blind review and Trey's go)

Principle: Yang (2026) is national CFPS. Recalibrate what we have Guangzhou data for; label everything else as a
borrowed national value.

### Recalibrated to Guangzhou
1. **Family income.** Use our model's own Guangzhou income (`income = MED_INCOME exp(INC_SIGMA logw)`, MED_INCOME
   163,000 yuan, INC_SIGMA swept 0.48 to 0.58 from official Guangzhou statistics, `research/guangzhou-income/`), not
   Yang's national distribution. Yang's extra wage shock is dropped (our income is already the data).
   Conversion to Yang's units: `y = income / U`. U (Guangzhou yuan per Yang income unit) is the one scale that sets
   affordability of tutoring relative to income; there is no Guangzhou tutoring-price series, so U is calibrated.
2. **U is calibrated, per setting, to the local tutoring figure:** pre-zhongkao participation in the post-ban (bm)
   regime = 0.20 (v1 Table B8 screen 15-30 %; 19.75 % at one Guangzhou school, 20.1 % nationally, 2025). Bisection
   on U. This replaces Yang's national participation targets for our purposes.
3. **Admission thresholds:** Guangzhou gates (zhongkao: academic and elite shares; gaokao: university places top
   10 % of cohort), as already in the port.

### Borrowed national values (labelled, not recalibrated: no Guangzhou data)
Preferences (beta, gamma, rho), tutoring technology (A, lambda, mu), admission smoothness b, omega 0.308, school
spending es 0.1826, price markup p0, child-consumption policy (his converged baseline), parent education tiers
(his national tier at the same rank), black-market wedge phi 3.5 and a_j (his scenario assumptions, not data).

### Additions to the port
4. **Choice at the gaokao** (his model's own exam): academic pupils choose post-gate tutoring by the same rule,
   ranked on gaokao score among academic pupils; tracks: Yang's q1 = 0.5 within academic pupils (no data for a
   Guangzhou "any college" line) and q2 = university places (top 10 % of cohort). Replaces the v2 term/holiday rule.
   Regimes at the gaokao follow v2: bm keeps post-gate tutoring unrestricted (Double Reduction targets compulsory
   education), fullban sets the grid to {0}.
5. **omega split:** the full pre-zhongkao tutoring gain counts in the zhongkao score; only omega = 0.308 of it carries
   forward as skill into senior high (applied after the zhongkao score is formed).

### Checks (reported as distances, not pass/fail)
- Guangzhou (primary): senior-high participation 20-40 % (39.6 %, first-tier-city senior high, 2018-19, pre-ban:
  noban regime); pre-zhongkao top/bottom wealth-quartile ratio 2.5-6.0; wealth share of zhongkao variance 8-17 %.
  Pre-zhongkao participation is the calibration target, so it is not a check.
- National reference only (not Guangzhou checks): CFPS participation 0.55 (2018), 0.678 (2020), 0.375 (2022);
  income gradient 0.265; admission sensitivity 0.588; spending share among takers 0.035.

### Tutoring effect sizes
Variants Y (Yang's technology) and O (v2's calibrated effect, his shape) as before, both reported.

## Amendment 1, revised plan (13 Dec 2026, after the blind review; SUPERSEDES "Plan for amendment 1 (PROPOSED)")

Addresses the five blockers Trey listed (review items 1, 8, 9, 17, 18/19). Everything not named here stays as in
v2 and Correction 1. Labels: **[GZ]** recalibrated to Guangzhou/Guangdong data, **[NAT]** borrowed national value
(Yang 2026 or CFPS national), **[EST]** our estimate.

### 1. One income object (blocker 8)
Each family's income in Yang's units is `y = income / (EQ x U26)`, and **hp = y** (permanent income = human
capital, as in Yang, with his wage shock xi dropped because our income is already the data). hp enters the budget,
`theta*hp` in the child's expected capital, and the x-axis of the policy interpolation. Nothing is read from his
national parent distribution any more (`SS_HP` no longer used for hp).
- `income`: our model's Guangzhou household income, `MED_INCOME exp(INC_SIGMA logw)`, as swept in the 297 settings **[GZ]**.
- `EQ = 3.2`: Yang's equivalence scale as he ran it (every famconf member counted as an adult) for Guangdong-urban
  households with a child aged 12-18, CFPS 2020 3.16, 2022 3.18 (Trey's run, Bridge 20261213074222-c23b3f73) **[GZ, Guangdong-urban]**.
- Parent tier `jp` (enters only the black-market wedge a_j): from our wealth rank and CFPS Guangdong-urban parents
  of 12-18 year olds, higher-educated parent, 2020 (attachment 20261213072355, old code scheme, which the value
  labels confirm): bottom 80.8 % tier 0, next 5.6 % tier 1, top 13.6 % tier 2 **[GZ, Guangdong-urban]**.

### 2. Income unit (blocker 9)
`U26 = U2010 x CPI(2010->2026)`, U2010 = Yang's unit (2010 national weighted median of equivalised household wage
income, real 2010 yuan). Trey has no CFPS 2010, so **U2010 = 6,900 yuan [EST]**: CFPS 2020 person-row median
equivalised wage income (Yang's definition) 17,500 / national per-capita disposable income growth 2010-2020 (about
2.53, NBS) = 6,900; the 2022 figure gives 20,000 / 2.90 = 6,900. CPI 2010->2026 about 1.32 (NBS), so **U26 = 9,100
yuan per equivalent adult**. Check: CFPS 2020 national households with a child 12-18 (net income, Yang's eq) are at
26,000 / 1.28 / 6,900 = 2.9 units; Yang's converged parent median is 2.96. Sensitivity: U26 x 0.8 and x 1.2.
- es = 0.1826 stays Yang's value in his units **[NAT]**. Our CFPS es (pooled median about 400 yuan per eq adult)
  is not comparable with his pooled 2016-2022 figure, so es is not used as the anchor.
- **p0 (price markup) is calibrated** per setting and variant so that pre-zhongkao participation under bm = 0.20
  (v1 screen: 19.75 % one Guangzhou school, 20.1 % national, 2025) **[GZ local target]**. Bisection on p0 after a
  coarse monotonicity check; p0 is then held fixed across noban, bm, fullban and all Shapley coalitions (pairing).
  Sensitivity targets 0.15 and 0.30. Report the p0 distribution against Yang's 0.873 and its correlation with PRE_EFF.
  CFPS Guangdong 12-15 any tutoring class, 2022: 0.346 (n about 120); Guangdong-urban 0.473 (n about 60). This
  counts any class (not only academic subjects), so it is reported as a check, not used as the target.

### 3. Omega (blocker 1)
Yang's skill gain is `T(es, omega p) - T(es, 0)`; the exam gain is `T(es, p) - T(es, 0)`. Per pupil,
`carry = [T(omega p*) - T(0)] / [T(p*) - T(0)]` (about 0.50 at his parameters), and the tutoring part of the
head start carried into senior high is `carry x pre_term` (variant O: same ratio applied to v2's calibrated
effect). The full gain stays in the zhongkao score. DECAY then applies only to teachers and kindergarten (omega is
the persistence of tutoring; applying both would double-discount, review item 20). Changed in all five places:
skill16, DYN_COMP's z15, COMP_INV's z_inv (these two use skill15 with `carry x pre_term`), and gk0.

### 4. Zhongkao value through our own college outcomes (blocker 17)
Yang's Delta_j are college wage premia (j = no college, junior college, bachelor+) **[NAT]**. The family's value of
an HS track is `V_track = sum_j P(j | track) (1 + Delta_j)`, with P(j | track) from OUR model, per setting, from a
v2 baseline run (imposed tutoring, YANG off): j = 2 if the pupil is in `uni` (top 10 % of the cohort at the gaokao),
j = 1 for other academic-track pupils, j = 0 for non-academic. `uni` is the model's university gate, narrower
than "bachelor or above" **[EST mapping, stated]**. Families' admission probabilities over the three tracks
(non-academic, academic, elite) stay Yang's logistic in percentile rank with b = 0.296 **[NAT]**, thresholds q1 =
1 - ACAD, q2 = 1 - ELITE **[GZ gate]**. Child value: `h_exp = (theta*hp + T(omega p)) x sum_track pi_track V_track`.

### 5. Dropped (blockers 18, 19)
No gaokao choice in v2.1. Post-gate tutoring keeps the v2 term/holiday rule, so the post-gate inputs keep their roles.

### Also fixed from the review
- Stale text in "What changes" (initial lognormal, 50/40/10 tiers, generation-0 policy) is superseded by section 1.
- The npz is "generation 10 at his iteration cap", not a converged steady state (W1 0.048 vs his 0.01); only its
  child-consumption policy (c_t, c_tt on hp) is still used **[NAT]**. Logged per run: share of h_exp outside the
  policy's support and share infeasible at p = 0.
- Families know their child's ability and school when choosing (Yang's do not): a declared deviation; Paper C
  output 5 is conditional on it.
- Loop cap: 100 inner iterations at fixed parents, a v2.1 convention, not his 10 x 10.
- The 297 settings were selected under imposed tutoring on national CFPS moments (review item 15); stated.

### Runs (server, NumPy 2.5.5)
Smoke test: 2 settings, both variants. Full: 297 settings x {Y, O} x {noban, bm, fullban, 8 Shapley coalitions under
bm}, p0 calibrated once per setting-variant under bm. Outputs as declared above, plus: predicted noban pre-zhongkao
participation against CFPS Guangdong 12-15 2020 (0.698, n about 150, pre-ban, any class) and national 12-15 gap40
2020 (0.243), reported as distances, not pass/fail.
