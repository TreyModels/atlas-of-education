# 2026a Sorting Machine: changelog (13 Dec 2026)

Output: `out/2026a_tracked.docx`. Three tracked insertions, author "Claude", nothing deleted. The validator found no untracked edits, and rejecting all changes gives back the original text. Abstract, headline sentences, tables, figures, conclusion and references are unchanged.

Abbreviations: `F14J` = `evidence/f14/f14_summary.json`, `F14R` = `evidence/f14/RESULTS_F14.md`, `RJ` = `evidence/f14r/f14r_summary.json`, `RR` = `evidence/f14r/RESULTS_F14R.md`, `CMP` = companion docx (`originals/Menefee_2026b...docx`).

## Changes

| # | Location | Old text (short) | New text (short) | Evidence for each number |
|---|---|---|---|---|
| 1 | §4.2, para. beginning "The richer-to-poorer placement ratio exceeds one..." (inserted after "...already favour richer pupils.") | (none, insertion) | "Put plainly, the model assumes the direction of family advantage ... It does not assume the size of the combined gap or the ranking of its causes. These emerge as pupils compete for a fixed number of seats. The age-15 wealth–score screen holds overall family advantage roughly fixed, so the ranking describes how that total is divided among channels, a division the screens leave open (Section 5.3)." | No new numbers. Based on Table 2 ("Nonnegative wealth channels"), §5.3 para. "Because the empirical screens constrain the combined age-15 wealth-score correlation rather than its division...", and §5.1.1 (wealth share of zk variance 11.24% to 12.12% as the coefficient moves). |
| 2 | §5.4, new paragraph after "How much did the later evidence change the answer?..." | (none, new paragraph) | External check of the frozen 342 settings against national CFPS, no retuning. Close on tutoring levels; take-up ratio too steep; academic-track wealth gradient missed, not like-for-like, two readings. | See rows 2a-2e |
| 2a | | | Pre-zhongkao take-up 23.1% vs 22.4% (2022), within 2 SE in 58% of settings | F14J `A.base_vs_2022.pre_take_up`: model.median 0.2312, cfps_est 0.224, share_within_2se 0.582; F14R §A row 1 |
| 2b | | | Any senior-high tutoring among academic pupils 34.2% vs 33.6% (2020) and 35.3% (2022) | F14J `A.base_vs_2022.hs_any_tutoring_academic` (0.3417 vs 0.3529); `A.nored_vs_2020.hs_any_tutoring_academic` (cfps_est 0.3362). "Any" is the pre-declared primary counterpart (SPEC_F14 Amendment 1, item 2) |
| 2c | | | Q4/Q1 take-up ratio 3.9 vs 2.2 under the restrictions | F14J `A.base_vs_2022.pre_ratio_q4_q1`: 3.9224 vs 2.1616 (share_within_2se 0.24) |
| 2d | | | Track probit gap "three and a half to four times the national figure"; "no setting comes within two standard errors" | F14J `A.base_vs_2022.track_probit_gap_local` 0.7054 vs 0.1991 (ratio 3.54); `A.nored_vs_2020.track_probit_gap_local` 0.7054 vs 0.1772 (ratio 3.98); share_within_2se 0.0 in both |
| 2e | | | "CFPS counts current enrolment across China, while the model counts first admission among Guangzhou-hukou pupils" | F14R §A "Reading", bullet 3; SPEC_F14 Exp. A table, "Definition gap" column |
| 3 | §5.4, new paragraph after "A later question concerned how much pupils gain from a paid lesson..." | (none, new paragraph) | Pre-zhongkao efficacy sweep (F14-B/C) and purchasing rules (F14r), stated coarsely. | See rows 3a-3h |
| 3a | | | "range used in the main runs (0–0.15 SD)" | CMP Table B, row PRE_EFF: "0–0.15 SD" |
| 3b | | | "median paired gap moved by less than one point" (0 to 0.15 SD) | F14J `B[0, 0.05, 0.1, 0.15].gap_change_vs_own_pre_eff.median` = −0.62, −0.19, +0.21, +0.77; F14R §B table col. 3 |
| 3c | | | "At 0.3 SD it rose by about two points, and at 1.0–1.5 SD by about five and a half, to a median near 32" | F14J `B["0.3"]...median` +2.18; `B["1"]` +5.47, `B["1.5"]` +5.58; `B["1"].gap.median` 32.35, `B["1.5"].gap.median` 32.39 |
| 3d | | | "home kept the largest median share ... at every value" | F14J `C[*].share_home.median` 0.631 to 0.428 vs `share_tutoring` 0.054 to 0.355 and `share_zone` 0.190 to 0.130 |
| 3e | | | "Tutoring passed junior-school teachers in about half of settings at 0.3 SD, but passed the home in fewer than half at every value tested" | F14J `C["0.3"].share_settings_tutoring_gt_zone` 0.512; `C[*].share_settings_tutoring_gt_home` max 0.421 (at 1.5) |
| 3f | | | "Effects of 0.3 SD or more fit ... less well ... wealth alone"; "At 1.0 SD ... lowest class-rank group falls to about 7%, against 12% in CFPS 2022" | F14J `B["0.3"].rank_class22_loss` 7.34 vs `B["0"]` 2.47; `B["1"].rank_class22_bottom` 0.073; `A.base_vs_2022.rank_class.cfps_top_mid_bottom[2]` 0.1216 |
| 3g | | | "If weaker pupils buy more, effects up to about 0.6 SD fit that pattern nearly as well as no effect, and the gap stays between 25 and 28 points" | RJ `profiles.linear_optimistic`: profiled_loss median 2.46 (0), 3.14 (0.15), 2.95 (0.3), 3.10 (0.6); gap_at_best 25.06, 26.21, 27.03, 27.81 (27.40 and 27.48 at 1.0 and 1.5); RR table |
| 3h | | | "No purchasing rule tested fits an effect of 1.5 SD. The closest fit of all is a small or zero effect with the weakest pupils buying less" | RJ `linear_optimistic["1.5"].profiled_loss` 14.45, share_profiled_le_profiled_at_0 = 0.0; `bottom_suppression_or_frozen["0"].profiled_loss` 0.68; RR "Bottom suppression" |

