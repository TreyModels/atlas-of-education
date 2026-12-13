# Guangzhou model v2: specification (written 13 Dec 2026, committed and tagged before any v2 run)

v1 stays frozen and citable: tag `guangzhou-wp-2026-12-04` (609b4c60), 342 settings. v2 is a new model
version, not a revision of v1. Whatever v2 shows is reported next to v1. Nothing below was chosen after seeing
a v2 result; the only executions before this commit were the reproduction gate (`outputs/gate_v2.json`) and a
one-draw smoke test whose outputs were not inspected beyond "no error".

## Why a v2

1. The CFPS/Yang check (commit fda41658) showed the frozen 342 miss data now in hand: 99/342 inside the
   national 2020 pre-ban participation band, 38/342 inside all three CFPS moments.
2. External review (Gemini, via Astra) raised three structural points. Astra's post-freeze experiments
   (F14 to F16) showed one of them, the wealth share of home advantage, moves the headline gap from 25.7 pp
   (share 100%) to 11.8 pp (share 0%).
3. Adding fixes as numbered post-hoc experiments to a frozen model is harder to read than one version that
   builds them in and is calibrated once.

## What changes (and nothing else)

| Item | v1 | v2 | Source |
|---|---|---|---|
| PRE_SHARE range | 0.20 to 0.60 | 0.50 to 0.72 | CFPS 2020 national pre-ban participation 0.678 (Yang 2026) |
| BAN_RED range | 0.00 to 0.60 | 0.50 to 0.70 | as in the CFPS recalibration |
| PRE_SLOPE range | 0.20 to 1.00 | 0.10 to 1.00 | corrected CFPS run, 2a25a0d8 |
| Home input | H = HOME x log wealth | H = HOME x [mu + sqrt(s)(logw - mu) + sqrt(1-s) sd(logw) e] | Gemini review; F14b form |
| HOME_WSHARE (s) | 1 (implicit) | prior U(0, 1) | no Guangzhou or CFPS estimate available (below) |
| Boarding assignment | random at BOARD_SHARE | P = BS + BOARD_SEL x min(BS, 1-BS) x (1 - 2 wealth rank) | Gemini review; F15 at fixed prevalence |
| BOARD_SEL | 0 (implicit) | prior U(-1, 1); +1 poorest board most | sign unknown empirically |
| Acceptance | frozen 4 screens | corrected CFPS filter B (primary), A (reported) | cfps_common.accept_B / accept_A |

The variance-preserving home form keeps the mean and variance of the home input and sets
corr(H, log wealth)^2 = s. The new noise e and the v2 prior draws use new random streams
(SeedSequence child 10; `default_rng([20261213, draw])`), so all 42 earlier inputs and every cohort random
number keep their frozen values. All other ranges, all model code paths, all 20,480 draws and all cohort seeds
are unchanged. `gz_v6.py` is generated from the frozen `gz_v5.py` by counted substitutions
(`build_gz_v6.py`).

### Why the wealth share is a prior, not an estimate

The plan was to estimate s from CFPS household microdata. The restricted CFPS `.dta` files are not on this
Mac or on Google Drive (searched 13 Dec; the Yang retrieval report already records them as absent). With no
estimate, v2 samples s over its whole logical range and lets the calibration targets (above all the
wealth-explained zhongkao variance R2zk) filter it. The kept distribution of s is a reported result: if the
targets do not constrain it, that is the identification limit stated plainly, not a defect to tune away.

## Gate (passed before this commit, `outputs/gate_v2.json`)

- G1: gz_v6 with HOME_WSHARE = 1, BOARD_SEL = 0 equals gz_v5 on 24 draws, max |diff| 0.0.
- G2: the same 24 draws equal the archived corrected CFPS sweep, max |diff| 0.0.
- G3: realised boarding prevalence within 0.001 of BOARD_SHARE on average; corr(H, logw)^2 within 0.006 of s.

## Runs (fixed now)

1. `sweep_v2.py`: all 20,480 settings; per setting base, noban and `v1s` (same draw with the v2 switches at
   v1 values) runs; CFPS moments; Paper C shortfall; acceptance A and B.
2. `accept_v2.py`: kept sets A and B; kept distribution of s and BOARD_SEL against their priors.
3. `runs_v2.py v2_kept_B.csv B` (and A if n > 0): 14 scenario arms incl. `v1s`, selective cut-off
   (5/10/15/20%), six-mechanism Shapley (64 coalitions), Paper C shortfall.

## Outcomes reported (all of them, whatever they show)

- Kept n under A and B; kept distribution of HOME_WSHARE, BOARD_SEL, HOME, TAL_WEALTH, DECAY, PRE_SLOPE.
- Headline gap (rich40 minus poor40 placement among the current top-tenth ability, pp), T, S, S*: v2 medians
  and p10 to p90; paired change against `v1s` on the same draws; v1 frozen (342) and CFPS-B (317) as references.
