# 2026b Technical Companion: changelog (13 Dec 2026)

Output: `out/2026b_tracked.docx`. Every change is a Word tracked change, author "Claude". Original untouched.

Abbreviations for evidence: **F14J** = `evidence/f14/f14_summary.json`; **F14R** = `evidence/f14/RESULTS_F14.md`;
**F14S** = `evidence/f14/SPEC_F14.md`; **RJ** = `evidence/f14r/f14r_summary.json`; **RR** = `evidence/f14r/RESULTS_F14R.md`;
**RS** = `evidence/f14r/SPEC_F14R.md`; **CJ** = `evidence/cfps/cfps_export_v14.json`; **HB** = `evidence/cfps/HANDBACK_to_Astra_2026-12-13.md`;
**A2** = `evidence/reviews/REVIEW_v14_Astra_2.md`; **PL** = `evidence/reviews/PLAN_v14.md`. "lin" = `RJ.profiles.linear_optimistic`.

## Verification

- Rejecting all tracked changes reproduces the original paragraph text exactly (1,682 of 1,682 paragraphs). No untracked edits.
- Accepting all gives 1,982 paragraphs. Skill validator (`validate.py --author Claude`) passes. Opens in python-docx and macOS textutil.
- No LibreOffice or Word on this machine, so the file was not rendered to PDF. Please open it once in Word to check layout.

## Changes to existing text

