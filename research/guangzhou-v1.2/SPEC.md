# Guangzhou v1.2: version 1 with families choosing pre-exam tutoring (spec, 13 Dec 2026)

Trey's decision (13 Dec): calibrate to real-world data first; Yang (2026) supplies the mechanism, shown on top.
Version 2's changes (CFPS ranges, wealth share of home advantage, boarding selection) are left out.
Labels: **[GZ]** Guangzhou/Guangdong data, **[NAT]** borrowed national value, **[EST]** our estimate.

## Base
- Version 1's frozen design: the same 20,480 draws, cohort seeds and inputs (`guangzhou-final/final_common.main_setting`),
  model `gz_v61` (identical to v1 when family choice is off; checked per setting, see Gates).
- First pass: v1's 342 kept settings. A full re-sweep of all 20,480 only if the first pass shows the screen moves a lot.

## What changes
1. **Pre-exam tutoring is chosen by families** with Yang's decision rule (as v2.1 amendment 1: one income object,
   unit 9,100 yuan per equivalent adult [EST], equivalence scale 3.2 [GZ], CES omega carry-over, track values from
   our own college outcomes, black market under the ban at Yang's scenario values [NAT, scenario]).
2. **Tutoring effect: v1's own** (calibrated per setting, literature range). Yang's CES effect is reported as a
   variant ("Yang's mechanism at Yang's national settings"), not the main model.
3. **Second lever: taste spread.** Each family has a taste for tutoring, a lognormal multiplier on the weight it puts
   on the child's future (mean 1, log spread drawn per setting from U(0, 4), new random stream 41; widened from U(0, 2) after the 2-setting smoke test, where a spread of 1.8 gave a quartile ratio of 6.2 and 0.1 gave no poor-quartile take-up). Yang has one
   lever (price) for both the tutoring rate and its income gradient and misses the gradient (his footnote 14). The
   spread lets the two separate.
4. **Price markup calibrated per setting** so post-ban pre-exam tutoring = 20% (Liu et al. 2024, one Guangzhou school,
   19.75% [GZ]; Wei 2026, national 2025, 20.1% [NAT]); held fixed across every counterfactual in the setting.

## Screen (version 1's, unchanged)
Pre-exam tutoring 15-30%; senior-high tutoring 20-40%; age-15 score variance from wealth 8-17%; richest-to-poorest
quarter pre-exam tutoring ratio 2.5-6 (CIEFR 2025, 3.97 [NAT]); local demand < 0.9. Target 1 holds by calibration;
the ratio is the real test of the taste spread.

## Checks, reported as distances (not used to screen)
- No-ban pre-exam academic tutoring against CIEFR 2017, 38.1% [NAT] (v1 frozen model: 45.9%).
- CFPS 2020 any-class participation, 12-15: national 0.695, Guangdong 0.698 [GZ, any class, not academic only].
- CFPS 2020 rich-minus-poor participation gap (top 40% minus bottom 40%): 0.243 national [NAT, any class].

## Outputs per setting
Version 1 metrics (gap rich40 minus poor40, T, S, S*), the four targets and accept flag; no-ban, black-market ban,
full ban; Shapley over home, neighbourhood teachers, tutoring under the ban; Paper C regression on pre-exam tutoring;
calibrated markup and taste spread.

## Gates (before any result is read)
1. With family choice off, gz_v61 reproduces v1's archived metrics for the setting exactly (S, S*, T, poor40, rich40,
   pre_share, post_share, R2zk; tolerance 1e-12).
2. Calibration reaches 20% within 0.01 on the full cohort.

## Effect sweep (Trey, 13 Dec)
Yang never estimates tutoring's effect on scores; his technology's size is whatever makes his families tutor at 68%
(CFPS, any class) and spend 3.5% of income, and it implies about 1.5 SD at typical spending in our units. Sweep the
per-taker effect at Yang's mean spend over 0, 0.05, 0.10, 0.15 (v1 range), 0.30 (Nickow et al. 2024 meta-analysis),
0.6, 1.0, 1.5 (Yang implied), using Yang's curve shape (diminishing returns), on the first 60 kept settings, price
recalibrated at each level. Reports where the headline (tutoring's share, ban effect) changes.

## Not in v1.2 (next)
- Yang's direct transmission of parent skill as the home channel, tested against the age-15 wealth-score target.
- Senior-high choice: holiday courses, term-time lessons, full-time "ghost seats", with prices, giving demand curves.

## Runs
AutoDL server (RTX 4080 SUPER, 1.48 RMB/hr), NumPy 2.5.5, GPU choice block (double precision).
