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