| # | Location | Old (short) | New (short) | Evidence |
|---|---|---|---|---|
| 1 | Abstract, sentence 6 | "informed by national CFPS tutoring statistics" | "informed by national CFPS tutoring moments reported by Yang (2026)" | HB §6 (Yang's 0.678/0.375 not reproduced from child items) |
| 2 | Abstract, after "remain conditional." | none | 3 sentences: tutoring levels close; track gradient ~3.5× (median), outside 2 SE in every setting; paired change within 1 pt to 0.15 SD; tutoring passes teachers ~0.3 SD, not home in most settings; F14r caveat | F14J `A.base_vs_2022.track_probit_gap_local` (0.7054 vs 0.1991; share_within_2se 0.0); `B.0…0.15.gap_change_vs_own_pre_eff` medians −0.62…+0.77; `C.0.3.share_settings_tutoring_gt_zone` 0.512; `C.1.5…gt_home` 0.421; RJ lin |
| 3 | Introduction, para "The work required…" | none | Sentences naming F14 and F14r | — |
| 4 | D2 "These comparisons have limits." (end) | none | Q4/Q1 national 2.16 below 2.5–6.0 window, model 3.92; track gradient ~3.5× median, outside 2 SE in all settings | F14J `A.base_vs_2022.pre_ratio_q4_q1` (2.1616; model median 3.9224); track as #2 |
| 5 | D3 "External CFPS wealth–score…" (end) | none | 2016 tests R² 0.014–0.033; latent 12.6% compatible only at r ≈ 0.35–0.45 | CJ `2016.national.S_tests_12_15.{ns_w_z,dwr_z,iwr_z}.r2` = 0.0142/0.0247/0.0328; F14J `A.tests_2016_R2` (median 0.1261; share_compatible 0.623/0.921/0.31/0.003) |
| 6 | F4 para, after doubled-ceiling sentence | none | F14 extends to 1.5 SD; tutoring > home in 42% even then | F14J `C.1.5.share_settings_tutoring_gt_home` 0.421 |
| 7 | F5 para (end) | none | Yang's 0.678/0.375 not reproduced; academic take-up 0.251/0.224; class-or-child-spend 0.355/0.397; class-or-family-spend 0.873/0.860; F5 = broad-participation stress test | CJ `20{20,22}.national.T_tutoring_12_15.acad.stats.mean` 0.2505/0.224; `…Y_yang_population_12_18.class_or_spend.stats.mean` 0.355/0.3966; `…class_or_family_edu_training_spend_positive.stats.mean` 0.873/0.8598; HB §6 |
| 8 | Table E1, "Observational regressions…" row, Result cell (end) | none | Pre-exam regression ~unbiased under frozen demand; understates by 0.4–0.7 SD under remedial purchasing | F14J `B.*.pre_reg_bias` medians −0.0019…−0.0098; RJ lin `0.6/1/1.5.pre_reg_bias_at_best` −0.4326/−0.6431/−0.6787 |
| 9 | Table E1, new last row | none | "Comparison with national CFPS aggregates (F14)": 58% and 73–86% within 2 SE; track gradient in none; ~3.5× | F14J `A.base_vs_2022.pre_take_up.share_within_2se` 0.582; `hs_any_tutoring_academic` 0.728 (2022) / 0.857 (2020); track 0.0 |
| 10 | G1 para, after "…do not modify the frozen release." | none | F14/F14r files and folders; CFPS export aggregate-only | Folder listing `research/guangzhou-final/f14/`, `f14r/` |
| 11 | G1 "Provenance of supplementary numbers" (end) | none | F14/F14r/CFPS provenance sentence | F14J, RJ, CJ, F14R (rerun gate) |
| 12 | Table G1, new row | none | "Performance-based pre-exam purchasing", tested in F14r | CJ `2022.national.R_class_rank_kr425_12_15.stats.acad_{top_1_2,mid_3_4,bottom_5}` 0.225/0.2264/0.1216 (F14J `A.base_vs_2022.rank_class.cfps_top_mid_bottom`) |

## New sections (inserted after F13c, before G)

**F14 intro and design** (2 paras). 342 settings, no refit, three experiments, Amendment 1 items. Source: F14S incl. Amendment 1 (items 1, 2, 4, 5).

**F14a. The CFPS aggregate export** (3 paras). Placed as a subsection of F14 because the companion describes data sources inline with each experiment (cf. D3, F5, F7b), not in a separate data section.
- Waves 2016/2020/2022; min cell 30; counts rounded to 10; 1,956 statistics, 0 violations: HB "Files".
- Guangdong 2022 0.180 (SE 0.048): CJ `2022.guangdong.T_tutoring_12_15.acad.stats.mean` 0.1803/0.0483.
- Rao–Wu bootstrap, 400 replicates, PSU within subpopulation; 2016 household resampling; quantiles per replicate: CJ `2020.design`, `2022.design`, `2016.design`, `*.replicates`; HB "Method". Income per person: CJ `notes[2]`.
- Codes 1–2 hold 44–45%: CJ `2020…share_code1+code2` 0.2074+0.2424; `2022` 0.2156+0.2329. Code 5 ~8%: 0.0813/0.0815. Code 6 15–16%: 0.1481/0.159. Grade code 6 >25%: 0.2866/0.2604.
- Probit gap definition: CJ `notes[3]`. Senior-high item definition: F14S Amendment item 2. Reference periods unstated: CJ `notes[1]`.

**F14b** (8 paras + Table F14a).
- Arm mapping, pandemic year: F14S Amendment item 1. Gates: F14R gates table; F14J `gates` (rerun gate only in F14R).
- Table F14a, every cell: F14J `A.base_vs_2022.*` and `A.nored_vs_2020.*` (`pre_take_up`, `pre_ratio_q4_q1`, `hs_any_tutoring_academic`, `hs_term_tutoring_academic_sens` [share 0.035/0.091, shown as 4%/9%], `hs_any_gap40_academic`, `track_probit_gap_local`, `track_probit_gap_all` [0.8882; 0.5943–1.2569], `track_probit_gap_all_noexit` [0.7985; 0.5919–1.0166], `rank_class`, `rank_grade` [loss medians 2.7854/4.3083], `tests_2016_R2`). CFPS SEs: same keys `cfps_se`.
- "2.8 to 4.1 times across the middle 90%": F14J track p05/p95 0.5642/0.8225 ÷ 0.1991. "about 3.5 times": 0.7054/0.1991 (against 2020: 4.0).
- Group cells ~60 respondents: HB §4; CJ `2020.national.T16_ordinary_hs_16_18.acad.stats.gap40` n_min 60.
- Rank categories 53.3/37.0/9.7: F14S "Reported-rank categories". Loss formula: F14S "Rank-shape loss".

**F14c** (4 paras + Table F14b). F14J `B.<e>.{gap, gap_change_vs_own_pre_eff, T, rank_class22_top, rank_class22_bottom, rank_class22_loss, share_pupils_changing_academic_seat, pre_reg_bias, share_post_reg_below_true}`. Paired-change ranges from `gap_change_vs_own_pre_eff` p05/p95. 0.29 SD trial average: existing Table B2 (Nickow et al., 2024).

**F14d** (3 paras + Table F14c). F14J `C.<e>.{total_gap, share_home, share_zone, share_tutoring, share_settings_tutoring_gt_zone, share_settings_tutoring_gt_home}`. 9.1%: existing Table F1.

**F14e** (3 paras). Assumed vs emergent: brief point 4, existing Sections B and D. Limits: F14S, RS limits. No Yang conversion: RR caveats. Parked v1.4: PL §1–2 (5,120 IDs, refitted comparison, policy vs pandemic attribution); A2 items 4, 8, 9 (exposure, synthetic recovery, survey definitions); F14S "Origin" (outside review recommended bounded F14; plan parked for a later methods paper).

**F14r** (10 paras + Table F14r).
- Design, rules, grid, rescaling: RS. Amendment 1 (primary comparison profiled vs profiled-at-zero; independent noise at 0/0.6/1.0; expected take-up gate; Q4/Q1 band reporting; no combined rule): RS Amendment items 1–5, 7.
- Gates: RJ `gates` (342/342; 33,858/33,858; max realised spread 0.0076; 2,052/2,052 on 58 columns).
- Table F14r: lin `<e>.{profiled_loss, best_value, share_at_grid_boundary, median_profiled_minus_profiled_at_0, share_profiled_le_profiled_at_0, gap_at_best, pre_reg_bias_at_best}`; push-ahead column = `RJ.profiles.linear_nonneg.<e>.profiled_loss`.
- Independent noise 2.4/3.1/6.4: `RJ.profiles.linear_indep_noise`. Bottom suppression 0.7/3.4/7.3: `RJ.profiles.bottom_suppression_or_frozen`. Q4/Q1 3.9→3.0 and 72–100%: lin `q4q1_at_best`, `share_q4q1_in_band_at_best`. In-band profile 3.6/6.1: `RJ.profiles.linear_in_grad_band`.

## Coordinator corrections applied

1. Track gradient stated as ~3.5× at the median and 2.8–4.1× across settings; only "outside 2 SE" stated as universal.
2. Senior-high item mapped to any senior-high tutoring; term-time failure stated (0.153 vs 0.353/0.336).
3. 0.3 SD described as close to the 0.29 SD trial average, not "far above"; gap ~28 at 0.3, 30–32 at 0.6–1.5.
4. F14r at 0.6 SD: "nearly as well"; 42% (0.415) of settings no worse.
5. No re-screening at large effects stated as a limit (F14c and F14e).
6. Section labels are exactly F14 and F14r.

## Deliberately left unchanged (claims the evidence weakens)

- **Table B8 and D text, pre-zhongkao Q4/Q1 window 2.5–6.0 (Wei 4.0).** National CFPS gives 2.16 (2022) and 2.40 (2020). Flagged in D2 (#4), not changed: the window is part of the frozen design.
- **Table B2 PRE_SLOPE "Literature (fit target)".** Same issue; left.
- **D3 "national cognitive-test estimates straddle the frozen 8%–17% window".** The design-based 2016 export gives a much lower observed R² (0.014–0.033). Qualified by #5, sentence kept (different measure: net assets, 2020/2022).
- **F5 and Table F5 "headline ratios remain similar".** Still true as computed, but rests on Yang moments the export could not reproduce. Qualified by #7.
- **F1 / Table F1 shares (tutoring 9.1%).** Consistent with F14d (median 5–12% at 0–0.15 SD); left.
- **F4 "tutoring outweighs home in 9.4% of refitted settings".** Different design (refit); left, cross-referenced.
- **Robustness claims throughout D and F** ("gap broadly stable"). Still hold, but F14e now says the stability partly reflects the wealth screen and that the first-gate gradient is overstated relative to national data.
- **Abstract "four empirical screening criteria"** and title "Calibration": left; F14 is described as a check, not a calibration.

## Problems found in the evidence

1. `originals/companion.txt` named in BRIEF.md does not exist. Text was extracted from the docx instead.
2. **HB vs CJ standard errors differ.** HB: 2022 take-up SE 0.019, ratio SE 0.56; 2020 SE 0.019, ratio SE 0.41. CJ (rev 2): 0.021, 0.5122, 0.0213, 0.5309. The paper uses CJ. HB appears to describe an earlier revision.
3. **Senior-high reference period.** HB §4 calls the item "term-time"; CJ `notes[1]` and F14S Amendment item 2 say no reference period is stated. F14S also calls the 12–15 item "past-year", which CJ notes do not support. The paper states that reference periods are unknown.
4. **"About 3.5 times" (F14R, BRIEF)** holds only against 2022 at the median; against 2020 it is 4.0, and across settings 2.8–4.1 (2022).
5. **"Moves by under 1 point" from 0 to 0.15 SD (F14R).** True of paired changes against each setting's own value (−0.62 to +0.77). The cross-setting median gap moves 25.06 → 26.12 (1.06). Wording in the paper uses the paired version.
6. **F14r "consistent with effects up to about 0.6 SD" (RR) / "fit as well as zero" (BRIEF).** Under the Amendment's primary comparison only 22%, 29% and 42% of settings fit at least as well as at zero at 0.15, 0.30 and 0.60 SD (median paired increase about 0.5). The paper says "nearly as well".
7. **F14r realised take-up spread** reached 0.0076, above the original spec gate of 0.005. Amendment 1 moved the gate to expected take-up (held to 1e-9) before the full run, so this is reported as descriptive, but it should be visible.
8. **Gate 5 (fresh-process rerun)** appears in F14R only, not in F14J `gates`.
9. **Compute estimates for v1.4 conflict** (A2: 538 core-hours; Review B: 100–230). Not used in the paper.
10. **"Astra scope note"** (stop v1.4, do bounded F14) is not in `evidence/reviews/`; A2 itself says "proceed with implementation". The paper relies on F14S "Origin" for the recommendation.

## Follow-up (coordinator, 13 Dec): Yang 2020 moment and the 45.9% rate

The docx was rebuilt from the original with the revised text. Every change is still a tracked insertion. Rejecting all changes again reproduces the original exactly (1,682 of 1,682 paragraphs), and the validator passes.

| # | Location | Old (short) | New (short) | Evidence |
|---|---|---|---|---|
| 7 (revised) | F5 para, tracked insertion at end | "did not reproduce Yang's 0.678 and 0.375… academic 0.251/0.224… 0.873/0.860… stress test" | Our definition gives 35.5% (2020) and 39.7% (2022) against his 67.8% and 37.5%. In 2020 only class attenders were asked about spending. His fallback (total minus school spending), applied to the national files, gives about 70% (2020) and 37% (2022). Graded probable, because his pipeline was not rerun. Both F5 ensembles keep a band around 67.8%, so F5 is a stress test. Ends with his ω point. | `yang_check/cfps_yang_imputation_check.json`: `2020/2022.ours_class_or_reported_spend.weighted` 0.355/0.397 and `yang_rule_NA_as_0.weighted` 0.700/0.366 (unweighted 0.704/0.368). Fallback rule: `cfps_yang_imputation_check.py` docstring (R L144-150). Routing and wording: `out/YANG_ASSESSMENT.md` §2.1, §2.2, §5. His 67.8%/37.5%: Yang (2026) Fig. 1, §3.2. The 0.835 "NA dropped" figure is not used (YANG_ASSESSMENT §2.2). |
| 13 | F14b, after "Without the restriction, pre-exam take-up is too high (0.337…)" | none | The 0.337 differs from F5's 45.9% implied pre-ban rate by definition. 45.9% counts tutoring at any stage (pre-exam or senior high), to match Yang's ages 12–18. 0.337 is pre-exam take-up across the whole cohort, the counterpart of academic classes at 12–15. | `evidence/yang/RESULTS_CFPS.md` Phase 2 (lines 64-65 define the any-stage measure; line 74 gives 0.459, the no-ban median); F14J `A.nored_vs_2020.pre_take_up.model.median` 0.3368 |

**45.9% vs 33.7%: neither number is wrong.** Both are medians of the no-ban arm over the 342 frozen settings.
- 45.9% is any-stage participation: pre-gate take-up or senior-high term or holiday take-up among academic pupils (RESULTS_CFPS.md).
- 33.7% is pre-exam take-up only.
- The any-stage rate is the union of the two stages, so it must be at least the pre-exam rate.
- 2026c §5.4 and the companion's F5 both use 45.9% correctly as Yang's any-stage counterpart. Neither number was changed.

**Problem for the 2026c editor.**
- 2026c §5.4 says that Calibration B "replac[es] the CIEFR quartile ratio with Yang's income-gap band". It also says that only "Calibration A's band around 67.8%" excludes the national level.
- In the companion's F5 and in RESULTS_CFPS.md, both A and B keep all three Yang bands, including the band around 67.8%. B only drops the CIEFR ratio.
- So the band issue applies to both ensembles. The companion now says "Both ensembles".

## Follow-up 2 (verifier fixes from out/VERIFY_NUMBERS.md, 13 Dec)

I rebuilt the file from the original with the text below. All changes are still tracked. Reject-all restores 1,682 of 1,682 paragraphs. The validator passes, and the inserted text contains no em dashes.

| # | Location | Old (short) | New (short) | Evidence |
|---|---|---|---|---|
| 5 (revised) | D3, tracked insertion | "compatible … only if … 0.35–0.45" | "compatible … in most settings if … about 0.35–0.45, in 31% at 0.55 and almost never at 0.65" | F14J `A.tests_2016_R2.share_compatible_by_r` 0.623/0.921/0.31/0.003 (VERIFY B1) |
| 8 (revised) | Table E1, regression row insertion | "under remedial purchasing it understates" | "under the remedial rules that best fit the rank data at effects of 0.6–1.5 SD, it understates" | RJ lin `pre_reg_bias_at_best`: −0.15/−0.17 at 0.15/0.30; −0.43/−0.64/−0.68 at 0.6/1.0/1.5 (VERIFY B2) |
| 7 (revised again) | F5 insertion, routing sentence | "asked about tutoring spending only for children who attended a class" | "the child tutoring-spending question was skipped, coded not applicable, for children who had not attended a class; in 2022 it was asked of everyone" | YC `2020.share_imputed_among_non_attenders` 0.843 (not 100%) (VERIFY B3) |
| 7 (added) | F5 insertion, after "…better target." | none | "Filter B’s income-gap band comes from the same constructed rule, pooled over 2018 and 2020." | Yang R L652-731, via VERIFY B4 and the adjudication |
| 7 (revised) | F5 insertion, last sentence | "his central point …" | "his central qualitative point … although the size of his benchmark losses was calibrated with the 2020 level as a target" | Yang calibration pipeline L693-713, via VERIFY B4 |
| F14 intro | Amendment sentence | "added a fresh-process rerun to the gates" | "implemented the fresh-process rerun gate" | F14S gate 5 and Amendment item 5 (VERIFY B5) |
| Table F14a | Rank rows, "Model 5th–95th" | "—" ×2 | "n/a" ×2 | VERIFY B6 |

**Not applied (not requested):**
- VERIFY B7: renumber Tables F14a–c to match their subsections.
- Verifier note: R2zk pass shares at large effects, from raw `f14_ab.csv`. These are not in the summary JSON, so "does not show" stays.

## Follow-up 3 (Astra editorial pass, 13 Dec)

I rebuilt the file from the original. All changes are still tracked. Reject-all restores 1,682 of 1,682 paragraphs, the validator passes, and the inserted text contains no em dashes.

| # | Location | Old (short) | New (short) | Evidence |
|---|---|---|---|---|
| 14 | F5: new Table F5b and note, after Table F5 and before F6 | none | Four constructions: published 67.8/37.5; reported class or spend 35.5/39.7; his rule with missing counted as 0, 70.0/36.6 (his R code); his rule with missing excluded, 83.5/40.2 (sensitivity only). The note explains the R logic and says the 2020 figure is sensitive to how residual missing values are handled, so the Figure 1 pipeline matters. | YC `2020/2022.ours_class_or_reported_spend.weighted`, `yang_rule_NA_as_0.weighted` (unweighted 0.704/0.368), `yang_rule_R_NA_dropped.weighted` 0.835/0.402. Published values: Yang (2026) Fig. 1. |
| 7 (revised) | F5 insertion | "…close to his figures in both years." | adds "(Table F5b)" | — |
| 2 (revised) | Abstract insertion | "median paired change … within one point" | "median paired deviation of the gap from each setting’s original effect stays within one point … (median gaps 25.1 and 26.1 at the endpoints)" | F14J `B.0.gap` 25.0608, `B.0.15.gap` 26.1178; `gap_change_vs_own_pre_eff` medians −0.62 to +0.77 |
| F14c | Reading paragraph | "median paired change stays within one point of each setting’s own value" | "median paired deviation of the gap from each setting’s original effect stays within one point" | Same keys |
| F14d | Intro paragraph | "These are medians of per-setting shares." | Each share is the Shapley value divided by that setting's six-mechanism explained gap (all on minus all off); medians reported | `f14_summary.py` L129-132 (`share = shapley_m / total`); `f14.py` L205 (`total = v[0] - v[63]`) |
| F14r | Remedial reading | "…fit nearly as well as zero." | adds: "a demonstrated compatible scenario, not an identified upper bound; the profiled loss has no formal rejection threshold" | RS "Reported (descriptive; no significance thresholds)" |
| F14r | Bottom-suppression paragraph | "best fit overall is a small or zero effect…" | "the best-fitting value is zero effect … The next tested value, 0.15 SD, fits appreciably worse under the same rules (median loss 3.36 against 0.68)" | RJ `bottom_suppression_or_frozen.0.profiled_loss` 0.6794; `.0.15.profiled_loss` 3.3561 |
| 10 (revised) | G1 insertion | none | Sentence saying f14_ab.csv, f14_c.csv, f14r.csv and gz_v5r.py will accompany the public replication release | File listing `research/guangzhou-final/f14/`, `f14r/` |

**Item 2 (the 36–42% range):** the companion does not use a 36–42% or 40–42% range for 2020, so nothing changed. The range appears in 2026c §5.4.

**Note on the 83.5% row.** The coordinator's first follow-up said not to quote this figure. YANG_ASSESSMENT §2.2 says the R-faithful rate lies between 0.700 and about 0.75. It is included now only on Astra's instruction, labelled "sensitivity only", and the note says it is not what his code does.

| lead (round 2) | Table F5b | Verifier suggested deleting the 83.5% row | Kept, labelled a sensitivity and not his code | Astra asked for disclosure; the label already says what his R code does |

## Round 3 (14 Dec 2026): F14r interpretation after Astra review 2

| Where | Was | Now | Source |
|---|---|---|---|
| F14r "Remedial purchasing" para | ...not an identified upper bound: the profiled loss has no formal rejection threshold. | ...not an identified upper bound. With all twelve rules at zero too, 30/342 (9%) fit as well at 0.60 SD; bottom suppression best at zero in 337 | `reviews/astra_2026-12-14/f14r_chi2_bounds.py` on `f14r.csv` + CFPS 2022 covariance |
| F14r "Large effects" para, appended | none | Post-hoc diagnostic: SPEC kept loss descriptive; chi-squared 2 df 95% point 5.99 for one rule, one setting; best-of-12 is lenient; met in 342/342 to 0.30, 290 at 0.60, 210 at 1.00, 1 at 1.50 (draw 16025, most remedial linear rule, loss 5.84); omitted error sources; within-setting likelihood ratios zero vs 0.60 (median 3.2 / 1.3 linear only, 5th-95th pct 0.9-22.8) not reported as overall evidence | same |