Cross-references: the new text cites "Menefee, 2026b, Section F14" and "Section F14r". Confirm these match the labels the companion editor uses.

## Proposed, not made

- **Abstract (optional clause).** At the end, or before the last sentence: "Checked afterwards against national CFPS data, the model matches tutoring levels but gives a steeper wealth gradient in academic-track entry than the national figure." I left the abstract unchanged because nothing in it is now wrong.
- **§6.3, priority 3.** Could add "admission to academic senior high by family background in Guangzhou". This would settle the track-gradient question in change 2.
- I left out the regression-understatement result (0.4–0.7 SD under remedial buying, RR reading 3). It belongs to 2026c.

## Claims the new evidence weakens (not changed)

1. **§5.4 para. "To test whether the headline admission gap depends on...", r² = 7.1% (2020, n = 264) and 18.8% (2022 maths, n = 72) "bracketing" the 8%–17% window.** The new export gives a 2016 R² on log income of 0.014–0.033 (ages 12–15). It also says 2020 has tests for only about 200 respondents aged 12–15, and that 2022 has fewer than 30 at those ages (HANDBACK §5). The variables (net assets vs income) and probably the age windows differ, but the paper's "bracketing" now has weaker company. F14 finds the model's latent R² (0.126) compatible with the 2016 data only if the test–skill correlation is 0.35–0.45 (F14J `A.tests_2016_R2`).
2. **§4.2 screen "top-to-bottom wealth-quartile ratio in pre-gate tutoring (2.5–6.0; Wei, 2026)".** The national CFPS 2022 ratio is 2.16 (SE 0.51), below that window. The model's median is 3.9.
3. **§5.4 Calibrations A and B "against national CFPS 2018–2022 moments published by Yang (2026)".** The export does not reproduce Yang's 0.678 and 0.375 from the CFPS child items (HANDBACK §6). The rows still report his published figures accurately, but they now rest on moments we cannot rebuild.
4. **§5.2, the 27.7-point gap "at entry to elite senior highs" and "Most of the underlying skill gap is already formed before ... the zhongkao".** These are not contradicted. However, the track-gradient miss (change 2) leaves open whether the model overstates sorting at the first gate.
5. **§5.3 and §6.1, ranking home > teachers > tutoring.** This holds at the frozen 0–0.15 SD. Tutoring passes teachers in half of settings at 0.3 SD (F14J `C["0.3"]`). Change 3 says so. The §5.3 text itself still stands as written for the frozen division.

