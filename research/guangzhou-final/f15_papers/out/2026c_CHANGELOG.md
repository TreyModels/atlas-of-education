# 2026c Shadow Education: changelog (13 Dec 2026)

Output: `out/2026c_tracked.docx`. Every change is a Word tracked change, author "Claude" (22 insertion marks including 8 paragraph marks, 4 deletions,
8 new paragraphs; reject-all restores the original text, checked). Checked with the docx skill validator (`--original`, `--author Claude`: all validations passed, no
untracked edits). The file opens in python-docx and macOS textutil/QuickLook. LibreOffice and Word are not installed on
this Mac, so the redline view itself could not be rendered here; the XML carries standard `w:ins`/`w:del` marks.
Companion section labels follow the coordinator's instruction: "F14" and "F14r".

Evidence abbreviations: **CFPS** = `evidence/cfps/cfps_export_v14.json`; **F14** = `evidence/f14/f14_summary.json`
(and `RESULTS_F14.md`); **F14r** = `evidence/f14r/f14r_summary.json` (and `RESULTS_F14R.md`); **YC** =
`yang_check/cfps_yang_imputation_check.json` (lead's aggregate run); **Yang** = `evidence/yang/yang2026_text.txt`.

## Changes

| # | Location | Old (short) | New (short) | Evidence for every number |
|---|---|---|---|---|
| 1 | Abstract, after "...0.072 to 0.002 standard deviations." | (none) | CFPS class rank allows pre-exam effects up to about 0.6 SD only if weaker pupils buy more; where remedial buying is needed, a regression understates the effect by 0.4 to 0.7 SD. | 0.6 SD: F14r `profiles.linear_optimistic["0.6"].profiled_loss.median` 3.09 vs `["0"]` 2.46; `share_profiled_le_profiled_at_0` 0.415. 0.4-0.7: `pre_reg_bias_at_best.median` −0.43 (0.6), −0.64 (1.0), −0.68 (1.5). |
| 2 | §1, para 6 ("The clearest result..."), after "...influences demand." | (none) | National CFPS class-rank check points the same way for the entrance exam; large effects fit only with remedial buying, and a regression then misses much of the effect. | As row 1. "Much": bias/effect = 0.43/0.6, 0.64/1.0, 0.68/1.5 (45-72%). |
| 3 | §2.1, para 2, citation list after "one-to-one arrangements" | (Liu...; Liu & Bray, 2025; Yang, 2026) | Yang, 2026 deleted | Yang does not document local demand shifts; he models a black market as a scenario with assumed access costs (Yang pp. 5-6, note 6 p. 30, pp. 19-20). See YANG_ASSESSMENT §1. |
| 4 | §5.1, new paragraph after "It leaves the attribution exercise separate." | (none) | F14-B/C: effect 0-1.5 SD, purchasing fixed; gap moves <1 pt at 0-0.15; ~+2 at 0.3; +4 to +6 at 0.6-1.5. Tutoring share 5% → 17% (0.3) → 36% (1.5). Passes teachers ~0.3 SD in half; passes home 14% (0.3), 42% (1.5). Wealth screen not re-applied. | F14 `B[e].gap_change_vs_own_pre_eff.median`: −0.62 (0), −0.19, +0.21, +0.77 (0.15), +2.18 (0.3), +3.95 (0.6), +5.47 (1.0), +5.58 (1.5). F14 `C[e].share_tutoring.median` 0.054, 0.173, 0.355; `share_settings_tutoring_gt_zone` 0.512 at 0.3; `share_settings_tutoring_gt_home` 0.135 (0.3), 0.421 (1.5). 0.288 SD: Nickow et al. (2024), as already cited in paper §2.3. Screen caveat: coordinator correction 5; RESULTS_F14 B setup. |
| 5 | §5.2, new paragraph after "...membership of the top tenth shifts." | (none) | CFPS 2022 class-rank take-up 22.5 / 22.6 / 12.2%; frozen pre-exam demand wealth-only, so regression bias −0.002 to −0.010 SD; rank fit loss 2.5 → 7 (0.3) → 39, 62 (1.0, 1.5); senior-high regression below assigned gain in ≥99.4% at every effect. | F14 `A.base_vs_2022.rank_class.cfps_top_mid_bottom` [0.225, 0.2264, 0.1216]; F14 `B[e].pre_reg_bias.median` −0.0019 to −0.0098; `B[e].rank_class22_loss.median` 2.47, 7.34, 38.87, 61.76; `B[e].share_post_reg_below_true` min 0.994 (at 0.15). |
| 6 | §5.2, new paragraph (F14r fit) | (none) | Remedial buying fits up to ~0.6 SD: loss 3.1 vs 2.5, ~41% of settings at least as good; at 1.0 SD 71% need most remedial rule, loss 4.8; 1.5 SD no fit (14.5); best overall is small/zero effect with weakest buying less; gap 25-28 pts at every best fit. | F14r `profiles.linear_optimistic`: `profiled_loss.median` 2.46 (0), 3.09 (0.6), 4.75 (1.0), 14.45 (1.5); `share_profiled_le_profiled_at_0` 0.415 (0.6); `share_at_grid_boundary` 0.708 (1.0); `gap_at_best.median` 25.1-27.8. Bottom suppression best (loss 0.7): RESULTS_F14R "Bottom suppression". "Nearly as good", not "as good": coordinator correction 4. |
| 7 | §5.2, new paragraph (bias) | (none) | Understatement median 0.43 SD at 0.6, 0.64-0.68 at 1.0-1.5; 0.15 SD hidden at 0.15; independent-noise check 3.1 (0.6), 6.4 (1.0); 15-16% code 6 ("school does not publish ranks"). | F14r `pre_reg_bias_at_best.median` −0.4326, −0.6431, −0.6787, −0.1475 (0.15). Independent noise: RESULTS_F14R table column 3 (3.1, 6.4). Code 6: CFPS `[2020/2022].national.R_class_rank_kr425_12_15.stats.share_code6` 0.148, 0.159. |
| 8 | §5.3, new paragraph after "...net equity sign remains undetermined." | (none) | CFPS Q4/Q1 academic take-up 2.40 (2020), 2.16 (2022), SE ~0.5; model ban raises 2.7 → 3.9; leans against strict differential compliance. | CFPS `[2020/2022].national.T_tutoring_12_15.acad.stats.ratio_q4_q1` 2.4044 (SE 0.5309), 2.1616 (SE 0.5122); F14 `A.nored_vs_2020.pre_ratio_q4_q1.model.median` 2.72, `A.base_vs_2022.pre_ratio_q4_q1.model.median` 3.92. |
| 9 | §5.4 heading | Stability under external CFPS tutoring recalibrations | National survey checks and Yang's (2026) tutoring moments | — |
| 10 | §5.4, new first paragraph (F14-A) | (none) | Levels fit: pre-exam with ban 23.1 vs 22.4 (SE 2.1), 58% within 2 SE; no ban 33.7 vs 25.1 (2020), 28%; senior-high any 34.2 vs 35.3/33.6. No reference period; term-time alone 15 vs 35. Gradients poor: Q4/Q1 3.9 vs 2.2 (24%); senior-high gap +0.21 vs +0.02/+0.11; track gradient 2.8-4.1× national, outside 2 SE everywhere; not like-for-like. | F14 `A.base_vs_2022.pre_take_up` (0.2312; 0.224, SE 0.021; 0.582); `A.nored_vs_2020.pre_take_up` (0.3368; 0.2505; 0.278); `A.base_vs_2022.hs_any_tutoring_academic` (0.3417; 0.3529) and `A.nored_vs_2020.hs_any_tutoring_academic` 0.3362; `hs_term_tutoring_academic_sens` model 0.1532 vs 0.3529; `pre_ratio_q4_q1` 3.92 vs 2.16, 0.24; `hs_any_gap40_academic` 0.2113 vs 0.0234, `A.nored_vs_2020.hs_any_gap40_academic` 0.1095; `track_probit_gap_local` p05 0.5642 / p95 0.8225 ÷ 0.1991 = 2.83-4.13, `share_within_2se` 0.0. Coordinator corrections 1 and 2. |
| 11 | §5.4, para 2 ("Because the frozen model's...") | sits below national CFPS 2018–2022 estimates in Yang (2026) (67.8% pre-ban, 37.5% post-ban, ...) | sits below the national CFPS participation rates Yang (2026) reports for children aged 12 to 18 (67.8% in 2020 before the ban, 37.5% in 2022 after it, ...) | Yang p. 7 (§3.2, Fig. 1) and p. 27 (2020 wave, ages 12-18). The old "2018–2022" mislabelled single-wave values. |
| 12 | §5.4, new paragraph (Yang reproduction) | (none) | Ours: 28.9% (SE 1.4) 2016 vs 26.5; 39.7% (SE 2.1) 2022 vs 37.5; 35.5% (SE 2.5) 2020 vs 67.8. 2020 routing; fallback imputation reproduces ~70% (2020), 37% (2022); not his pipeline. Calibration A band excludes national level; 2020-2022 roughly flat (36-42% vs 40%). | CFPS `[wave].national.Y_yang_population_12_18.class_or_spend.stats.mean` 0.2892/0.014, 0.3966/0.0206, 0.355/0.0247. Routing: `Y_spend_item_routing_12_18.crosstab_class_by_spend` (2020 class_no skip n 1,420; 2022 class_no zero 0.9046). YC `2020.yang_rule_NA_as_0.weighted` 0.700, `2022...` 0.366. Code: Yang `data_processing_submission.py` L418; `calibration_estimation_submission.R` L145-165, L431-434. 36-42%: 0.355 + 0.648 × (0.075 to 0.095), from `class_only` 0.3524 and 2022 class_no positive share (n 100 of ~1,340; weighted zero 0.9046). Band: companion F5 ±25% of 0.678 = 0.51-0.85. Yang values: p. 7. |
| 13 | §5.4, new paragraph (scope of disagreement) | (none) | Does not touch Yang's central argument; ω governs ban case; model units, no score effect; no conversion; ranking at lower target needs recalibration. | Yang pp. 13-14 (Table 8), p. 20, pp. 24-25 (eqs. A8-A13); YANG_ASSESSMENT §2.10, §2.12. No numbers. |
| 14 | §8, para 2, after "...the estimates in Table 2." | (none) | National class-rank data allow sizeable effects only if weaker pupils buy more, and a regression then hides much of the gain. | As rows 1 and 7. |

## Claims the new evidence weakens (not changed unless listed above)

- **§5.3 Double Reduction equity sign.** The +0.20-point differential-compliance component assumes poorer families
  complied more. National CFPS shows the quartile ratio flattening (2.40 → 2.16), not steepening (row 8). I added the
  evidence but kept "undetermined", because one national pair with SEs of about 0.5 cannot settle Guangzhou.
- **§5.4 Calibrations A and B.** Both were centred on Yang's 0.678, which we cannot reproduce from the named items.
  The Shapley stability result stands, but A and B are now stress tests, not better targets (row 12). The companion's F5
  text also calls Yang's moments "CFPS 2018–2022"; its editor should align it.
- **Abstract and §5.1, 9.1% tutoring share.** Unchanged, but F14-C shows the share rises to 17% at 0.3 SD (about the
  pooled experimental estimate) and 36% at 1.5 SD (row 4). The 9.1% is conditional on the 0-0.15 SD prior.
- **Table 1, "stressed at 2×–8×".** F14 now stresses the pre-exam effect to 1.5 SD (10× the prior ceiling). Table cell
  left as is; the new §5.1 paragraph reports it.
- **Pre-exam purchasing.** The frozen pre-exam demand is wealth-only, and its bottom-rank take-up is too high
  (0.185 vs 0.122; F14 `A.base_vs_2022.rank_class.model_bottom`). The best fit overall is bottom suppression (weakest
  buy less) at small or zero effect. The paper's purchasing description (§4.1 item 5) concerns senior-high rules and is
  still accurate.
- **§2.1 "the functional form of remedial demand an empirical unknown".** Still true and now sharpened: the national
  rank data cannot separate effect size from purchasing rule (rows 6-7).
- **Track gradient.** The model's academic-track wealth gradient is 2.8-4.1 times the national figure. The paper does
  not headline this, but the sorting mechanics behind tutoring's share run through the same first gate.

## Problems found

1. **Lead's Yang check, alternative column.** `yang_rule_R_NA_dropped` (0.835 in 2020) sets a row to missing whenever
   tutoring spending or the class item is missing. In R, `(!is.na(t) & t > 0)` is FALSE, not NA, for missing t, so
   `tutor_any` is NA only when the class answer is missing and spending is not positive (R L431-434). The R-faithful
   rate lies between 0.700 and about 0.75. Do not quote 0.835. Details in YANG_ASSESSMENT §2.2.
2. **The lead's check is not Yang's exact sample.** n about 2,370 vs his 2,461; proxy-first record merge vs his
   self-report-first merge; our broader class indicator (`any` includes tutoring types beyond `wt1`). The 2-3 point
   residual (0.704 unweighted vs 0.678) is consistent with this. Graded "probable error", not "confirmed".
3. **RESULTS_F14R caveat overstates the independent-noise check.** It says the check gives "nearly the same result".
   Its own table shows 3.1 vs 3.1 at 0.6 SD but 6.4 vs 4.8 at 1.0 SD. I wrote "about the same at 0.6 SD and worse at
   1.0 SD".
4. **BRIEF point 1** ("about 3.5× ... in every setting") is a median; the 5-95% range is 2.8-4.1× (F14
   `track_probit_gap_local`), as the coordinator corrected. I used the range.
5. **BRIEF point 3** ("with remedial purchasing, effects up to about 0.6 SD fit as well as zero") overstates F14r: the
   median loss is 3.1 vs 2.5 and only 41.5% of settings fit at least as well. I wrote "nearly as well".
6. **"45.9%" implied pre-ban rate (§5.4, unchanged).** F14-A reports the frozen no-ban pre-exam take-up as a median
   33.7% (ages 12-15 comparison). The 45.9% comes from the companion's F5 and appears to be a different construct
   (implied pre-ban participation before the ban reduction). I left it but the two should be reconciled in the
   companion.
7. **Our docking of Yang's model** gives baseline participation 0.643 vs his 0.679 (`our_docking_of_yang_model/yang_dock.json`),
   probably seed or N. Not used in the paper.
8. **Rendering.** No LibreOffice or Word on this Mac, so the redline view was not rendered visually. Validation and
   text extraction passed.

## Revisions after the Yang adjudication (`out/YANG_ADJUDICATION.md`)

All still tracked; rows 12 and 13 above now carry this wording.

| # | Location | Old (short) | New (short) | Evidence |
|---|---|---|---|---|
| 15 | §5.4 Yang para 1 | unable to reproduce from the items his paper names | ...from the definition his paper gives | Paper names no CFPS items; only his code does (DP L70-83, L386). Adjudication must-fix 1. |
| 16 | §5.4 Yang para 1 | survey asked about tutoring spending only for children who attended a class; in 2022 it asked everyone | child tutoring-spending question was skipped, coded not applicable, for non-attenders; asked of everyone in 2022 | CFPS `2020.national.Y_spend_item_routing_12_18` (class_no structural skip n 1,420). Inferred from codes, questionnaire not checked. Should-fix 5. |
| 17 | §5.4 Yang para 1 | so this is my best reconstruction rather than a confirmed account | How the rule treats skipped children is clear from his code; that it produced his exact 2020 figure is very likely but not certain (Fig. 1 script not in supplement; his pipeline not run) | Adjudication §2 grades: mechanism confirmed; 0.678 probable, close to confirmed. Should-fix 7. |
| 18 | §5.4 Yang para 1 | Calibration A's band around 67.8% excludes... so A is a stress test | Both calibrations keep a band around 67.8%; B's income-gap band comes from the same rule pooled over 2018-2020; both are stress tests | Companion 2026b F5: "Filter A retains all four frozen Guangzhou targets plus the three CFPS bands (n = 97); Filter B drops the CIEFR quartile ratio (n = 317)". Gap rule: R L652-731. Must-fix 4-5. |
| 19 | §5.4 Yang para 1 | not a fall of 30 points | rather than the fall of about 30 points in his series | Should-fix 6. |
| 20 | §5.4 Yang para 2 | This does not touch the central argument | does not bear on the central qualitative argument, although the size of his benchmark losses was calibrated with the 2020 level as a target | CP L693-713 (0.678 target, tolerance 0.02); Table 5 p. 11. Must-fix 2. |
| 21 | §5.4 Yang para 2 | calibrated from family choices, not test scores | Its scale is calibrated from family choices; only ω draws on test-score associations | Yang eqs. A8-A13, pp. 24-25. Must-fix 3. |
| 22 | §5.4 para "Because the frozen model's..." (original text) | replacing the CIEFR quartile ratio with Yang's income-gap band retains 317 settings (Calibration B) | dropping the CIEFR quartile ratio while keeping Yang's bands retains 317 settings | Companion F5 wording (as row 18). The original 2026c sentence conflicted with the companion. |

Not changed: the adjudication's optional note that "matches the level of tutoring at both stages" is supported for
2022 but not 2020. "Stages" here means pre-exam and senior high; the paragraph already reports the weaker 2020 fit
(33.7% vs 25.1%, 28% of settings within 2 SE).

## Revisions after the number verifier (`out/VERIFY_NUMBERS.md`)

All still tracked (inside the inserted paragraphs); reject-all still restores the original text (checked).

| # | Location | Old (short) | New (short) | Evidence |
|---|---|---|---|---|
| 23 | §5.4 F14-A para | It matches the level of tutoring at both stages | Under the ban it matches... | F14 `A.base_vs_2022.pre_take_up` share_within_2se 0.582 vs `A.nored_vs_2020` 0.278 |
| 24 | §5.4 F14-A para | Three gradients fit poorly; senior-high gap +0.21 vs +0.02 / +0.11 | Two gradients fit poorly; senior-high gap (+0.21) close to 2020 +0.11 (86% within 2 SE) but steeper than 2022 +0.02 (28%) | F14 `A.nored_vs_2020.hs_any_gap40_academic` (0.2113; 0.1095; 0.86); `A.base_vs_2022.hs_any_gap40_academic` (0.0234; 0.275) |
| 25 | §5.4 F14-A para | 2.8 to 4.1 times the national 2022 figure across settings | about 3.5 times in the median setting (2.8 to 4.1 times across the middle 90% of settings) | F14 `A.base_vs_2022.track_probit_gap_local` median 0.7054, p05 0.5642, p95 0.8225; CFPS est 0.1991 |
| 26 | §5.2 F14r para | about 41% of settings | about 42% | F14r `linear_optimistic["0.6"].share_profiled_le_profiled_at_0` 0.415 |
| 27 | §1 intro insertion | Large tutoring effects fit those data | Tutoring effects up to about 0.6 SD fit those data | F14r rows 1, 6 |

## Revisions after Astra's editorial pass (13 Dec 2026)

All changes are tracked (author Claude). I rebuilt the file from `originals/`. The validator passed with `--author Claude`: 313 to 323 paragraphs, 33 revision ids. Reject-all restores the original text exactly: 313 = 313 paragraphs, with the original two drawings only. No new compute.

| # | Location | Old (short) | New (short) | Evidence |
|---|---|---|---|---|
| 28 | §5.2, after the F14r bias paragraph | (none) | New Figure 3 (image `figure/fig_f14r.png`, 7.0 x 3.3 in) and caption in the Figure 2 caption style. The caption covers: no new simulation; F14r; selection on true prior performance, the optimistic-bound version; medians over 342 settings with IQR bands; Panel A loss vs CFPS 2022 on a log scale; Panel B true minus estimated; the three rules; the dotted line. Text refers to it twice ("Figure 3 shows the results"; "Figure 3, panel B"). | `figure/fig_f14r_data.csv`; SPEC_F14R rule grid (bottom suppression 0.25/0.5/0.75) |
| 29 | §5.2 F14r para | holding the number of buyers fixed | holding expected participation fixed; realised take-up varies by at most 0.76 percentage points across rules | F14r `gates.realised_take_up_spread_max` 0.0076 |
| 30 | §5.2 F14r para | (none) | Best fit overall is no effect with bottom suppression (median loss 0.68). Best linear rule: 2.46 at zero, 3.09 at 0.6 SD | fig CSV: bottom_suppression 0 = 0.679; best linear 0 = 2.458, 0.6 = 3.095; F14r `bottom_suppression_or_frozen["0"]` 0.6794 |
| 31 | §5.2 F14r para | allow / rule-out wording; "The national rank data therefore pin down the purchasing rule only once the effect is known" | "fit worsens at 1.0 SD (4.75)... much more at 1.5 SD (14.5)"; "The loss has no formal rejection threshold. An effect of 0.6 SD under remedial buying is therefore a compatible scenario, not an upper bound." "Pin down" sentence removed | fig CSV best linear 1.0 = 4.755, 1.5 = 14.45 |
| 32 | §5.2 bias para | (opened with 0.6 to 1.5 SD bias) | Leads with the modest case: at 0.15 SD the regression is short by 0.147 SD, almost the whole effect. Then gives 0.43 at 0.6 and 0.64 to 0.68 at 1.0 to 1.5 | fig CSV best linear understatement 0.15 = 0.147, 0.6 = 0.433, 1.0 = 0.643, 1.5 = 0.679 |
| 33 | §5.2 bias para | independent noise 3.1 / 6.4 | at 0.6 SD the loss moves 3.09 to 3.11 and the understatement 0.43 to 0.42 SD (at 1.0 SD: 4.75 to 6.35); "The mechanism does not depend on that foresight." | F14r `linear_indep_noise["0.6"]` loss 3.1102, bias −0.422; `["1.0"]` 6.3532 |
| 34 | §5.2 bias para | (none) | Strongest finding stated as identification: "These results do not show that tutoring has a large effect. They show how hard it is to identify its effect from observed participation and achievement." | Same rows |
| 35 | §5.1 F14 para | moves by less than a point (paired medians −0.6 to +0.8 points); widens by about 2 / 4 to 6 points | median paired change, measured from each setting's own original effect, stays under one point (−0.6 to +0.8); median gap 25.1 at zero and 26.1 at 0.15 SD; +2 and +4 to +6 described as median paired changes | F14 `B["0"].gap` 25.06, `B["0.15"].gap` 26.12 |
| 36 | §5.1 F14 para | Tutoring's median share of the gap | ... share of the gap explained by the six mechanisms (all on minus all off) | F14 SPEC Shapley definition |
| 37 | §5.1 F14 para | asks whether national survey data allow effects of that size | asks how well effects of that size fit national survey data | Wording only |
| 38 | §5.4 F14-A para | Without the ban it is 33.7% against 25.1% in 2020 | adds "(pre-examination tutoring at ages 12 to 15 only)" | F14 `A.nored_vs_2020.pre_take_up` |
| 39 | §5.4 [77], original text | (45.9%) | (45.9%, tutoring at either stage, matched to Yang's ages 12 to 18) | Companion 2026b F5 |
| 40 | §5.4 Yang para 1 | about 36% to 42% in 2020, allowing for children who pay ... | 36% in 2020, or about 42% if 2020 non-attenders are assumed to pay for tutoring as often as 2022 non-attenders did (labelled as a sensitivity assumption) | `yang_check/cfps_yang_imputation_check.json`; HANDBACK. The optional 83.5% missing-excluded figure is not added, to keep §5.4 short |
| 41 | Abstract, original text | Tracked deletion of the 15-spec sentence, the halving/doubling counts, 0.072 to 0.002, the 9.1% sentence and the boarder sentence; removal of my earlier inserted CFPS sentences | Shorter insertion that gives regression identification the most space: rank-driven buying makes the regression understate the senior-high gain in 341 of 342 settings under each of 15 specifications; without the rank rules the shortfall nearly vanishes; CFPS rank data fit best at no effect with the weakest buying less, yet 0.6 SD remains compatible if weaker pupils buy more, and a regression then misses most of it; tutoring is about a tenth of the placement gap; a boarder's gain depends on what the lesson displaces | Original abstract figures; F14r as above |
| 42 | §1 intro insertion | Tutoring effects up to about 0.6 SD fit those data only if weaker pupils buy more... | Data fit best at no effect with the weakest buying less; 0.6 SD remains compatible if weaker pupils buy more and a regression then misses most of it; "Observed participation and achievement alone cannot tell these accounts apart." | F14r as above |
| 43 | §8 inserted sentence | ...allow sizeable tutoring effects only if weaker pupils buy more... | sizeable tutoring effects remain compatible with them if weaker pupils buy more, and a regression then hides much of the gain | F14r as above |

Checks on the accepted text: no em dashes; no "validated"; no "rules out", "does not allow" or "pin down" in new text. The two hits for "pin down" and "significant" are in original sentences I did not touch. The figure is not visually checked in Word because Word is not installed; the XML follows the existing Figure 2 pattern, and the validator passes.

| lead (round 2) | Section 5.2 | "fits about as well as that (3.09)" | "fits nearly as well as that (3.09)" | Verifier round 2; matches 2026a/2026b |
| lead (round 2) | Figure 3 | Panel B lower limit -0.05 | -0.08 (point no longer clipped) | figure/fig_f14r.py |

## Round 3 (14 Dec 2026): F14r interpretation after Astra review 2

Post-hoc chi-squared (2 df) benchmark added as a diagnostic only; F14r SPEC fixed the loss as descriptive and that is stated. No claim of formal rejection; no overall likelihood ratio. All edits are inside Claude's 13 Dec insertions, so reject-all still restores the circulated original.

| Where | Was | Now | Source |
|---|---|---|---|
| Abstract | Yet an effect of 0.6 SD remains compatible with them if weaker pupils buy more, and a regression then misses most of it. | 0.6 SD within a conventional survey-error benchmark in 85% of settings, although only 9% fit as well as their own best zero-effect specification; a regression then misses most of that effect; at 1.5 SD one of 342 settings meets the benchmark (reviewer's wording plus the regression sentence) | `reviews/astra_2026-12-14/f14r_chi2_bounds.py` on `f14r.csv` + CFPS 2022 covariance: best-of-12 loss < 5.99 in 290/342 at 0.6, 1/342 at 1.5; 12-rule paired comparison 30/342 |
| §1 intro | 0.6 SD remains compatible if weaker pupils buy more | 85% within benchmark, 9% fit as well as best zero-effect specification | same |
| §5.2 F14r para | The loss has no formal rejection threshold. | 12-rule comparison (30/342; weakest-buy-less best at zero in 337); SPEC history; 5.99 benchmark explained as lenient post-hoc screen; 342/342 to 0.3 SD, 290 at 0.6, 210 at 1.0, 1 at 1.5; omitted error sources; 1.5 SD "incompatible in 341 of 342 settings rather than ruled out" | same |
