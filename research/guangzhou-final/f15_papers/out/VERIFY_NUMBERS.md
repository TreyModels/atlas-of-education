# Independent number check: 2026a, 2026b and 2026c tracked edits (13 Dec 2026)

Verifier: Claude, working separately from the editors. Read only. No scripts from `cfps_*` were run, no model runs, no git.

**Sources.**

- `evidence/f14/f14_summary.json` (F14J)
- `evidence/f14r/f14r_summary.json` (RJ)
- `evidence/cfps/cfps_export_v14.json` (CJ)
- the specs and RESULTS files
- `yang_check/cfps_yang_imputation_check.json` (YC)
- `out/YANG_ADJUDICATION.md`
- `evidence/yang/YANG_INVENTORY.md` and `yang2026_text.txt`, plus Yang's `sup/` R code

**Raw recomputation.** From `../f14/f14_ab.csv`:

- track probit gap median 0.705, p05/p95 0.565/0.825, 0 settings within 2 SE in either wave;
- pre-exam take-up 0.231, 58.2% within 2 SE;
- Q4/Q1 ratio 3.92;
- gap medians by PRE_EFF 25.06, 25.64, 26.03, 26.12, 27.85, 29.99, 32.35, 32.39.

All match F14J.

**Method.** Every `w:ins` and `w:del` run was extracted from `word/document.xml`. Each prose sentence or table cell carrying a number or an evidence claim was checked. Only non-OK items are listed in full.

## Global checks

| Check | 2026a | 2026b | 2026c |
|---|---|---|---|
| Reject-all restores the original (paragraph text compared with `originals/`) | Yes, 294/294 | Yes, 1,682/1,682 | Yes, 313/313 |
| All other docx parts byte-identical to the original | Yes | Yes | Yes |
| Inserted table rows tracked (`w:trPr/w:ins`) | n/a | 40/40 | n/a |
| Tracked-change author | Claude only | Claude only | Claude only |
| Em dashes in inserted text | 0 | **2** (Table F14a, two "—" cells) | 0 |
| "validated" / "significant" | none | none | none |
| CFPS figures labelled national, never Guangzhou | Yes | Yes | Yes |
| Cross-references resolve | "Section F14" and "F14r" exist in 2026b | Yes (see note B7) | Yes; "F14" and "F14r" exist |

## 2026a: 27 inserted sentences. 26 OK, 1 non-OK, plus 1 cross-paper item in unchanged text

| # | Location | Text | Verdict | Correct / supported wording and source |
|---|---|---|---|---|
| A1 | §5.4 new para 1 | "The model's probit gap ... is three and a half to four times the national figure" | OVERSTATED (imprecise, and inconsistent with 2026b/c) | 3.54x is the median against 2022 and 3.98x the median against 2020. Across the middle 90% of settings it is 2.8-4.1x against 2022 (F14J `A.*.track_probit_gap_local`). Replace with: "is about three and a half times the 2022 national figure in the median setting". |
| A2 | §5.4 para "To test whether the headline admission gap..." (original text, not edited) | "317 settings when replacing the CIEFR quartile ratio with Yang's income-gap band (Calibration B)" | WRONG (cross-paper) | Companion F5: "Filter B drops the CIEFR quartile ratio" and keeps all three Yang bands. 2026c has already corrected this. Replace with: "317 settings when dropping the CIEFR quartile ratio while keeping Yang's bands (Calibration B)". Optional: add that both calibrations rest on a 2020 moment that national CFPS does not reproduce (35.5% against 67.8%; Menefee, 2026b, F5). |

## 2026b: 281 inserted prose sentences and 201 numeric table cells. 276 sentences and all 201 cells OK, 5 sentences non-OK, plus 2 format items