## Problems found in the evidence

1. **"About 3.5 times ... in every setting" (F14R §A) overstates the result.** The ratio is 3.54 at the median against 2022 and 3.98 against 2020. Across settings (p05–p95, 0.564–0.823) it runs from about 2.8 to 4.1 times the 2022 figure. What holds in every setting is "outside two SE" (share 0.0). The paper text says "three and a half to four times" and "no setting within two standard errors".
2. **The senior-high tutoring "match" depends on the item definition.** HANDBACK §4 calls the CFPS item "term-time academic tutoring", but SPEC_F14 Amendment 1 (item 2) says the labels carry no term-time reference period. Against the term-time counterpart the model gives 0.153, against 0.353 in 2022 (within 2 SE in 3.5% of settings; F14J `hs_term_tutoring_academic_sens`). The paper uses the pre-declared "any" counterpart. The questionnaire's reference period should be checked (HANDBACK "Not resolved").
3. **The brief says the gap reaches 28–32 "only at effects far above the literature".** At 0.3 SD the median gap level is 27.9, and 0.3 SD is about the structured-tutoring RCT average the companion cites (0.29 SD, Nickow et al., CMP Table B row PRE_EFF). It is twice the main-run ceiling, not far above the literature. The paper text describes it relative to the main-run range only.
4. **F14-B does not re-apply the screens at higher effects.** In particular, the wealth–score window (8%–17%) is not re-checked. At 0.6–1.5 SD, some settings may fail it, so the rise to about 32 points is for an unscreened ensemble, and the "screen holds family advantage fixed" logic does not apply inside F14-B. `f14_summary.json` reports no wealth R² by PRE_EFF.
5. **"Fit as well as zero" (brief, point 3) is generous.** At 0.6 SD the median profiled loss is 3.10, against 2.46 at zero. Only 41.5% of settings fit at least as well as at their own zero (RJ `linear_optimistic["0.6"].share_profiled_le_profiled_at_0`). The paper says "nearly as well".
6. **Minor: F14-C Shapley shares are medians.** At PRE_EFF 0 the home share is 63%, while the paper's 60.5% is a mean-based share at the frozen PRE_EFF values. These differ by construction, not in substance. The paper's number was not changed.

## Round 2 (verifier fixes, `out/VERIFY_NUMBERS.md` items A1, A2)

| # | Location | Old text (short) | New text (short) | Evidence |
|---|---|---|---|---|
| 4 | §5.4 new para (change 2), the track-gap sentence | "three and a half to four times the national figure" | "about three and a half times the 2022 national figure in the median setting" | F14J `A.base_vs_2022.track_probit_gap_local` median 0.7054 vs cfps_est 0.1991 = 3.54. Edited inside my own insertion, so it is still one tracked insertion. Supersedes row 2d. |
| 5 | §5.4 para "To test whether the headline admission gap depends on..." (original text) | "when replacing the CIEFR quartile ratio with Yang's income-gap band (Calibration B)" | "when dropping the CIEFR quartile ratio while keeping Yang's bands (Calibration B)" (tracked deletion plus insertion) | Companion F5 (CMP para. beginning "To test whether the frozen 342-setting Guangzhou baseline..."): "Filter A retains all four frozen Guangzhou targets plus the three CFPS bands (n = 97); Filter B drops the CIEFR quartile ratio (n = 317)." |