- Shapley shares for gap, T, S, S*; ranking against v1 and CFPS-B.
- Paper C: count of kept settings where the observational coefficient is below the assigned tutoring gain.
- Scenario arms as in v1 (noban, notut, nohome, nozone, allday, routes, kindergarten, omega).

Pass bands are descriptive (made-up bars). Near-misses and graded effects are reported, not hidden.

## Not in this run (declared)

- Sobol under alternative prior widths (F16). The kept distribution of s and HOME answers the same question
  more directly for v2; a v2 Sobol can follow as a separately declared run.
- The F14a form (extra home variance added on top of the wealth term).
- International exits, fudu, endogenous relocation.
- Any re-tuning after results. If a bug is found, the fix and its effect are logged as v2.1, with v2 kept.

## Compute

MacBook (8 cores, 7 workers); AutoDL server unreachable on 13 Dec. NumPy 1.24.3 as in all frozen runs.

## Amendment 1 (13 Dec 2026, before any v2 result was inspected)

Platform: Trey's instruction. All v2 runs use current NumPy/pandas on the AutoDL server (NumPy 2.5.5,
pandas 3.1.2), not the NumPy 1.24.3 of the December freeze. Nobody looked at results from the partial runs
on 1.24.3 (Mac and server); they were stopped and discarded. The frozen v1 is re-run on the new NumPy
(`frozen_check.py`, 342 settings) and any difference from the archive is reported. Gate G2 (agreement with the
1.24.3 archive) becomes a reported number, not a pass condition; G1 (v6 at v1 switches equals v5 on the same
platform) and G3 still gate.

## Amendment 2 (13 Dec 2026, before any v2 result was inspected): robustness battery on v2

The full v1 robustness battery is re-run on the v2 primary ensemble (filter B), declared now:

- `battery/`: verbatim copies of the frozen `guangzhou-final` scripts (arms, Appendix B, cut-off, tutoring ceiling,
  no-routes, Shapley, stages, real campuses, fresh-cohort repeats). `battery/final_common.py` is a shim that gives
  them the v2 setting, gz_v6, and the v2 kept set; each script's own gate now requires it to reproduce the v2
  sweep metrics exactly. The ceiling script's refit check still applies the v1 screens (as frozen); reported as such.
- `priors_v2.py`: the frozen triangular / edge prior re-weighting on the v2 input ranges.
- `sobol_v2.py`: 44 inputs (42 + HOME_WSHARE + BOARD_SEL), frozen Saltelli/Jansen method and cohort seed, under
  three prior designs: `v2`, `homehalf` (HOME range halved about its midpoint, the F16 rule), `allhalf` (every
  range halved). N_BASE = 2,048 in each (v1 used 4,096; 2,048 keeps the three designs comparable at one budget).
  Outcomes include the headline gap. Bootstrap 90% intervals reported.
- Not re-run: Astra's F13 split and F14a (outside the v2 model); `final_summary`/paper build (reporting only).

## Amendment 3 (13 Dec 2026, after the main v2 results, before any break-even result): break-even analysis

Standard tipping-point practice: for each assumption the data cannot pin down, report the value at which the
main claim would fail. Thresholds are natural ones only (gap reaches zero; a mechanism changes rank).
`battery/breakeven_v2.py`:
1. Home wealth share: gap by HOME_WSHARE among kept-B settings, bootstrap intervals, and the share at which the
   gap would reach zero (linear extrapolation if outside [0, 1]). No new runs.
2. Tutoring strength: PRE_EFF and POST_EFF multiplied by k = 1, 1.5, 2, 3, 4, 6, 8 on every kept-B setting; break-even
   k = first k at which tutoring's one-at-a-time contribution to the gap reaches home's, overall and among settings
   that still pass filter B (CFPS moments included).
3. Boarding selection: paired gap change by BOARD_SEL band. No new runs.
Declared after the main v2 results were seen (this amendment is labelled accordingly); its definitions do not
depend on those results.

## Amendment 4 (13 Dec 2026, before any result of it): Paper C under selection on expected gain

New gz_v6 switch TAKEUP_GAIN (default 0 = unchanged; gate G1 re-passed after rebuild). Take-up of post-gate
tutoring tilted by the rank of each pupil's gain multiplier, g in {-1, -0.5, 0, 0.5, 1}, on every kept-B setting.
Reported: count of settings where the observational coefficient is below (a) the F9c assigned-gain measure and
(b) the exact mean gain of tutored pupils; take-up; gap. `battery/paperc_takeup.py`.

## Docking with Yang (2026) (declared; run separately)

Align the two models on one shared question (Axtell et al. 1996): the 2021 Double Reduction restriction. Shared
outputs: tutoring participation before and after, and the rich-poor gap in participation and in outcomes. Yang's
published parameters and code (supplement, sha256-verified) are run unmodified except for removing the
notification call and, if no GPU is available, swapping CuPy for NumPy. Reported: where the two models agree and
disagree, with no tuning of either model to the other.