| # | Location | Text | Verdict | Correct / supported wording and source |
|---|---|---|---|---|
| B1 | D3 "External CFPS wealth-score..." (end) | "compatible with that range only if those tests correlate with modelled skill at about 0.35–0.45" | OVERSTATED | At r = 0.55, 31% of settings are still compatible (F14J `A.tests_2016_R2.share_compatible_by_r`: 0.623/0.921/0.31/0.003). Replace with: "is compatible with that range in most settings if those tests correlate with modelled skill at about 0.35–0.45, in 31% at 0.55 and almost never at 0.65." |
| B2 | Table E1, regression row | "under remedial purchasing it understates the pre-exam effect by 0.4–0.7 SD" | OVERSTATED | 0.4-0.7 holds only at effects of 0.6-1.5 SD. At 0.15-0.30 SD the bias is -0.15 to -0.17 (RJ `linear_optimistic.*.pre_reg_bias_at_best`). Replace with: "under the remedial rules that best fit the rank data at effects of 0.6–1.5 SD, it understates the pre-exam effect by 0.4–0.7 SD". |
| B3 | F5 para (Yang) | "In 2020 the survey asked about tutoring spending only for children who attended a class; in 2022 it asked everyone." | OVERSTATED | Inferred from not-applicable codes. YC shows 84.3% of 2020 non-attenders imputed, not 100%. The adjudication (should-fix 5) and 2026c use the safer wording. Replace with: "In 2020 the child tutoring-spending question was skipped, coded not applicable, for children who had not attended a class; in 2022 it was asked of everyone." |
| B4 | F5 para (Yang), last two sentences | "Both ensembles keep a band around 67.8%..." / "None of this bears on his central point..." | OVERSTATED / incomplete (inconsistent with 2026c) | The Calibration B income-gap band uses the same rule pooled over 2018-2020 (R L652-731; adjudication must-fix 4). Yang's loss magnitudes are calibrated to 0.678 (CP L693-713). After "...rather than a check against a better target." insert: "Filter B's income-gap band comes from the same constructed rule, pooled over 2018 and 2020." Replace the last sentence with: "None of this bears on his central qualitative point that the case for a ban depends on how much tutoring builds lasting skill, although the size of his benchmark losses was calibrated with the 2020 level as a target." |
| B5 | F14 intro, amendment sentence | "...and added a fresh-process rerun to the gates." | WRONG (minor) | SPEC_F14 already listed gate 5 ("reruns of three settings in a separate process are bit-identical"). Amendment 1 item 5 *implemented* it. Replace with: "...and implemented the fresh-process rerun gate." |
| B6 | Table F14a, rank rows, column "Model 5th–95th" | "—" (twice) | Em dash | Replace each with "n/a". |
| B7 | Labels F14a-F14e vs Tables F14a-F14c | Table F14a sits in subsection F14b, Table F14b in F14c, Table F14c in F14d | Consistency (should-fix) | References resolve, but the offset invites misreading. Renumber the tables to match their subsections (Table F14b, F14c, F14d), or rename the export subsection. |

Spot-checked OK and worth noting:

- Every Table F14a/F14b/F14c/F14r cell matches F14J or RJ, including the CFPS SEs, which match CJ (0.021, 0.0213, 0.5122, 0.5309, 0.0303, 0.037, 0.0823, 0.0742, 0.163, 0.169).
- The definition of 45.9% matches `evidence/yang/RESULTS_CFPS.md` Phase 2.
- 0.29 SD (Nickow), Table B2 PRE_EFF 0-0.15, Table B8 window and Table F1 9.1% all match the original companion.
- The Yang figures 35.5/39.7 and about 70/37 match YC (weighted). The 0.835 column is correctly not used.

## 2026c: 78 inserted sentences. 73 OK, 5 non-OK

