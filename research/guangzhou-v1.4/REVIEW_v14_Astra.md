# Astra review of PLAN_v14 r2 (13 Dec 2026; via Trey, ChatGPT)

Verdict: approve the scenario x effect table for sensitivity analysis; revise before locking targets. (Condensed; Trey pasted the full text into the Claude session on 13 Dec.)

1. Two comparisons on the same 5,120 IDs, with source targets and measurement draws fixed across effects within an ID; one common CFPS income measurement for every CFPS comparison.
   - Refitted: re-solve demand at each effect; report fit per statistic; median gap and 5-95% among compatible worlds, with counts. Retained fractions cannot rank which paper is right.
   - Paired: fit once at a reference (0.10 pre, 0.05 post), vary efficacy holding demand and draws fixed, keep every reference world, compute per-world changes, recompute downstream assignments. Also compare refits on the intersection of accepted IDs.
   - Predeclare the primary outcome: rich40 - poor40 selective admission among local top-tenth-ability pupils; reproduce the ten finer ability bands with common weights; save counts and successes per band x wealth group. Keep the 342 as a frozen historical comparison. Do not pool equally weighted cells into one headline.
2. Surveys:
   - CFPS 2022 national primary (0.224; Q4/Q1 2.162; Q1 0.142, Q4 0.307); 2020 (0.251, 2.404) the earlier regime; Guangdong 0.180 a sensitivity.
   - CIEFR row provisional until each number's table, year, ages, window and grouping are documented; Liu kept separate.
   - Yang: ages 12-18, spending OR classes; a broad-participation stress test with an assumed effective-academic fraction.
   - Senior high: fit term participation only (2022 0.353, 2020 0.336); keep holiday separate.
   - Guangzhou admissions: institutional accounting; local academic share diagnostic.
   - SES and track: save before either screen, each alone, jointly; local and all-pupil side by side.
   - Option (ii): exposure flag A and term-month report M with coverage; P(M) = P(A)P(M|A); apply the measurement model to income and rank comparisons; coverage by income as robustness; define the exposure horizon.
   - Ban: show 0/50/100% of the 2020->2022 fall attributed to policy (pandemic confound); parameter count (3 free vs 4 targets) handled explicitly.
3. Rank: the 2020 interval is 0.90-5.63 and the 2022 interval 1.02-3.35; the 2022 middle group tutors as much as the top. Fit the three take-up rates (top/middle/bottom) with a weighted residual loss; profile over selection at every effect; allow remedial selection; reported standing generated after the share of gain earned by interview; vary noise and timing. Hold out rank by income half. Verify kr425 timing and labels; 2022 weighted share in codes 1-2 is 0.533; use weighted category frequencies in the joint sample. Scan the selection parameter before refining; separate numerical failure, sampling variation and failure to fit.
4. Socioeconomic checks: name reliability conventions explicitly (r as correlation vs variance fraction) and unit-test both. Keep the 8-17% proxy as sensitivity alongside 7-19% and unscreened. Track: denominator and timing differ from first admission among local pupils; plot the probit gap against local academic share within quota regime; use as a diagnostic pending a matched denominator. Exact probit SEs need group SEs and covariance: request a disclosure-safe CFPS export. Holdouts: 2016 tests, boarding among academic pupils, senior-high income gradient, all-pupil track; rank-by-income is an internal check.
5. Compute and publication:
   - Eight PRE values; POST 0.05 throughout, crossing POST 0 and 0.15 at PRE 0, 0.10 and 0.60 (14 combinations per scenario); 1.5 a stress test pending a written conversion from Yang.
   - Cache stages before senior-high gains; check invariants; ban takers a subset of no-ban takers.
   - Shapley: all feasible worlds, or a probability sample with inclusion weights; store every coalition gap; label the tutoring switch "regular tutoring efficacy"; add an explicit no-purchase arm.
   - Table 7: baseline, INSURE off, U-shape off, both off, plus a pre-exam panel; Table 8 needs its own Sobol design; Table 9 includes unscreened worlds; Table 10 needs explicit cutoffs.
   - Freeze targets, IDs, bounds, reporting rules and code hash before the pilot; separate test IDs for revisions; a dated change log; report attempted, eligible, solved and retained counts.
6. Checks on v1.3 output: confirms 9,031 pass R2; track pass 35.2% (CFPS label) vs 11.8% (CIEFR label); corr(track gap, academic share) = -0.638; pre-exam naive beta 0.2825 vs true 0.0802 (both bias directions can coexist, because Table 7 is gaokao/senior high); paired PRE 0.05 -> 1.50 adds a median +6.83 points.