Rechecked after round 2: the validator passes with author Claude, and reject-all text matches the original.

## Round 3 (Astra editorial pass; all edits inside my own insertions, so each insertion is still one tracked change)

| # | Location | Old text (short) | New text (short) | Evidence |
|---|---|---|---|---|
| 6 | §4.2 insertion (change 1) | "screen holds overall family advantage roughly fixed, so the ranking describes how that total is divided..." | "screen constrains the association between wealth and age-15 scores, but considerable variation remains in the final admission gap across settings (Table 4). The ranking of causes describes how that constrained association is divided among channels..." | No new numbers. Table 4: T 1.27–2.38; placement ranges 44.1–69.2% and 73.9–90.2% |
| 7 | §5.4 efficacy paragraph (change 3) | "the median paired gap moved by less than one point" | "the median gap was 25.1 points at zero and 26.1 at 0.15 SD. Measured against each setting's own original effect, the median paired change was under one point." | F14J `B["0"].gap.median` 25.06, `B["0.15"].gap.median` 26.12; `gap_change_vs_own_pre_eff` medians −0.62 to +0.77 |
| 8 | §5.4 efficacy paragraph (change 3) | "effects up to about 0.6 SD fit ... nearly as well"; "No purchasing rule tested fits 1.5 SD"; "closest fit ... small or zero effect" | 0.6 SD is "a compatible scenario, not an upper bound"; fit "worsens as the effect grows and is poor at 1.5 SD under every rule tested, although no formal threshold for rejection exists"; closest fit is "no effect with the weakest pupils buying less: a median rank-fit loss of 0.68, against 2.46 for the best linear purchasing rule at zero effect" | RJ `profiles.bottom_suppression_or_frozen["0"].profiled_loss.median` 0.68; `profiles.linear_optimistic["0"].profiled_loss.median` 2.458; `linear_optimistic["1.5"]` 14.45; SPEC_F14: "the loss is descriptive: no significance threshold is used" |
| 9 | §5.4 CFPS paragraph (change 2), tail | "Either Guangzhou sorts by wealth more steeply ... or the model overstates that sorting. National data cannot separate the two. The second possibility would matter here..." | Four explanations: survey income measured with error may weaken the observed gradient (stated first and as most important); enrolment vs first admission; Guangzhou seat supply and hukou composition; the model's resource–attainment link may be too strong. Then the outcome distinction: the track gradient covers academic participation across the income distribution, while the headline covers selective placement among top-tenth-ability pupils, "almost all of whom clear the first gate in the simulation (Section 5.2)". Closes: "The discrepancy matters, and its implications for the headline gap need a separate argument." | The "almost all clear the first gate" clause is already in the paper. §5.2 first para: "100.0% of able local pupils in both the poorer and richer 40% clear the academic-vocational threshold". §5.1 destination para: "median 0.0% academic exit". Table 4: "0.0% local". The survey-income point comes from SPEC_F14 Exp. A table ("CFPS uses survey income (noisy); model uses true wealth") |

Rechecked after round 3: the validator passes with author Claude, reject-all text matches the original, inserted text has no em dashes, and textutil opens the file.

| lead (round 2) | Section 5.4 | "Most important, CFPS ranks" | "First, CFPS ranks" | Verifier round 2: no evidence ranks the explanations |

## Round 3 (14 Dec 2026): F14r interpretation after Astra review 2

| Where | Was | Now | Source |
|---|---|---|---|
| §F14 summary para | 0.6 SD can fit that pattern nearly as well as no effect. | ...nearly as well as no effect under the same linear rules, and within a conventional survey-error benchmark in 85% of settings; only 9% fit as well as their own best no-effect rule | `reviews/astra_2026-12-14/f14r_chi2_bounds.py` on `f14r.csv` + CFPS 2022 covariance |
| same | ...poor at 1.5 SD under every rule tested, although no formal threshold for rejection exists. | at 1.5 SD just one of 342 settings meets that post-hoc benchmark | same |