| # | Location | Text | Verdict | Correct / supported wording and source |
|---|---|---|---|---|
| C1 | §5.4 new para 1 | "Three gradients fit poorly. ... The senior-high wealth gap in tutoring is +0.21 in the model against +0.02 (2022) and +0.11 (2020)." | OVERSTATED (must-fix) | Against 2020, 86% of settings are within 2 SE (F14J `A.nored_vs_2020.hs_any_gap40_academic.share_within_2se` 0.86). 2026b says it is close to 2020. Replace with: "Two gradients fit poorly. ... The senior-high wealth gap in tutoring (+0.21 in the model) is close to the 2020 figure of +0.11 (86% of settings within two standard errors) but steeper than the 2022 figure of +0.02 (28%)." |
| C2 | §5.4 new para 1 | "It matches the level of tutoring at both stages." | OVERSTATED | The no-ban 2020 comparison is within 2 SE in only 28% of settings. 2026a and 2026b both qualify the claim with the restriction. Replace with: "Under the ban it matches the level of tutoring at both stages." |
| C3 | §5.4 new para 1 | "2.8 to 4.1 times the national 2022 figure across settings" | OVERSTATED (minor) | That is the 5th-95th range. Raw extremes are 2.7-4.3x. Replace with: "about 3.5 times the national 2022 figure in the median setting (2.8 to 4.1 times across the middle 90% of settings)". |
| C4 | §5.2 new para (F14r) | "about 41% of settings fit at least as well" | Inconsistent with 2026b Table F14r (42%) | RJ `linear_optimistic["0.6"].share_profiled_le_profiled_at_0` = 0.415. Replace with: "about 42% of settings". |
| C5 | §1 para 6 | "Large tutoring effects fit those data only if weaker pupils buy more" | OVERSTATED | 1.5 SD fits under no rule, and 1.0 SD fits worse than zero even at the most remedial rule (RJ). Replace with: "Tutoring effects up to about 0.6 SD fit those data only if weaker pupils buy more". |

**Yang claims (2026c), all OK against YC, CJ, the adjudication and Yang's text:**

- The numbers match: 28.9% (SE 1.4) / 35.5% (SE 2.5) / 39.7% (SE 2.1) = CJ `Y_yang_population_12_18.class_or_spend`. His 26.5% (2016), 67.8% and 37.5% = Fig. 1, p.7 (YANG_INVENTORY rows 90-92).
- The imputation rule matches R L144-150, and the pooled 2018-2020 gap matches R L652-731.
- The wording follows the adjudication: "very likely but not certain"; skipped "coded not applicable"; "Both calibrations"; "central qualitative argument ... calibrated with the 2020 level"; "only ω draws on test-score associations".
- The 36-42% range is derived from CJ: 35.5% observed, up to 35.2% + 64.8% × 9.5% ≈ 41.7%.
- The deletion of "Yang, 2026" from §2.1 is supported.
- No page or line cites appear in the inserted text.

## Cross-paper consistency

| Quantity | 2026a | 2026b | 2026c | Action |
|---|---|---|---|---|
| Track gradient multiple | "three and a half to four" | "about 3.5 (median); 2.8-4.1 (middle 90%)" | "2.8 to 4.1 across settings" | A1, C3 |
| Share of settings no worse at 0.6 SD | not stated | 42% | 41% | C4 |
| Senior-high wealth gap fit | not stated | close to 2020, steeper than 2022 | "fit poorly" | C1 |
| Calibration B definition | "replacing CIEFR ratio with Yang's band" (original) | F5: drops CIEFR, keeps Yang bands | fixed | A2 |
| Yang 2020 routing and caveats | not stated | "only for children who attended" + no Calibration B clause | adjudicated wording | B3, B4 |
| Effect sizes, gaps, Shapley shares, losses, biases | consistent | consistent | consistent | none |

## Evidence notes (not paper errors)

- HANDBACK SEs (2022 take-up 0.019, ratio 0.56; 2020 ratio 0.41; senior-high 0.031/0.044) differ from CJ. The papers correctly use CJ.
- The editors say F14 cannot show how many settings pass the wealth-score window at large effects. The raw `f14_ab.csv` can: R2zk stays in 8-17% for 95%, 94%, 88%, 78%, 73% and 71% of settings at 0, 0.15, 0.3, 0.6, 1.0 and 1.5 SD. This could replace "does not show" if the author wishes.

---

# Round 2 (after Astra's review; 2026c rebuilt from originals)

**Method.**

- Re-extracted every `w:ins` and `w:del` run and diffed the result against round 1.
- Checked each new or changed sentence against F14J, RJ (including `linear_indep_noise`), CJ (including `Y_spend_item_routing_12_18`), YC and `YANG_ADJUDICATION.md`.
- Recomputed the Shapley shares from raw `f14_c.csv`: share = Shapley value / `total`, with `total` = all-on minus all-off to 1e-14. Medians are 5.4%, 17.3% and 35.5% for tutoring at 0, 0.3 and 1.5 SD.
- Checked `figure/fig_f14r_data.csv` against RJ and against the rendered PNG.

## (d) Integrity and image

| Check | 2026a | 2026b | 2026c |
|---|---|---|---|
| Reject-all text equals the original | 294/294 | 1,682/1,682 | 313/313 |
| Other parts byte-identical | Yes | Yes | Yes, except `document.xml.rels` (+rId13) and new `media/image3.png` |
| Inserted table rows tracked | n/a | 45/45 | n/a |
| Em dashes / "validated" / "significant" in insertions | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |

**2026c Figure 3.**

- `rId13` resolves to `word/media/image3.png`. The file is present, and the png type is declared.
- The SHA-256 (5d598ebf...) is identical to `figure/fig_f14r.png`.
- The drawing sits inside a `w:ins` run, and `docPr id=3` is unique.
- Reject-all leaves exactly the original two drawings: rId11 → image1 and rId12 → image2, hashes unchanged.
- Figure numbering runs 1, 2, 3 in order.

**Caption against data.** Every element of the caption matches the plotted CSV and the script:

- medians with IQR bands;
- Panel A log scale against CFPS 2022 class rank;
- Panel B = `reg_true_pre − reg_est_iii`, with the dotted y = x line;
- the three rules;
- the optimistic prior.

The best-linear values (2.458, 3.095, 4.755, 14.45; 0.147, 0.433, 0.643, 0.679) equal RJ `linear_optimistic`. Minor cosmetic issue: the bottom-suppression point in Panel B at 0 SD (−0.052) sits on the lower axis limit (−0.05) and is clipped. Set `ylim(-0.08, 0.8)`. The figure's bottom-suppression line is the best of the three strengths only, whereas the 0.7 and 3.36 values in the 2026b text are the best of the frozen rule and those three. The two definitions agree at 0 SD (0.68), and the caption states its own definition correctly.

## (b) Round-1 fixes still present

| Fix | Present? |
|---|---|
| A1 2026a "about three and a half times the 2022 national figure in the median setting" | Yes |
| A2 2026a Calibration B "dropping the CIEFR quartile ratio while keeping Yang's bands" | Yes (tracked) |
| B1 2026b D3 "in most settings ... in 31% at 0.55 and almost never at 0.65" | Yes |
| B2 2026b E1 "under the remedial rules that best fit ... at effects of 0.6–1.5 SD" | Yes |
| B3 2026b F5 "skipped, coded not applicable" | Yes |
| B4 2026b F5 Filter B clause + "central qualitative point ... calibrated with the 2020 level" | Yes |
| B5 2026b "implemented the fresh-process rerun gate" | Yes |
| B6 2026b Table F14a "n/a" for both em-dash cells | Yes |
| C1 2026c "Two gradients fit poorly" + senior-high gap close to 2020 (86%), steeper than 2022 (28%) | Yes |
| C2 2026c "Under the ban it matches" | Yes |
| C3 2026c "about 3.5 times ... (2.8 to 4.1 times across the middle 90% of settings)" | Yes |
| C4 2026c "about 42%" | Yes |
| C5 2026c §1 "Large tutoring effects fit" | Superseded: §1 now says 0.6 SD "remains compatible"; supported |
| B7 (should-fix) table labels offset from subsections | Not done (still optional) |

## (a) New or changed insertions: non-OK items only

Approximate counts of new or changed sentences:

| Paper | OK | Non-OK |
|---|---|---|
| 2026a | 18 | 1 |
| 2026b | 24 sentences and all 14 new table cells | 1 (Table F5b note and row) |
| 2026c | about 30, plus the caption | 1 |

| # | Paper, location | Text | Verdict | Correct / supported wording and source |
|---|---|---|---|---|
| R1 | 2026a §5.4 CFPS para | "Most important, CFPS ranks families by annual survey income, which is measured with error..." | UNSUPPORTED | No evidence file ranks the four explanations. Replace "Most important, CFPS ranks" with "First, CFPS ranks". |
| R2 | 2026b Table F5b note and row 4 | "so the third row is the faithful reading"; row "His imputation rule, residual missing excluded (sensitivity only) 83.5% / 40.2%" | OVERSTATED / against adjudication | YANG_ADJUDICATION §2 says do not quote 0.835. YC's NA-as-0 counts about 160 class-missing 2020 rows as 0, but R drops them, so the R-faithful rate is 0.70 to about 0.75. Delete row 4. Change the title to "Table F5b. Three constructions of Yang's participation moment (national CFPS, ages 12 to 18)". Replace the note from "In his R code" to the end with: "In his R code, (!is.na(x) & x > 0) \| class == 1 returns 0 when spending is still missing and the class answer is 0, so the third row is the closest reading of his code. His code also drops the few children with no class answer, so a fully faithful 2020 rate lies between about 70% and 75%." |
| R3 | 2026c §5.2 F14r para | "an effect of 0.6 SD fits about as well as that (3.09)" | OVERSTATED / inconsistent | 3.09 against 2.46. 2026a and 2026b say "nearly as well". Replace "fits about as well as that" with "fits nearly as well as that". |

Verified OK, with notes:

- **2026a**
  - "considerable variation remains ... (Table 4)": T ranges 1.27–2.38.
  - "almost all of whom clear the first gate": §5.2 gives 100.0%.
  - 0.68 against 2.46: RJ `bottom_suppression_or_frozen["0"]` 0.6794 and `linear_optimistic["0"]` 2.458.
  - "poor at 1.5 SD under every rule": 14.45 / 61.8 / 69.2.
- **2026b**
  - Table F5b numbers 67.8/37.5, 35.5/39.7, 70.0/36.6 and unweighted 70.4/36.8 equal YC and Yang Fig. 1.
  - "3.36 against 0.68" equals RJ.
  - The Shapley denominator text matches the raw data.
  - The G1 sentence that run-level files "will accompany the public replication release" is a commitment for the author to confirm, not an evidence claim.
- **2026c**
  - 0.76 pp spread: RJ 0.0076.
  - Independent noise at 0.6 SD: loss 3.11, bias −0.422. At 1.0 SD: loss 6.35. At 1.0 SD the bias is still −0.574, so "does not depend on that foresight" holds.
  - "short by 0.147 SD": RJ −0.1475.
  - "about 42% if non-attenders pay as often as in 2022": 0.355 + 0.648 × (1 − 0.9046) = 0.417 (CJ routing).
  - "(45.9%, tutoring at either stage...)": RESULTS_CFPS Phase 2.
  - The rewritten abstract's 341/342, 15 specifications, shortfall "nearly vanishes" (0.072 → 0.002) and "about a tenth" (9.1%) all match the original text.

## (c) Cross-paper consistency, round 2

| Item | 2026a | 2026b | 2026c | Status |
|---|---|---|---|---|
| 0.6 SD wording | "can fit ... nearly as well as no effect. ... compatible scenario, not an upper bound" | "nearly as well as zero ... compatible scenario, not an identified upper bound" | "about as well" (§5.2); "remains compatible" (abstract, §1, §8) | Fix R3 |
| 0.68 vs 2.46 | 0.68 vs 2.46 | 0.7 (0.68) and 2.5 in Table F14r | 0.68 vs 2.46 | Consistent |
| "Under one point" | median paired change against each setting's own original effect; gap 25.1 → 26.1 | "median paired deviation ... from each setting's original effect" (−0.6 to +0.8); 25.1 → 26.1 | same, with −0.6 to +0.8 | Consistent ("deviation" vs "change" is wording only) |
| Shapley denominator | "median share of the six mechanisms" | Shapley / that setting's six-mechanism all-on minus all-off gap | "gap explained by the six mechanisms (all on minus all off)" | Consistent; confirmed on raw data |
| Yang numbers | not stated; Calibration B fixed | 35.5/39.7 vs 67.8/37.5; about 70/37; Table F5b | same, plus 2016 28.9 vs 26.5 | Consistent (apart from R2) |
| Track-gradient explanations | four, with income measurement error listed | two, plus "reported income vs simulated wealth" in F14b | two | Acceptable after R1 |
