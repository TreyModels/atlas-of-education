# Audit A: numbers in PAPER_DRAFT.md (Revision 2.6) against saved files

Paper: guangzhou-revision-2.5/paper/PAPER_DRAFT.md (683 lines, all read).
Root: /Users/treymenefee/Library/Application Support/Claude/scratch-workspaces/e0290fb6-2a33-4eb2-96a4-f839f71d3a36/53c63b64-de89-4d8d-869a-f489cf74811f/scratch-2026-12-03-a94cd5/atlas-2.4-spec/research
Read-only audit. No project files were edited.

Summary: 13 mismatches (including 3 Appendix A line-reference errors), 8 internal inconsistencies, 7 not-found items, 6 caveats. About 170 numeric values were checked and match within rounding (approximate tally; several table rows were checked as groups).

Paths below are relative to Root.

---

## 1. MISMATCH (paper value disagrees with source)

M1. L13 (Abstract): "56% of able pupils from poorer local families reach a selective place"
   Source: guangzhou-revision-2.6/summary_rev26.json, levels.rev26_acc4.poor40.median = 0.567289 -> 56.7%, which rounds to 57%. Body L206 correctly says 56.7%.

M2. L206 (6.1): "richer able pupils are 1.73 times as likely to succeed (range 1.27-2.34)"
   Source: summary_rev26.json, levels.rev26_acc4.T.median = 1.724845 -> 1.72. The 1.73 figure is the Rev 2.5 value (levels.rev25_acc3.T.median = 1.726516). The range 1.27-2.34 matches (p05 1.2660, p95 2.3398).

M3. L224 (6.4): "richer pupils are typically 4.7% more likely ... (S = 1.048; range 0.85-1.24)"
   Source: summary_rev26.json, levels.rev26_acc4.S.median = 1.047783 -> 4.8%. The 4.7% matches Rev 2.5 (levels.rev25_acc3.S.median = 1.046788). See also I2.

M4. L286 (6.13): "No setting of Revision 2.5 came closer than 6.4."
   Source: summary_rev26.json, levels.rev25_acc3.pre_ratio.min = 6.237316 -> 6.2. The same wrong figure appears in guangzhou-revision-2.6/README.md ("no setting below 6.4"), so the README and the paper share the error.

M5. L258 (6.8): "able poorer pupils reach selective places at 56.2% with the kindergarten terms"
   Source: summary_rev26.json, levels.rev25_acc3.poor40.median = 0.562529 -> 56.3% (also guangzhou-revision-2.5/paper/paper_numbers_rev25.json, levels.poor40.median). L274 says 56.3%. See I3.

M6. L113 (4.3): "one function of about 260 lines inside a file of 362"
   Source: guangzhou-revision-1.6-home-input/gz_v5.py has 365 lines (wc -l; App A L366 also says 365). run() spans L102-365, so "about 260" is fine; "362" is wrong.

M7. L390 (App A, MED_INCOME row): "2025 per-capita disposable income 80,591; 2.22 persons per household; household median about 163,000 (author's derivation, MODEL_CHECK.md)"
   Source: guangzhou-income/MODEL_CHECK.md derives 163,000 from the 2026 official mean per-capita income of 84,356 (INCOME_EVIDENCE.md L332 gives the same 84,356). guangzhou-revision-2.5/part_c/PART_C_SEARCH.md L56 gives the same derivation (84,356 x lognormal factor with sigma about 0.53 x 2.22). The cited input 80,591 x 2.22 = 178,912, which does not produce 163,000. The stated inputs do not reproduce the stated value.

M8. L421 (App A, ACAD row): "public = 47.4% of the 151,000 cohort, all = 67.4%"
   Source: 77,242 / 151,000 = 51.1% (PART_C_SEARCH.md L130, public plan). 73,515 / 151,000 = 48.7% (guangzhou-revision-2.4/phase3/schools_2026.csv, public-school plan sum). No source gives 47.4%. The 67.4% figure (101,720 / 151,000) is correct.

M9. L394 (App A, N_JUNIOR, JR_CLASSES row): "Line 119-122"
   Source: gz_v5.py. N_JUNIOR is read at L107-109 and JR_CLASSES at L124-126. L119-122 is the non-cognitive (N) block.

M10. L445 (App A, HS_TEACH_SD row): "Line 250"
   Source: gz_v5.py. HS_TEACH_SD is used in teacher_table at L243. L250 uses TOP_TEACH, not HS_TEACH_SD.

M11. L451 and L428 (App A, REBAND row and N_HS/HS_CLASS row), minor: REBAND is used at L269, not only at L274. HS_CLASS is used at L238, outside the cited range 193-225.

M12. L190 (5.4 table): "Repeat cohorts (up to 100 fresh cohorts per setting)"
   Source: guangzhou-revision-2.4/spec/phase2/summary_spec.json has repeat_spec_K5_N40000, repeat_spec_K10_N151000 and repeat_spec_K50_N40000 only. guangzhou-revision-2.4/spec/README.md L30-31 runs K = 5 and K = 50. The maximum in the saved runs is 50.

M13. L281 (6.12): "Adding the US fade-out evidence (DECAY of at least 0.67; 62 settings) raises able poorer pupils to 58.8%, ... equal-score ratio 0.96 ... 37% ... 1.33"
   Source: guangzhou-revision-2.5/paper/paper_numbers_rev25.json. The 62-setting figures (poor40 0.5877, S 0.9601, S* 1.3266, 37.1% S>1) are for the intersection evidence_filters.NONHUKOU_and_DECAY, i.e. non-local share 16-26% AND DECAY >= 0.67. The DECAY-only filter in the same file (by_DECAY.DECAY_ge_0.67) has n = 190 with poor40 0.5998 and S 0.9622. The numbers match the intersection, but the sentence describes the DECAY-only filter.

---

## 2. NOT FOUND (number not located in any saved file)

N1. L47 (2.2): "Bray (2024, p. 899) reports that 92% of tutoring institutions shut."
   Searched the whole research tree for "92%" and related forms. No match. This is a literature figure with no saved extract.

N2. L57 (2.3): "across all schools the official totals are 90,737 beds for 101,720 places"
   90,737 appears in no saved file. The public-school subtotals do check out: 73,515 public places and 62,167 public beds in guangzhou-revision-2.4/phase3/schools_2026.csv (216 rows), ratio 0.8456 -> 0.846. But all 216 rows sum to 104,584 places and 92,738 beds (62 private and 13 Sino-foreign rows included), so the CSV does not give 101,720 for all schools either.

N3. L177 (5.3, item 3) and App A HOME row (L400): "12.6% of variance explained by socio-economic status ... PISA 2018 (OECD, 2019)"
   No PISA extract is saved. The string "12.6" appears only in an unrelated income table (guangzhou-income/INCOME_EVIDENCE.md L116).

N4. L238 (6.5): "In the Revision 2.4 analysis ... the home contribution alone accounts for about 47% of its variation"
   Source file missing. App C (L585) cites sobol_summary.json for Revision 2.4, and that file does not exist anywhere under the research tree. The only match for 47% is the text of guangzhou-revision-2.4/plain-paper/PLAIN_PAPER.md L257.

N5. L270 (6.10): Sobol shares 23%, 17%, 16%, 15%, 13%, and "4,096 combinations"
   Same missing file as N4. The only text match is PLAIN_PAPER.md L250-257. The scripts exist (guangzhou-revision-2.4/full/sobol_design.py, sobol_run.py, sobol_analyze.py), but no output is saved and the run count (n_base x (D + 2)) is not stated.

N6. L587 (App C): "The full design runs in under seven minutes on 22 processor cores."
   No source. The only timing in the tree is guangzhou-revision-2.6/README.md: 865 s on an 8-core laptop, which App C L582 also cites.

N7. L258 (6.8): "...against 55.9% without [the kindergarten terms]"
   No saved Rev 2.5 kindergarten-off level. Nearest saved values: (a) Rev 2.5 kg arm, poor40 median 0.5588 (n = 696), and the matching baseline 0.5573 (n = 678), both in guangzhou-revision-2.5/run/summary_rev25.json under by_screen.0.85.levels_among_own_accepted; (b) Rev 2.4 708-setting baseline, recomputed from guangzhou-revision-2.4/exploratory_results.csv (baseline_accepted == 1): poor40 median 0.5595, borderline 55.9/56.0%. The comparator is not defined in the saved files.

N8. L47 (2.2): "36.1% in 2017 (Wei, 2024)"
   Found only in guangzhou-revision-2.4/plain-paper/PLAIN_PAPER.md L428 (a secondary draft). guangzhou-revision-2.5/part_d/PART_D_TUTORING_BY_INCOME.md (Wei 2026) gives 38.1% (abstract) and 37.0% (effective sample) for 2017 academic participation. Definitions and samples differ; the primary Wei (2024) is not in the tree.

N9. L103 (4.1): "reviewing about fifty of the model's assumptions with me". Fieldwork count; no file. Low priority.

N10. App A NH_WEALTH row (L388): "Guangzhou Statistical Yearbook 2024, table 8-5: 22.5% ... rent"
   The 22.5% figure is in guangzhou-income/INCOME_EVIDENCE.md L30 and L269. The table locator was not verified.

N11. App A PRIVATE_COST row (L423): "New Express, 19 May 2026, p. A16"
   The yuan figures (19,800-26,800; 22,000-50,000; 49,000-164,000; 75,000 model) are in PART_C_SEARCH.md L82-86. The article page itself was not checked.

---

## 3. INTERNAL INCONSISTENCY (same quantity stated differently in two places)

I1. L13 (Abstract) "56%" vs L206 "56.7%". Same quantity; 56.7 rounds to 57. (Also M1.)

I2. L224 (6.4): "S = 1.048" and "4.7% more likely" in the same sentence. 1.048 implies 4.8%. (Also M3.)

I3. L258 (6.8) "56.2%" vs L274 (6.11) "56.3%" for Revision 2.5 with kindergarten terms. Source is 56.3 (0.562529). (Also M5.)

I4. L182 (5.3) "the spread of holiday tutoring take-up shrinks by 63%" and App A HOL_SHARE row (L453) "spread -63%", vs L279 (6.12) "39% of its starting width" (i.e. 61% shrinkage). The 63% matches the Rev 2.3 SD ratio (guangzhou-revision-1.6-home-input/identification_stats.json, identification[0].sd_ratio = 0.3703). The 39% matches the Rev 2.5 5th-95th-percentile width ratio (guangzhou-revision-2.5/paper/paper_numbers_rev25.json, fit_width_ratio.HOL_SHARE = 0.3872). Different statistics and revisions, not labelled.

I5. L113 (4.3) "file of 362" vs L366 (App A intro) "365 lines". The file has 365 lines. (Also M6.)

I6. L234 (6.4): "If I keep only settings with that much fade (DECAY of at least 0.67; 94 settings)". "That much fade" refers to Jacob et al.'s "three-quarters or more" (also App A L437 and PART_C_SEARCH.md L124). 0.67 is two-thirds. Either the threshold should be 0.75 or the wording should change. The count 94 matches guangzhou-revision-2.6/summary_rev26.json, DECAY_filter.ge_0.67.n = 94.

I7. L312 (7.4): "Five did not [fit as they were]". Appendix B1 (L504-548) lists eight numbered departures (1-8), and items 7 and 8 are ratio and concentration-index definitions, not equation changes. The count of equation notes in 5.1 (L139-157) is also not five. Pick one count and define it.

I8. L281 (6.12) "DECAY of at least 0.67; 62 settings" vs L234 (6.4) "DECAY of at least 0.67; 94 settings". Two different sets share the same filter label. The 62 is the intersection with the non-local filter (see M13).

I9. L47 (2.2) "36.1% (2017)" vs guangzhou-revision-2.5/part_d/PART_D_TUTORING_BY_INCOME.md, 38.1% (2017 academic, abstract). Different waves/definitions in two documents; state which source is used. (See N8.)

I10. App C L587 "under seven minutes on 22 processor cores" vs L582 "865 seconds on an 8-core laptop" (about 14.4 minutes). Different hardware is stated, so not a contradiction, but the first claim is unsourced. (See N6.)

---

## 4. CAVEATS (value matches, but the description differs)

C1. L262 (6.8): "in the same direction in 99.6% of settings." The 99.6% source is guangzhou-revision-2.4/spec/phase2/summary_spec.json, repeat.repeat_spec_K10_N151000.boardlag_S.share_settings_mean_change_beyond_2_se = 0.99578. That is the share of settings whose repeated-cohort mean change exceeds 2 standard errors, not a sign-agreement share. The sign share is not computed in the file.

C2. L192 (5.4 table) and L308 (7.3): "differences under 0.3 points" / "changes the main results by less than 0.3 points" (216 real campuses). Source: guangzhou-revision-2.4/phase3/summary_legacy.json, all_735.campus.paired_change.poor40: median +0.22 points, p05 -1.36, p95 +1.82. The 0.3-point claim holds for medians only. These are Rev 2.3-design results (735 settings), not Rev 2.6.

C3. L238 (6.5): "the smallest advantage in any setting is 5%". Source: summary_rev26.json, levels.rev26_acc4.Sstar.min = 1.046980 -> 4.7%. Rounding, acceptable, but say 4.7%.

C4. L286-290 (6.13): "about seven times as often" before the 2021 restriction. The 7.0 figure comes from the docstring in guangzhou-revision-2.6/rev26_common.py (ratio (1 + 0.75 s)/(1 - 0.75 s) = 7.0 at s = 1.0), and guangzhou-revision-2.6/README.md. It is an analytic value, not a measured one, and is not in summary_rev26.json.

C5. L390 (App A MED_INCOME): 163,000 is a derived figure, not a published one. The paper says so, but the cited inputs do not reproduce it (see M7).

C6. L5.3 "about 40 inputs" (L173): guangzhou-revision-1.6-home-input/fit_reality_v2.py describes "32-input ranges" plus later additions. The count of about 40 is plausible but not verifiable as written.

---

## 5. VERIFIED (selected groups; all values listed here match within rounding unless noted above)

- Rev 2.6 headline (summary_rev26.json, levels.rev26_acc4): L206 poor40 56.7 (except M1), rich40 82.8; ranges 44.1-68.9 and 73.8-89.9; L224 S range 0.85-1.24 and 63% ahead; L234 DECAY >= 0.67 (94 settings, 61.4 / 83.2 / 0.96) and DECAY < 0.33 (120 settings, 53.0 / 82.7 / 1.10); L236-238 S* 1.36, range 1.15-1.69, all 342 ahead; L226-230 DYN_COMP thirds 0.98/44%, 1.04/63%, 1.11/82%; L288 pre-zhongkao quartile take-up 9.3% and 37.4%, ratio 3.9; L288 senior-high 17.6% and 45.8%, ratio 2.5; PRE_SLOPE median 0.62, 90% range 0.25-0.88; BAN_GRAD median 0.43 (not in text).
- Rev 2.6 sorting losses (sorting_losses_rev26_summary.json): L210 able local off-academic median 0 (p95 0.4%), non-local 1.9% (p95 16%); L212 elite local 55.1% (poor) vs 82.8% (rich), 28-point difference; L218 gk_noise_lost 6.1%, gk_noise_won 4.6%; L218 luck explains 31% (rich) vs 15% (poor) of misses; L220 31% of selective places to non-top-decile ability; L250 FT 2.7% of cohort, 4.2% of academic, 93rd percentile, 71% top decile; L250 boarders vs day 72.2 / 72.7%, poor-boarder 57.1% vs rich-boarder 82.6%; L254 one-to-one affordable share 0 (all 342 settings).
- Rev 2.5 (paper_numbers_rev25.json, summary_rev25 and rev26_acc3): L274 732 settings, poor40 56.3, rich40 82.7, S 1.047, S* 1.361; L290 same values for Rev 2.6 vs 2.5 (56.7, 82.8, 1.048, 1.364); L281 non-local 16-26% (258 settings: 55.9, 82.4, S 1.058, S* 1.362, S* above 1 in all); L279 fit-width ratios (HOL_SHARE 39%, DECAY 102%, DYN_COMP 100%, NOISE 100%, HOME 94%).
- Rev 2.3 (summary_fit4.json paper.contrasts, paper.differential_decay, fitted, etc.): L214 removing HOME -14.1 pp (paper.contrasts.HOME0_minus_base.gap_pp median -14.13), TEACH_ZONE -4.2 (-4.21), PRE_EFF -1.2 (-1.20); L240 second-gate S* 1.37 -> 1.23 (second_gate_bundle.Sstar_level_medians), i.e. 37% -> 23%; L244 tutoring gap 2.4 pp (fitted.tutoring_effect_gap_pp 2.367), share 9% (0.0893), range -1.3 to +6.0, EFF_SLOPE 0.75 share 16% (0.1622), poor loses 1.3 pp; L246 true tutoring effect +0.064 (naive_vs_true_summary.json true median 0.0641), naive regression -0.010 (naive median -0.0100), naive <= 0 in 58% (0.5769); L250 all-day minus boarding gap 2.1 pp (paper.contrasts.allday_minus_boarding.gap_pp median 2.097); L266 BAN_RED restriction -0.24 (range -3.0 to +2.3), 64 settings x 9 cohorts, sign flip in 63; L262 BOARD_LAG S change -0.0225 (~2 pp) in guangzhou-revision-2.4/spec/phase2/summary_spec.json; L542 medians 1.05 / 1.37 / 1.73 (fitted.S 1.0537, Sstar 1.3656, T 1.7252) and Rev 2.5 1.047 / 1.361 / 1.727; L548 concentration index 0.32 vs merit 0.16, excess 0.16, all 735 positive (inequality_indices.uni_loc, share_uni_excess_gt0_local = 1.0); L513 home fade S median rise 0.025 (differential_decay.S_fit_minus_same 0.0245), gap +1.2 pp (0.0124), S rises in 94.2% (0.9415).
- Rev 2.4 (guangzhou-revision-2.4/exploratory_summary.json and exploratory_results.csv): L274 708 baseline settings; recomputed baseline medians poor40 0.5595, rich40 0.8259, S 1.0544, S* 1.3661 (match L274 55.9, 82.6, 1.054, 1.366 within rounding); L262 and L266 consistent with spec and fit4 summaries; L4.4 864 cases and 98% sign agreement (analytic_summary.json: grid_n = 864, grid_sign_match_S_all = 0.9815).
- Official statistics (part_c/PART_C_SEARCH.md, part_d/PART_D_TUTORING_BY_INCOME.md, guangzhou-income/*): 91.26%, 8.74%, 511,000 (51.10 wan), ~44,700, 316/2,161 = 14.6%; 149,479 candidates, 31,652 non-hukou (21.2%), 29,451 eligible (19.7%); 8-18% and 8-20% quotas; 101,720 plan, 77,242 public (75.9%), 22,509 private (22.1%), 14,260 elite (14.0% plan, 9.5% candidates), 31,858 quota (31.3%); 1,222 + 1,741 art seats (about 2.9%), 720 HK/Macau seats; 2025 per-capita 80,591; 2021 quintiles 37,850 and 127,548 (3.37); Gini 0.264 (2021), 0.3495 (2011); 298,000 Guangdong households with 10m+ (Hurun); 36.9% vs 9.3% academic tutoring (ratio 4.0), 3.2x spend gap; 19.75% (Liu et al. school); 13.5% (2023) and 20.1% (2025) (PLAIN_PAPER L428 and PART_D L19); Wang 2024: 1,285 children, +0.47 SD attendance, +0.11 SD quality; Rao 2025: 697 children; NOISE 0.67-0.73 person reliability; Jacob et al. three-quarters and NBER one-fifth; Nickow 0.29 SD and 89 RCTs (citations_verified.md).
- Fit targets (Appendix A8; summary_fit4.json targets): 15-30%, 20-40%, 8-17%, and 2.5-6.0 (rev26_common.py GRAD_TARGET).
- Appendix A sampling ranges, checked against ranges.json, rev25_common.py (SPEC27), rev26_common.py (PRE_SLOPE 0.2-1.0), fit_reality_v2 (NEW2, HOME_FADE_RATIO, TUT_TAL_SLOPE, HOL_SHARE 0.05-0.6 per PARAMETERS.md), sobol_design.py and spec_common.py (QF_CUT 0-0.4, BOARD_LAG 0-0.15, N_WEIGHT 0-0.2): all about 40 rows match.
- Appendix A line numbers: about 45 rows checked against gz_v5.py. Correct: NONHUKOU 110, SEG 111, NH_WEALTH 111/114, MED_INCOME and INC_SIGMA 112, TAL_WEALTH 113, NH_TALENT 114, TEACH_ZONE 124, TEACH_SD 124/126, MINBAN_PEN 126, TUT_TAL_SLOPE 117, PRE_SHARE 130, PRE_SLOPE 130, BAN_RED 128, BAN_GRAD 128/132, EFF_SLOPE 145, PRE_EFF 154, KG_EFF/KG_SHARE/KG_ACC_* 156/158, HOME 149/152/264, NOISE 152/162/268/338, DECAY 148/265/338, ACAD 165/206, QUOTA 166/176/202, PRIVATE_COST and AFFORD 170/178, ELITE 187/206, ZHIBIAO 188, ZB_FLOOR 189, SCHOOL_VA 228, TOP_BAND 236, TOP_TEACH and PEER 250-281, BOARD_SHARE 255, DYN_COMP 257/261, HOME_HS and BOARD_HOME 264, GROW and N_WEIGHT 265, REBAND_PERF 274, TERM_SHARE 288-294, INSURE 296-297, HOL_SHARE 297/312, RHO_DEMAND 310-312, FT_COST 315, FT_SHARE 317-318, FT_EFF 344, POST_EFF 341, HK_SHARE/HK_BONUS 350-358, ART_SHARE/ART_BONUS 354-358, selective places 360. Errors: M9, M10, M11.
- Code facts: top/bottom-fifth tutoring demand ratio 4 (gz_v5.py L285, tail 2.0 vs 0.5); day pupils x3 term demand (L288, L294); boarding rate from beds (L292-293); full-time route cost below 50% of income (L315); private place cost below 40% (L170, App A AFFORD); top band 1/8 (L236); 84.6% boarding (BOARD_SHARE, L255); 300 neighbourhoods (N_JUNIOR default L13, used L107).
- Structure counts: Section 8 "five kinds of evidence" (L322-344: five listed); App A status summary counts 9 / 12 / 8 (L489-492) match the listed names.
- Section 6.12 and App A: non-local 16-26% and 258 settings; 62-setting intersection (see M13, labelling only).

---

## Notes for the author

- Several 2.3 and 2.4 figures are cited to files that are not the right source: Sobol shares (missing file, N4-N5), and the 2.4 "47%" home share. The 2.3 paired-contrast values in summary_fit4.json (paper.contrasts) support the 6.2, 6.5 and 6.7 claims and should be cited there.
- The 6.13 claim "no setting came closer than 6.4" is repeated in guangzhou-revision-2.6/README.md; fix both.
- The 2.6 headline T ratio should read 1.72 (1.73 was Rev 2.5).
# Audit B: numbers in PAPER_DRAFT.md (Revision 2.6, 4 Dec 2026) against saved result files

Paper: /Users/treymenefee/Library/Application Support/Claude/scratch-workspaces/e0290fb6-2a33-4eb2-96a4-f839f71d3a36/53c63b64-de89-4d8d-869a-f489cf74811f/scratch-2026-12-03-a94cd5/atlas-2.4-spec/research/guangzhou-revision-2.5/paper/PAPER_DRAFT.md (683 lines; read in full, Appendix A backwards to Abstract).
Read-only. No file other than this report was edited.
Research root (used below as /Users/treymenefee/Library/Application Support/Claude/scratch-workspaces/e0290fb6-2a33-4eb2-96a4-f839f71d3a36/53c63b64-de89-4d8d-869a-f489cf74811f/scratch-2026-12-03-a94cd5/atlas-2.4-spec/research): /Users/treymenefee/Library/Application Support/Claude/scratch-workspaces/e0290fb6-2a33-4eb2-96a4-f839f71d3a36/53c63b64-de89-4d8d-869a-f489cf74811f/scratch-2026-12-03-a94cd5/atlas-2.4-spec/research
Line numbers refer to PAPER_DRAFT.md. Source files are listed with paths relative to /Users/treymenefee/Library/Application Support/Claude/scratch-workspaces/e0290fb6-2a33-4eb2-96a4-f839f71d3a36/53c63b64-de89-4d8d-869a-f489cf74811f/scratch-2026-12-03-a94cd5/atlas-2.4-spec/research.

Count: about 190 numerical claims checked. About 160 match the source to the stated rounding. The rest are listed below as mismatches (M), not-found (N) or internal inconsistencies (I).

---

## 1. MISMATCH (paper value disagrees with a saved file)

M1. Line 13 (Abstract): "56% of able pupils from poorer local families reach a selective place."
Source: guangzhou-revision-2.6/summary_rev26.json, levels.rev26_acc4.poor40.median = 0.5673 (342 settings) = 56.7%, which rounds to 57%. Body line 206 says 56.7%.

M2. Line 206 (6.1): "richer able pupils are 1.73 times as likely to succeed (range 1.27–2.34)."
Source: summary_rev26.json, levels.rev26_acc4.T.median = 1.7248, so 1.72. The 1.73 is the Revision 2.5 median (levels.rev25_acc3.T.median = 1.7265). The range 1.27–2.34 matches Rev 2.6 (p05 1.2660, p95 2.3398).

M3. Line 224 (6.4): "richer pupils are typically 4.7% more likely (S = 1.048)."
Source: summary_rev26.json, levels.rev26_acc4.S.median = 1.04778, so 4.8%. Minor rounding.

M4. Line 238 (6.5): "the smallest advantage in any setting is 5%."
Source: summary_rev26.json, levels.rev26_acc4.Sstar.min = 1.04698, so 4.7%. Minor rounding.

M5. Line 47 (2.2) and Appendix A PRE_SHARE row (line 408): "participation ... at 36.1% in 2017 (Wei, 2024)."
Source: Wei 2024 abstract, as recorded in guangzhou-revision-2.5/part_d/PART_D_TUTORING_BY_INCOME.md section 2, gives 2018–19 values of 24.4% (elementary) and 15.5% (high school), not 36.1% for 2017. Wei 2026 table 2 (same file, section 1.3) gives 2017 academic participation of 37.0% (effective sample) and 38.1% (abstract). 36.1% appears only in guangzhou-working-paper/public_anchors.csv row 2, attributed to a different CIEFR document (ciefr.pku.edu.cn/docs/2024-12/...). Wrong citation or wrong value.

M6. Line 47 (2.2) and Appendix A BAN_RED row (line 410): "Participation nationally fell to 13.5% in 2023 (Wei, 2026)."
Source: Wei 2026 table 2 (PART_D section 1.3) gives 2023 academic participation of 14.4% (effective sample). 13.5% appears only in guangzhou-working-paper/public_anchors.csv row 6 (same 2024-12 CIEFR document). Wrong citation or wrong value.

M7. Line 113 (4.3): "one function of about 260 lines inside a file of 362."
Source: guangzhou-revision-1.6-home-input/gz_v5.py has 365 lines (wc -l). run() spans lines 102–365 (264 lines, consistent with "about 260"). Appendix A line 366 says 365, so the file length in Section 4.3 is wrong.

M8. Line 548 (Appendix B1, item 8): "the index is 0.32 at the university gate against a benchmark of 0.16, an excess of 0.16, positive in all 735 settings."
Source: guangzhou-revision-1.6-home-input/summary_inequality.json (n_settings = 877, not 735):
- uni_C_loc median 0.2837 (0.28). The 0.32 is elite_C_loc = 0.3219, the elite tier, not the university gate.
- uni_Cmerit_loc median 0.1594 (0.16). Matches.
- uni_excess_loc median 0.1228 (0.12). elite_excess_loc median 0.1671 (0.17). The 0.16 equals the difference of medians for the elite tier (0.3219 − 0.1594), not the university gate.
- share_excess_uni_gt0_local = 1.0 over 877 settings, not 735.

M9. Appendix A ACAD row (line 421): "public = 47.4% of the 151,000 cohort, all = 67.4%," beside "77,242 (75.9%)" public.
Arithmetic: 77,242 / 151,000 = 51.2%. 67.4% (101,720 / 151,000) checks. 47.4% reproduces only as the 216-campus scaled public plan: 73,515 × (101,720 / 104,584) / 151,000 = 47.36%, using guangzhou-revision-2.4/phase3/schools_2026.csv and gz_v5.py lines 174–175. The row mixes two quantities.

M10. Appendix A N_JUNIOR / JR_CLASSES row (line 394): cited "Line 119–122."
gz_v5.py: N_JUNIOR is read at line 107 (J = p['N_JUNIOR']); JR_CLASSES at lines 124–126. Lines 119–122 are the cognitive/non-cognitive correlation code (CN_CORR, N_WEALTH). Wrong lines.

M11. Appendix A n row (line 386): cited "Line 102." gz_v5.py line 102 is `def run(**kw):`; `n = p['n']` is line 103. Minor.

M12. Appendix A HS_TEACH_SD row (line 445): cited "Line 250." It is used at line 243 (teacher_table). Line 250 uses teacher1 through teacher_effects. Minor.

M13. Line 286 (6.13): "No setting of Revision 2.5 came closer than 6.4."
Source: summary_rev26.json, levels.rev25_acc3.pre_ratio.min = 6.2373 (732 settings), so the minimum is 6.2. guangzhou-revision-2.6/README.md repeats the same wrong "no setting below 6.4." The saved JSON contradicts it.

M14. Line 258 (6.8): "able poorer pupils reach selective places at 56.2% with the kindergarten terms against 55.9% without."
Source: 56.2% is not the Rev 2.5 with-kindergarten figure. The Rev 2.5 median is 56.25% (guangzhou-revision-2.5/paper/paper_numbers_rev25.json, levels.poor40.median = 0.56253), which the paper itself gives as 56.3% at line 274. 55.9% is the Rev 2.4 median (guangzhou-revision-2.4/spec/phase2/summary_spec.json, by_screen.0.9.baseline_accepted_levels.poor40.median = 0.5595, 708 settings). The saved Rev 2.5 run (guangzhou-revision-2.5/run/summary_rev25.json, screen 0.90) gives income-only (no kindergarten terms) 0.5615 (n = 710) and kindergarten-only 0.5618 (n = 725). No saved with/without comparison supports 56.2 vs 55.9.

M15. Line 182 (5.3): "the spread of holiday tutoring take-up shrinks by 63%."
Recomputed from guangzhou-revision-1.6-home-input/draws_fit4.csv (735 accepted): HOL_SHARE p5–p95 width 0.189 against a starting width of 0.495, a 62% reduction. Line 280 (6.12) gives 39% of starting width for Rev 2.5 (61% reduction; paper_numbers_rev25.json fit_width_ratio.HOL_SHARE = 0.387). Neither is 63%. Appendix A HOL_SHARE row (line 453) repeats "spread −63%."

M16. Appendix C (line 582): "The full design runs in under seven minutes on 22 processor cores."
Source: guangzhou-revision-2.6/README.md records 865 s for 20,480 settings × 2 arms on an 8-core laptop (about 14 minutes). The 22-core figure is not recorded in any file.

M17. Appendix C (line 585): cites sobol_summary.json (Rev 2.4). The file is absent. Only guangzhou-revision-2.4/full/sobol_design.py, sobol_run.py and sobol_analyze.py exist. The Sobol shares in Section 6.10 cannot be checked from saved output (see N6).

---

## 2. NOT FOUND (no saved source located)

N1. Line 61 (2.4), line 176 (5.3 item 2), Appendix A HOL_SHARE row (line 453), A8 table (line 483): "39.6% of senior-high pupils in first-tier cities took part before 2021 (Wei, 2024)."
Wei 2024 full text was blocked (PART_D section 2); only the 2018–19 abstract figures are verified. 39.6% appears only in code comments (fit_reality.py, fit_reality_v2.py) and in notes (PARAMETER_PROVENANCE.md, PARAMETERS.md, PLAIN_PAPER.md, HANDOFF.md).

N2. Line 47 (2.2): "92% of tutoring institutions shut (Bray, 2024, p. 899)."
Only in guangzhou-revision-2.4/plain-paper/HANDOFF.md line 39 (a note). The Bray PDF was not opened (PART_C_SEARCH.md). The Bray page numbers in lines 49, 101, 153 and 260 are likewise not checkable.

N3. Line 177 (5.3 item 3), Appendix A HOME row (line 400), A8 table (line 484): "12.6% of reading-score variance explained by socio-economic status, B-S-J-Z, PISA 2018."
Appears only in code comments (guangzhou-revision-1.6-home-input/fit_reality_v2.py line 16, fit_reality.py) and guangzhou-revision-2.4/plain-paper/HANDOFF.md line 27. No OECD source file is saved.

N4. Line 57 (2.3): "official totals are 90,737 beds for 101,720 places."
Appears only in notes (HANDOFF.md line 60; PARAMETERS.md). The school csv (guangzhou-revision-2.4/phase3/schools_2026.csv) totals 92,738 beds across 216 campuses, which is not the official figure.

N5. Line 191 (5.4): "Full cohort size (151,000): no material difference."
No saved result for a 151,000 cohort run was located. COHORT = 151_000 exists as a parameter (gz_v5.py line 53) but no output uses it.

N6. Line 238 (6.5): "the home contribution alone accounts for about 47%," and lines 270–272 (6.10): "about 23%, 17%, 16%, 15%, 13%" and "4,096 combinations."
Only source is the narrative draft guangzhou-revision-2.4/plain-paper/PLAIN_PAPER.md lines 250–257. sobol_summary.json is absent (M17). The 2.4 README says no Sobol analysis was run in that sweep.

N7. Line 190 (5.4): "Repeat cohorts (up to 100 fresh cohorts per setting)."
guangzhou-revision-2.4/full/repeat_cohorts.py has K = 5 as default and takes K as an argument. No repeat_results*.csv output is saved. The nine-cohort check in Section 6.9 is verified (contrasts_v4.csv, cohort_seeds_per_setting = 9); the 100-cohort claim is not.

N8. Line 262 (6.8): "shrank by about 2 percentage points, in the same direction in 99.6% of settings" (boarding lag).
The about-2-point effect is verified: by_screen.0.9.paired_change_among_baseline_accepted.boardlag.S.median = −0.0225 (n = 708, guangzhou-revision-2.4/spec/phase2/summary_spec.json). The 99.6% sign share is not saved (only median, p05, p95).

N9. Appendix A SCHOOL_VA row (line 429) and Section 2.4 (line 61): "school value added of 0 to 0.20 SD (Park et al., 2015; Dee & Lan, 2015)."
No saved file records these values.

N10. Appendix A ZHIBIAO row (line 426): source "lottery results (gzzk.gz.gov.cn post_10809606)." Not in any saved source (PART_C_SEARCH.md does not list it).

N11. Appendix A PRIVATE_COST row (line 423) and Section 2.4 (line 61): "¥60,000–80,000 per semester" and "¥100,000 a month" for full-time/one-to-one. Informant only; no saved file.

N12. Section 3.1 (line 75) and reference page numbers (e.g. Knudsen et al., 2021, pp. 1998–2011): no saved file. Outside the numerical set that these files cover.

---

## 3. INTERNAL INCONSISTENCIES (same quantity stated differently in the paper)

I1. Abstract (line 13) "56%" vs Section 6.1 (line 206) "56.7%." (M1.)

I2. Section 4.3 (line 113) "file of 362" vs Appendix A (line 366) "365 lines." (M7.)

I3. Section 5.3 (line 173): "A setting is kept only if it reproduces three things known about Guangzhou," followed by four numbered conditions (lines 175–178). Item 4 was added in Rev 2.6 (line 178); the count sentence is stale.

I4. Section 7.4 (line 312): "Five did not" fit the standard form, while Appendix B1 (lines 504–531) lists seven departures (items 1–7).

I5. Section 6.8 (line 258): "56.2% with the kindergarten terms" vs Section 6.11 (line 274): Rev 2.5 "56.3%." (M14.)

I6. Section 5.3 (line 182): "shrinks by 63%" vs Section 6.12 (line 280): "39% of its starting width" (61% reduction). Different revisions; neither matches 63% exactly. (M15.)

I7. Appendix A ACAD row (line 421): "public = 47.4% of the cohort" next to "public 77,242 (75.9%)," which is 51.2% of the cohort. (M9.)

I8. Section 6.12 (line 281): "Adding the US fade-out evidence (DECAY ≥ 0.67; 62 settings)" vs Section 6.4 (line 234): "DECAY ≥ 0.67; 94 settings" (Rev 2.6). The 62 is the DECAY filter combined with the 16–26% non-local filter (paper_numbers_rev25.json, NONHUKOU_and_DECAY, n = 62). Wording should say so.

I9. Appendix C (line 582): "under seven minutes on 22 processor cores" vs README 865 s on 8 cores. (M16.)

---

## 4. VERIFIED (matches the source to rounding; abbreviated)

Rev 2.6 headline (summary_rev26.json, rev26_acc4, n = 342): poor40 56.7%, rich40 82.8% (ranges 44.1–68.9 and 73.8–89.9); gap 26 points; S 1.048 (0.85–1.24); S* 1.36 (1.15–1.69), above 1 in all 342; S above 1 in 63%; DYN_COMP thirds S 0.98 / 1.04 / 1.11 and 44 / 63 / 82% ahead; DECAY ≥ 0.67 (94 settings) 61.4 / 83.2, S 0.96; DECAY < 0.33 (120) 53.0 / 82.7, S 1.10; PRE quartile take-up 9.3% and 37.4% (ratio 3.9); post-gate 17.6% and 45.8% (ratio 2.5); 342 of 20,480 (1.7%); 819 million pupils (20,480 × 40,000).

Sections 6.2–6.3 (sorting_losses_rev26_summary.json): off-academic 0.0% local (p95 0.4%) and 1.9% non-local (p95 16%); elite 55.1% poor vs 82.8% rich; luck lost 6.1%, won 4.6%; 31% and 15% of misses; 31% of places to non-top-10% ability.

Section 6.7 (sorting_losses_rev26): boarders 72.2% vs day 72.7%; poor/rich boarders 57.1% / 82.6%; full-time 2.7% of cohort, 4.2% of academic; mean wealth rank 93rd percentile; 71% from top tenth; one-to-one affordable in 0 of 342.

Section 6.12 (paper_numbers_rev25.json): 258 settings with 16–26% non-local: 55.9 / 82.4, S 1.058, S* 1.362. 62 settings with DECAY ≥ 0.67 and the non-local filter: poor 58.8%, S 0.96, richer ahead 37%, S* 1.33 (all 62 above 1). fit_width_ratio: HOL_SHARE 39%, DECAY 102%, DYN_COMP 100%, NOISE 100%, HOME 94%.

Section 6.11 (summary_spec.json, Rev 2.4, 708 settings): S 1.054, S* 1.366, poor 55.9, rich 82.6. Rev 2.5 (732): poor 56.3, rich 82.7, S 1.047, S* 1.361; settings 708 → 732.

Section 6.13: Wei 2026 figure 3 p. 8: 36.9 / 9.3, ratio 4.0 (PART_D); Rev 2.5 pre_ratio median 9.5 (paper_numbers_rev25.json); "about seven times" before the restriction follows from the no-ban formula (rev26_common.py line 15); Rev 2.5 → 2.6 changes (56.3 → 56.7, 82.7 → 82.8, 1.047 → 1.048, 1.361 → 1.364) match.

Sections 6.1–6.9, Rev 2.3 (735 settings; summary_fit4.json and fitted_contrasts_v4.csv, contrasts_v4.csv, second_gate_v4.csv, bugfix_effects_v4.csv recomputed): removing home 14.1 points (paired median 14.13); teacher gap 4.2 (4.21); tutoring 1.2 (1.20); tutoring share 9% (0.089) with effect 2.4 points (range −1.3 to +6.0); tutoring hurts poorer pupils 1.3 points (−1.27); 16% share at EFF_SLOPE 0.75 (16.2%); day pupils wider by 2.1 points (2.10); S* 37% → 23% (1.366 → 1.234, nopost arm); naive regression: true +0.064, naive −0.010, zero or negative in 58% (naive_vs_true_summary.json: 0.0641, −0.010, 0.5769); DECAY differential: S rises by median 0.025, 94.2% of settings, gap 1.2 points (summary_fit4.json differential_decay); Section 6.9 restriction gap −0.24 (range −3.0 to +2.3); 63 of 64 settings flip sign across nine cohorts (restriction_seed_robustness).

Section 4.4 and 5.4: 98% sign agreement in 864 analytic cases (analytic_summary.json: grid_n = 864, grid_sign_match_S_all = 0.9815). Appendix B2 formula (1−δ)+γ(1−λ) > (1+g)λ matches ANALYTIC.md line 38.

Section 7.3 and 5.4 216-campus check (summary_legacy.json, 735 settings): campus paired change poor40 0.22 pts; others below 0.3 pts.

External statistics confirmed in saved files:
- Kindergarten: 91.26% inclusive, 8.74% non-inclusive, 51.10万 children (≈511,000), 44,700 (4.47万), 316 of 2,161 institutions = 14.6% (PART_C 1a).
- Wang et al. 2024: n = 1,285; +0.47 SD attendance; +0.11 SD quality. Rao et al. 2025: n = 697 (PART_C 1b–1c).
- Non-hukou candidates 31,652 of 149,479 = 21.2%; eligible 29,451 = 19.7% (PART_C 2b).
- Non-local cap 8–18% (2026) and 8–20% (from 2027) (PART_C 2c).
- 101,720 places; 77,242 public (75.9%); 22,509 private (22.1%); quota 31,858 = 31.3%; 14,260 provincial/city = 14.0% (9.5% of candidates); 示范性 ≈54% (PART_C 2j).
- Art route 1,222 + 1,741 ≈ 2.9% of plan; HK/Macau/Taiwan 720 places (PART_C 2f).
- Private fee bands 22,000–50,000 (普通班) and 49,000–164,000 (国际) (PART_C 2d).
- Liu et al. 2024: academic tutoring 44.03% before, 19.75% after (PART_D 3.1).
- Guangzhou income: 2025 per-capita 80,591; household size 2.22; 2021 quintile means 37,850–127,548 (ratio 3.37); 2011 Gini 0.3495; 2026 Gini ~0.29; 22.5% renters (INCOME_EVIDENCE §4.3, 2024 yearbook table 8-5); Guangdong 298,000 households ≥ ¥10m (INCOME_EVIDENCE §1). The ≈163,000 household median is an author derivation (MODEL_CHECK.md).
- Jacob, Lefgren & Sims (2010): three-quarters or more fade within a year; one-year persistence about one-fifth (PART_C 2i).
- Jiang et al. (2019): person reliability 0.67–0.73 (PART_C 2g).
- Nickow et al. (2024): 0.29 SD, 89 trials (guangzhou-revision-2.4/plain-paper/citations_verified.md).
- Wei 2026 (figure 3 / table 6, p. 8): 36.9 / 9.3; spending gap 3.2× (PART_D 1.1–1.2). Wei 2026 20.1% in 2025 (abstract).

Code lines (gz_v5.py) verified for: NONHUKOU 110; SEG and NH_WEALTH 111; MED_INCOME and INC_SIGMA 112; TAL_WEALTH 113; NH_TALENT 114; TEACH_SD and TEACH_ZONE 124; MINBAN_PEN 126; HOME 149/152/264; KG_SHARE, KG_EFF, KG_ACC_SHARE, KG_ACC_GAP 156/158; PRE_SHARE and PRE_SLOPE 130; BAN_RED 128; BAN_GRAD 128/132; PRE_EFF 154; TUT_TAL_SLOPE 117; EFF_SLOPE 145; NOISE 152/162/268/338; PRIVATE_COST and AFFORD 170/178; ACAD 165/206; QUOTA 166/176/202; ELITE 187/206; ZHIBIAO 188; ZB_FLOOR 189; SCHOOL_VA 228; TOP_BAND 236; TOP_TEACH and PEER 250–281; DECAY 148/265/338; HOME_HS and BOARD_HOME 264; BOARD_SHARE 255; DYN_COMP 257/261; GROW and N_WEIGHT 265; REBAND_PERF 274; TERM_SHARE 288–294; HOL_SHARE 297/312; INSURE 296–297; RHO_DEMAND 310–312; FT_COST 315; FT_SHARE 317–318; POST_EFF 341; FT_EFF 344; HK 350–358; ART 354–358; selective places 360.

Appendix A ranges: all 32 entries in guangzhou-revision-1.6-home-input/ranges.json match Appendix A (HOL_SHARE is overridden to 0.05–0.6 in fit_reality_v2.py, as the paper says). Rev 2.5 ranges (INC_SIGMA 0.48–0.58; KG_EFF 0–0.10; KG_ACC_GAP 0–0.05; MED_INCOME 163,000; KG_ACC_SHARE 0.10) match guangzhou-revision-2.5/rev25_common.py. Rev 2.6 PRE_SLOPE 0.2–1.0 and fit target 2.5–6.0 match guangzhou-revision-2.6/rev26_common.py. Rev 2.4 ranges (N_WEIGHT 0–0.2, POST_EFF −0.05–0.1, TUT_FLOOR, BOARD_TAL, COMP_INV) match guangzhou-revision-2.4/full/common.py.

Appendix A status-of-inputs counts (9 rule/statistic, 12 literature, 8 informant) match the rows.

Appendix C: all cited files exist except sobol_summary.json (M17).

---

## 5. Other notes (not counted as errors)

- Appendix A says "Value is what the main results use." Several gz_v5.py defaults differ (n = 60,000 at line 13; MED_INCOME = 200,000 at line 23; INC_SIGMA = 0.7 at line 90; NH_TALENT = True at line 69). The sweep scripts override these, so the Appendix values are right for the main runs, but a reader of gz_v5.py will see other defaults.
- The 216-campus check (lines 192, 308) is a Revision 2.4 result (summary_legacy.json, 735 settings), not Rev 2.6. Label it.
- Line 244: "the share rises to about 16%" matches the EFF_SLOPE = 0.75 arm (16.2%), not EFF_SLOPE = 0.5 (13.6%). Name the arm.
- Line 240: the 37% → 23% figure matches the second_gate_v4.csv column nopost_Sstar; the file does not define the arm, so the description of what was removed is unverified.

## 6. Summary

Mismatches: 17 items (M1–M17). Substantive: M1, M2, M5, M6, M8, M13, M14, M15 (plus M9 as a label error). Rounding or line-citation items: M3, M4, M10–M12, M16, M17.
Not found: 12 items (N1–N12).
Internal inconsistencies: 9 items (I1–I9).
Verified: about 160 numerical claims.
# Citation check, references A–K (paper: PAPER_DRAFT.md, Revision 2.6 draft)

Read-only check. Paper line numbers refer to PAPER_DRAFT.md. Reference-list lines are 593–635 (A–K entries). Source checks used Crossref, Semantic Scholar, OpenAlex, DOI resolution, publisher/gov pages where reachable.

| Reference (paper line) | Metadata | Link | Claim verdict | Details |
|---|---|---|---|---|
| Abdulkadiroğlu, Pathak & Roth (2009), AER 99(5) 1954–1978 (593) | OK (Crossref: title, authors, vol, issue, pages, year) | No DOI given; 10.1257/aer.99.5.1954 resolves to publisher (403 to curl, DOI valid). Suggest adding DOI | SUPPORTED (line 75) | Abstract: "Simulations with field data and the theory favor breaking indifferences..." matches "design choices evaluated with simulations on real application data" |
| Behaghel, de Chaisemartin & Gurgand (2017), AEJ Applied 9(1) 140–164 (595) | OK (Crossref) | doi 10.1257/app.20150090 resolves (publisher 403 to curl; DOI registered) | PARTLY (lines 262, 474) | Abstract: boarders start outperforming controls in maths only after two years, and the effect "mostly comes from strong students". Paper's "able poorer pupils only after a delay" reframes "strong students" in a disadvantaged-pupil sample. Delay supported; "poorer/able" framing is the paper's gloss |
| Bray (1999), UNESCO IIEP Fundamentals of Educational Planning No. 61 (597) | Confirmed by a Crossref reference record (Springer 2000): "Bray, Mark. 1999. The Shadow Education System... Fundamentals of Educational Planning No. 61. Paris: UNESCO IIEP" | No DOI (book) | SUPPORTED (line 25) | Cited only as a general source |
| Bray (2024), GSE 22(5) 890–903 (599) | OK (Crossref: title, vol 22, iss 5, pp 890–903; online 2022-11-06). Abstract confirms timescapes framing (calendar/curricular/life-cycle time) | doi 10.1080/14767724.2022.2143330 resolves (T&F 403 to curl) | PARTLY / CANNOT VERIFY page claims (lines 47, 49, 103, 153, 252, 260, 455) | Topic claim (temporal features of tutoring) SUPPORTED by abstract. Page-specific claims cannot be checked: full text paywalled. Unverified: "92% of tutoring institutions shut" (p. 899, line 47, a specific number); "waiting time" (p. 897); "poached time", Fadil, Egypt (p. 894); weekday tutoring before 9 p.m. (p. 895); boarding tutorial centres (p. 896); "educational arms race" (p. 898); Bourdieu (pp. 898–899) |
| Bray, Kobakhidze, Liu & Zhang (2016), IJED 49, 291–299 (601) | OK (Crossref) | doi 10.1016/j.ijedudev.2016.04.003 resolves (Elsevier page; abstract not retrievable) | CANNOT VERIFY (line 99) | Title supports "fee-charging tutoring provided by teachers in Cambodia" (teachers charge their own pupils). Abstract not retrieved, so "mastering the curriculum requires both school and paid tutoring" is unchecked |
| Brehm & Silova (2014), JERO 6(1) 94–116 (603) | Not found in Crossref or search; only "Cambodia for Sale" chapters by Brehm (2021) indexed | No DOI given | CANNOT VERIFY (line 99) | Could not confirm journal, volume or pages |
| Caplan (2018), Princeton UP (605) | OK (Crossref: Princeton 2018 record, doi 10.23943/9781400889327) | No URL needed | SUPPORTED (line 25) | Signalling thesis of the book; not checked against text, but the attribution is standard |
| Cunha & Heckman (2007), AER 97(2) 31–47 (607) | OK (Crossref) | doi 10.1257/aer.97.2.31 (publisher 403 to curl; DOI registered) | SUPPORTED (lines 149, 262, 443, 475) | Abstract: "self productivity, dynamic complementarity and skill multipliers" matches use for self-productivity and complementarity. Note line 149 says "reduced form" of the theory, which is the paper's own framing |
| Dee & Lan (2015), EER 47, 128–142 (609) | OK (Crossref; authors Dee, Lan; doi 10.1016/j.econedurev.2015.05.007) | No DOI in reference; suggest adding 10.1016/j.econedurev.2015.05.007 | CANNOT VERIFY (lines 61, 429) | No abstract retrievable (Semantic Scholar, OpenAlex, publisher page all empty). The "0–0.20 SD school value-added" figure is unverified |
| Feenberg & Coutts (1993), JPAM 12(1) 189–194 (611) | Crossref: authors, vol 12, iss 1, year 1993 OK; page 189 only | doi 10.2307/3325474 resolves (JSTOR 200) | CANNOT VERIFY (line 75) | Generic attribution (TAXSIM as NBER US tax-simulation model); article is an intro to TAXSIM. End page 194 not confirmed |
| General Office of the CPC Central Committee & General Office of the State Council (2021) (613) | Reference has no date, URL or document number. Title given in English and Chinese | No URL. gov.cn URL I guessed returned 404 (not a verdict on the document) | CANNOT VERIFY (lines 47, 410) | Policy existence is well documented (Double Reduction, July 2021). Reference should state the date (24 July 2021 per common citation) and give a URL |
| Guangzhou Admissions Office (2026a), 2026年广州市中考志愿填报准时结束 (615) | OK: page title matches | https://gzzk.gz.gov.cn/gkmlpt/content/10/10844/post_10844384.html returns 200 | SUPPORTED (lines 43, 386–387) | Page: 2026 applicants 149,479; non-Guangzhou hukou 31,652; 29,451 eligible for public senior high. 31,652/149,479 = 21.2%. All match |
| Guangzhou Admissions Office (2026b), 关于做好2026年普通高中名额分配招生工作的通知 (617) | OK: title matches | https://www.gz.gov.cn/xw/tzgg/content/mpost_10788681.html returns 200 | PARTLY (line 55) | Notice supports: at least 50% of plans allocated to junior schools; minimum score applies. It does NOT contain the total of 31,858 quota places, which line 55 attributes to it. That total is in the lottery-results notice (post_10809606), which is not in References (see problems) |
| Guangzhou Admissions Office (2026c), 2026年广州市高中阶段学校招生考生报考范围一览表, item 4 (619) | OK: title matches; reproduced in 新快报 | https://www.xkb.com.cn/articleDetail/495176 returns 200 | SUPPORTED (line 55, QUOTA) | Item 4: non-local pupils at 省/市/区属公办 schools limited to 8%–18% of each school's plan |
| Guangzhou Education Bureau (2024), 2027年—2029年广州中考新政 (621) | Year wrong. The page is dated 2025-06-06 and reports that the Bureau issued the 2027–2029 reform on 5 June 2025. Reference gives 2024 | https://www.gz.gov.cn/zwfw/zxfw/jyfw7/content/post_10298282.html returns 200 | SUPPORTED on content (lines 55, 422); year wrong | Page: non-local cap rises from 8%–18% to 8%–20% (up 2 points). Cited title is the news headline; the formal document is 《2027—2029年深化高中阶段学校考试招生制度改革的实施意见》 |
| Guangzhou Education Bureau (2026), 2025年广州市教育事业发展统计公报 (623) | OK: title matches; published 2026-06-15 | https://jyj.gz.gov.cn/gk/sjtj/content/post_10855964.html returns 200 | SUPPORTED (lines 39, 404) | 2,161 kindergartens; inclusive 1,845 (so non-inclusive 316 = 14.6%); inclusive children 91.26% of about 511,000 (51.10万). 8.74% and about 44,700 are arithmetic on these figures |
| Guangzhou Statistics Bureau (various years), Guangzhou statistical yearbook (625) | Vague: "various years", no per-volume entries | https://tjj.gz.gov.cn/ returns 200 (home page only) | CANNOT VERIFY (lines 387–391, appendix A1/A2) | Yearbook table numbers (2022 table 8-4; 2024 table 8-5) and the 2021 quintile means were not checked (PDFs not fetched). Two other sources cited in the same rows are missing from References (see problems) |
| Heckman, Tian, Zhang & Zhou (2026), NBER w34833 (627) | OK: Crossref/NBER title and authors; 2026 | doi 10.3386/w34833 resolves; NBER PDF returns 200 | CANNOT VERIFY (lines 262, 443, 475) | Title and authorship confirmed. Claim "no estimate for ages 15–18 in China" is a negative claim not checked. Abstract not retrieved |
| Hurun Research Institute (2025), 2024胡润财富报告 (629) | OK: page dated 2025-02-27 | https://www.hurun.net/zh-CN/Info/Detail?num=WH4FGWHNVOMT returns 200 | SUPPORTED with wording fix (line 254) | Page: Guangdong has 298,000 households (29.8万) with 千万 (10 million RMB) investable assets in 2024. The paper says "assets above ¥10 million"; source says investable assets. Wording should match |
| Jacob, Lefgren & Sims (2010), JHR 45(4) 915–943 (631) | OK (Crossref: title, authors, vol 45 iss 4, pp 915–943, 2010). Crossref also lists 10.1353/jhr.2010.0029 | doi 10.3368/jhr.45.4.915 resolves to jhr.uwpress.org (200) | SUPPORTED for "three-quarters or more fading out within one year" (lines 234, 437). PARTLY for "one-year persistence about one-fifth (US)" (line 437 table) | Abstract (North Carolina data): "three-quarters or more fading out within one year". The one-fifth figure is not in the abstract; unverified |
| Jiang, Kim, Wang & Wang (2019), JAEPR 4(1) (633) | OK: Crossref authors Chunlian Jiang, Do-Hong Kim, Chuang Wang, Jincai Wang; 2019; vol 4 iss 1 | doi 10.55370/jaepr.v4i1.768 resolves (Crossref record) | PARTLY (lines 338, 415) | Abstract: 2014 gaokao maths test; person reliability and separation "low". The numeric range 0.67–0.73 is not in the abstract; CANNOT VERIFY numbers without full text. "No test-retest study found" is the paper's own search claim |
| Knudsen et al. (2021), JAMA 325(19) (635) | OK (Crossref; title in JAMA is "Colorectal Cancer Screening: An Updated Modeling Study for the US Preventive Services Task Force"; authors match "Knudsen, A. B., et al.") | doi 10.1001/jama.2021.5746 resolves (Crossref record) | SUPPORTED (line 75) | Abstract: "Comparative modeling study using 3 microsimulation models", for screening from ages 45, 50, 55. Paper's "three independent simulation models" matches (independence not stated in abstract). End page 2011 not confirmed (Crossref gives 1998 only) |

## Problems (paper line numbers)

1. **Line 55, Guangzhou Admissions Office (2026b): wrong source for 31,858.** The total of 31,858 quota places is in the lottery-results notice (gzzk post_10809606), not in the quota-allocation notice (post_10788681). The lottery notice is cited at line 188 but is not in References. Fix the citation at line 55 and add the lottery notice to References.

2. **Line 189 (appendix A3, ZB_FLOOR row): "its level is set locally" is NOT SUPPORTED.** The 2026 quota notice (post_10788681) sets a formula: the minimum score equals the mean of each school's last-three-year first-batch hukou cut-offs minus 40 points, and must not fall below the city public-school control line. Rewrite the Status/Source cell.

3. **Line 55 and reference line 621, Guangzhou Education Bureau "2024": wrong year.** The 2027–2029 reform was issued 5 June 2025 (page dated 2025-06-06). Change to 2025 in the in-text citation and the reference. The reference title should also be the formal document name (《2027—2029年深化高中阶段学校考试招生制度改革的实施意见》) or make clear the cited page is the news release.

4. **Lines 49 and 260: "Fadil" and "Bourdieu" are cited with no References entry.** Both are in the A–K range. Add entries (Fadil's Egypt work, Bourdieu's capital framework), or cite the works Bray (2024) draws on.

5. **Missing References for sources cited in the text or appendix (A–K range).**
   - Line 188 (ZHIBIAO row): lottery-results notice gzzk post_10809606. Not in References (see problem 1).
   - Line 390 (MED_INCOME row): "Guangzhou Statistics Bureau, 2026 Q1–Q3 release" and "2025 Statistical Communiqué (gz.gov.cn post_10804075)". Neither in References. Reference 625 is "various years" with no itemised entries.
   - Line 357 (ART_SHARE row): "2026 plan (gz.gov.cn mpost_4879108)". Not in References.
   - Guangzhou Statistics Bureau entry (625): itemise the yearbook volumes and tables cited (2022 table 8-4; 2024 table 8-5; 2025 tables 8-1 to 8-9) with URLs.

6. **Line 47, Bray (2024, p. 899): "92% of tutoring institutions shut" is a specific number that could not be checked.** Full text is paywalled (T&F 403) and the abstract does not contain it. Mark CANNOT VERIFY or find the source text before circulation. The same applies to the page numbers at lines 49, 153, 260 (pp. 894–899).

7. **Line 262 (Behaghel et al., 2017): "able poorer pupils" overstates the source.** The source reports that the boarding effect in mathematics starts two years after admission and "mostly comes from strong students". Reword to say "strong pupils in a disadvantaged-pupil boarding school".

8. **Line 338 and line 415 (Jiang et al., 2019): "person reliability of 0.67–0.73".** The abstract only says person reliability was "low". The 0.67–0.73 figures need checking against the full text.

9. **Line 437 (Jacob et al., 2010 row): "one-year persistence about one-fifth (US)" is not in the abstract.** Check the full text or remove.

10. **Line 254 (Hurun, 2025): wording.** The source reports investable assets of at least ¥10 million (千万可投资资产), not "assets above ¥10 million". The number 298,000 (29.8万) is correct.

11. **Line 47 and reference 613 (General Office, 2021): no date or URL in the reference.** Add the issue date (24 July 2021 under the common citation) and the official URL. I could not reach a gov.cn URL to verify the text.

12. **Line 99 (Brehm & Silova, 2014; Bray et al., 2016): not verified.** Brehm & Silova is not in Crossref; check journal details (JERO 6(1) 94–116) against the journal site. Bray et al. (2016) abstract is not retrievable; the title supports the first half of the claim only.

13. **Missing DOIs (not errors):** Dee & Lan (2015): 10.1016/j.econedurev.2015.05.007. Park et al. (2015): 10.1016/j.jce.2015.10.013. Add both to the reference list.

14. **Dee & Lan (2015) and Park et al. (2015): effect sizes ("0 to 0.20 SD", lines 61, 429) cannot be verified.** No abstract was retrievable. These are magnet-school studies; the paper's sentence should say which estimate is taken from which study.

15. **Feenberg & Coutts (1993): end page.** Crossref and JSTOR show page 189 only. Confirm 189–194 on JSTOR.

16. **Knudsen et al. (2021): end page.** Crossref gives 1998; the reference says 1998–2011. Confirm.

17. **Heckman, Tian, Zhang & Zhou (2026): "no estimate for ages 15–18 in China" (line 443) is a negative claim and is not checked.**

## Summary by status

- SUPPORTED: Caplan (2018); Cunha & Heckman (2007) (including self-productivity wording); Abdulkadiroğlu et al. (2009); Knudsen et al. (2021); Jacob et al. (2010) (three-quarters claim); Hurun (2025) (number; wording fix); Guangzhou Admissions Office 2026a and 2026c; Guangzhou Education Bureau 2026; Guangzhou Education Bureau 2024 content (year wrong).
- PARTLY: Behaghel et al. (2017); Guangzhou Admissions Office 2026b (31,858 misattributed); Jacob one-fifth; Jiang et al. (2019) numbers; Bray (2024) topic (page claims unchecked).
- CANNOT VERIFY: Bray (2024) page claims including the 92% figure; Bray et al. (2016) abstract; Brehm & Silova (2014) (not indexed); Feenberg & Coutts (generic); General Office (2021) (no URL); Guangzhou Statistics Bureau yearbook tables; Dee & Lan (2015) and Park et al. (2015) effect sizes; Heckman et al. (2026) negative claim.
- NOT SUPPORTED: line 189 (ZB_FLOOR "its level is set locally").
- Uncited/missing in-text: Fadil (line 49), Bourdieu (lines 49, 260). Missing references for sources cited in the appendix: lottery notice, 2025 communiqué (post_10804075), 2026 plan (mpost_4879108), Guangzhou statistics releases.
- Every reference in the A–K range is cited in the text (checked by grep), except that the Bray (1999) entry is cited only once.
# Citation check, references L–Z (PAPER_DRAFT.md, Revision 2.6)

Scope: references whose first author or organisation begins L–Z. Paper line numbers refer to the Read view of PAPER_DRAFT.md. The paper was not edited.

Method. Metadata from Crossref (api.crossref.org) and OpenAlex. Abstracts from Semantic Scholar, OpenAlex, and WebFetch/WebSearch where publisher pages were reachable. Publisher sites (Elsevier ScienceDirect, SAGE full text, Wiley, Taylor & Francis, JSTOR-type pages) returned HTTP 403 or redirect-only pages, so abstracts for several items could not be read. DOI resolution: 200 or 403 for every DOI listed (403 = publisher bot block; Crossref registers all of them). The Nanfang Daily URL was fetched and its content checked.

## Table

| Reference | Metadata | Link | Claim verdict | Details |
|---|---|---|---|---|
| Liu, Morgan, Zhang & Wu (2024), *Sage Open* 14(2) (Line 47, 175, 482) | OK. Authors, title, Sage Open 14(2) match Crossref. | DOI 10.1177/21582440241255864 registered (403 to this client). | CANNOT VERIFY for "19.75% of pupils still tutored" (Lines 47, 175, 482). Abstract says 486 questionnaires and 23 interviews at one primary/secondary school in Guangzhou; family SES affects spending before and after the policy; lower-SES parents "more influenced by the policy." The 19.75% figure is not in the abstract and full text was blocked (403). | Full text needed to check 19.75%. |
| Liu & Bray (2025), *IJED* 119, 103451 (Line 153, 454) | OK. Authors, title, IJED 119, 103451, 2025 match Crossref. | DOI 10.1016/j.ijedudev.2025.103451 resolves (Elsevier linkinghub 200). | PARTLY. Secondary summary (ECNU repository) says parents kept seeking tutoring despite the policy, using heuristics; continuity. The paper's specific mechanisms ("fear of falling" when a child slips below family position; classmates' purchases) are not confirmed by any abstract text I could read. | Full abstract blocked. |
| Loyalka & Zakharov (2016), *IJED* 49, 22–30 (Line 52, 105, 262, 413, 473) | OK. Crossref matches. | DOI 10.1016/j.ijedudev.2016.01.008 resolves (200). | SUPPORTED (via secondary summaries of the abstract). High achievers benefit; low achievers tend to use lower-quality programmes. The 0.13 SD figure mentioned in a secondary source is for high achievers, and was not significant for low achievers. | Full abstract not reached. |
| Morris, White & Crowther (2019), *Stat Med* 38(11), 2074–2102 (Line 87) | OK. Crossref matches. | DOI 10.1002/sim.8086 registered. | SUPPORTED. Abstract lists "aims, data-generating mechanisms, estimands, methods, and performance measures (ADEMP)." | none |
| *Nanfang Daily* (2026, May 18) (Line 55, 421, 425) | Incomplete. No author, no article title, date "May 18" not confirmed. The paper's title "Guangzhou 2026 senior-high admissions plan" is not on the page. | The cited URL https://www.gz.gov.cn/zwfw/zxfw/jyfw7/content/post_10844890.html resolves (200), but its content is different: title 2026年广州中考超14.9万人填报志愿 (Guangzhou Daily via gov.cn, dated 6 June 2026). | NOT SUPPORTED. The page reports applicant figures (149,479 candidates; 127,293 applied to general senior high). It does not state the plan totals the paper attributes to it: 101,720 general places, 77,242 public (75.9%), 22,509 private (22.1%), or ELITE 14,260 places. | Wrong target or wrong version. The same URL is used for Appendix A3 (Line 421) and A3 ELITE (Line 425). The plan totals need a correct source. |
| Nickow, Oreopoulos & Quan (2024), *AERJ* 61(1), 74–107 (Line 51, 456) | OK. Crossref matches (online 27 Nov 2023; vol 61(1) 2024). | DOI 10.3102/00028312231208687 registered (403 to this client). | SUPPORTED. Abstract: pooled ES 0.288 SD (SE 0.029). Study count of 89 RCTs comes from a secondary listing (Stanford NSSA), not the abstract. "Mostly outside China" not checked. | |
| Nye, Konstantopoulos & Hedges (2004), *EEPA* 26(3), 237–257 (Line 401, Appendix only) | OK. Crossref matches. | DOI 10.3102/01623737026003237 registered (403 to this client). | PARTLY. Abstract confirms random assignment (STAR) and larger effects on mathematics than reading. It does not give the 0.15–0.45 SD range the paper uses, and the appendix itself says no single study gives that range. | The appendix row is honest about this, but the citation is listed as supporting the range. |
| OECD (2019), *PISA 2018 Results, Vol. II* (Line 177, 400, 484) | Metadata OK. Paper lacks DOI. Search result indicates DOI 10.1787/26510a6c-en. | OECD page 403 to this client. | CANNOT VERIFY the B-S-J-Z figure of 12.6% (SES explains 12.6% of reading variance). Search returned an OECD-average figure of about 12%, not the B-S-J-Z row. | Check the B-S-J-Z row of the PISA 2018 Vol. II socio-economic table in the full report. |
| Park, Shi, Hsieh & An (2015), *JCE* 43(4), 825–843 (Line 61, 429) | Metadata OK. Paper lacks DOI. | DOI 10.1016/j.jce.2015.10.013 resolves (200). | CANNOT VERIFY the "0 to 0.20 SD" school value-added (Line 61, 429). Secondary summary says magnet high-school attendance significantly raises college entrance scores; no effect size was reached. | Note: Dee & Lan (2015) summary says elite attendance does not meaningfully improve the marginal student, which is in tension with "0 to 0.20 SD" attributed jointly to Park and Dee & Lan. |
| Rao, Yang, Gong, Su, Perlman, Sun, Zhang & Zhou (2025), *Int J Early Childhood* (Line 41, 258, 405) | Authors match. Paper omits volume and pages: Crossref gives 57(3), 731–754. | DOI 10.1007/s13158-025-00418-4 resolves (200). | SUPPORTED for the stated finding: N=697 in Shanghai and Guizhou; preschool quality not associated with child outcomes by Grade 2 after controls. PARTLY for use at Line 258: the paper uses Rao to "bound" the lasting effect of preschool quality at 0 to 0.10 SD. Rao found a null association, not a bound. | Add volume and pages. |
| Reardon, Kasman, Klasik & Baker (2016), *JASSS* 19(1), 8 (Line 75) | OK. Crossref matches. | DOI 10.18564/jasss.2993 resolves (200). | PARTLY. Abstract: an agent-based model of a stylised sorting process, examining five mechanisms linking family resources to college sorting. It does not say it estimates what admissions policies could achieve, and it does not mention the US. The policy-estimation claim belongs to Reardon et al. (2018). | |
| Reardon, Baker, Kasman, Klasik & Townsend (2018), *JPAM* 37(3), 630–657 (Line 75) | OK. Crossref matches. | DOI 10.1002/pam.22056 registered (403 to this client). | SUPPORTED. Abstract: simulation of SES-based affirmative action and the outcomes it produces. | |
| Rivkin, Hanushek & Kain (2005), *Econometrica* 73(2), 417–458 (Appendix A, Line 401) | OK. Crossref matches. | DOI 10.1111/j.1468-0262.2005.00584.x registered (403 to this client). | PARTLY / NOT SUPPORTED as characterised. Abstract: a panel of Texas schools (UTD Texas Schools Project) with lower-bound variance estimates of teacher quality. It is not a random-assignment study, and the abstract does not say mathematics effects are larger. | Describes the source as "random-assignment and panel," which is wrong for Rivkin. |
| Sieverding, Krafft & Elbadawy (2019), *CER* 63(4), 562–590 (Line 99) | OK. Crossref matches. | DOI 10.1086/705383 registered (403 to this client). | SUPPORTED. Abstract: in general secondary school, tutoring is so widespread that teachers and students shirk in school. | |
| Sutherland & Figari (2013), *IJM* 6(1), 4–26 (Line 75) | Year: paper says 2013; Crossref dates it 2012. Paper lacks DOI 10.34196/ijm.00075. | DOI registered; the PDF link that Crossref implies returned 404 (not the paper's link, which is not given). | PARTLY. Abstract confirms EU-wide EUROMOD. "Every member state" is not in the abstract. | Confirm year (2012 vs 2013) and add DOI. |
| Wang, Jiang, Pang, Yang, Zhang & Rozelle (2024), *CYSR* 166, 107956 (Line 41, 258, 405, 407) | OK. Crossref matches. | DOI 10.1016/j.childyouth.2024.107956 resolves (200). | SUPPORTED. Abstract: 1,285 children; preschool attendance +0.47 SD on cognitive development; global quality +0.11 SD; larger gains for disadvantaged children. | Line 407 "quality gains larger for disadvantaged children (no separate size reported)" is accurate. |
| Wei (2024), *ECNU Review of Education* 7(3), 738–761 (Line 47, 61, 176, 453, 483; Appendix 408) | OK. Crossref matches (pages 738–761 omitted in paper). | DOI 10.1177/20965311241243389 registered (403 to this client). | NOT SUPPORTED as cited for the 2017 and 2018–19 figures, pending full text. The abstract reports the 2019 CIEFR-HS survey (AY 2018–2019): 24.4% of elementary and 15.5% of high-school students in out-of-school subject tutoring. It does not report 36.1% in 2017 (Line 47) or 39.6% senior-high first-tier participation (Lines 61, 176, 453, 483). | The 39.6% is used as the upper ceiling for holiday tutoring (Lines 176, 453). It needs verification. |
| Wei (2026), CIEFR working paper, figure 3 (Lines 47, 175, 178, 286, 290, 409–410, 414, 482, 485) | No Crossref record. No URL or DOI given. Title given in References. | None. | CANNOT VERIFY. Not found in searches. Caixin (2024) reports CIEFR round four participation at 13.5% in 2023, which matches Line 47. The 36.9% vs 9.3% quartile ratio (4.0) and 20.1% for 2025 are not confirmed. The "3.2× spending gap" (Appendix A2 EFF_SLOPE) is not confirmed. | Needs a URL or DOI. |
| Wu, Wei, Zhang & Zhou (2019), *China Econ Review* 55, 143–167 (Line 61, 431) | OK. Crossref matches. | DOI 10.1016/j.chieco.2019.03.004 resolves (200). | PARTLY. Abstract: one rural county, RD design. Elite school enrolment has small, insignificant effect on borderline students; magnet class +0.435 SD for borderline students; teacher effect "roughly 40%" of peer effect. The paper's "studies... find gains of up to 0.435 SD" generalises from one study and omits the insignificant elite-school result. The "about seven-tenths peer" figure is derived from the 40% ratio, and the abstract says it is suggestive. | |
| Yang (2026), *Economies* 14(9), 415 (Appendix A2 BAN_GRAD line 411) | OK. Crossref matches. | DOI 10.3390/economies14090415 resolves (MDPI page 403 to this client). | PARTLY. Cited as "evidence on how families kept buying tutoring after 2021." Abstract is a calibrated overlapping-generations model with a ban, imperfect enforcement, and a tax. It says imperfect enforcement can widen access gaps. It does not estimate a compliance gradient by wealth. | Model, not evidence; overstated as literature support for "poorer families comply more." |
| Zhang, L. (2024), *Frontiers of Education in China* 19(3), 335–353 (Line 51, 456; Appendix 412) | Authors and pages match the publisher listing (Zhang Linjing). Paper lacks DOI 10.3868/s110-010-024-0018-8, which resolves (200). | Resolves. | SUPPORTED. Meta-analysis of 21 studies finds low correlation between tutoring and achievement; insignificant after trim-and-fill (secondary summary). | Add DOI. |
| Zhang, R., Huang, X., & Lü, H. (2012), *Urban Observation* 2012(2), 147–153 (Appendix A1, lines 391) | No Crossref record. Chinese-language title in the paper. | None found. | CANNOT VERIFY. Search did not find the article. The Gini values (0.26 lower bound; 2011 survey 0.3495) and the derived σ 0.48–0.58 are not checked. | Needs CNKI or journal check. |
| Zhang & Xie (2016), *Chinese Sociological Review* 48(1), 64–82 (Line 51, 412) | Metadata OK. Paper lacks DOI 10.1080/21620555.2015.1096193 (online 2015-12-17; print 2016). | DOI registered (403 to this client). | PARTLY. Cited for "small, null or even negative effects" of Chinese tutoring. Abstract (CFPS 2010): tutoring and spending predict higher verbal and math performance; the math difference is insignificant after controls. The finding is positive for verbal and null for math, so "negative" is not supported by this source. | Add DOI. |
| Zhang, An & Chen (2025), *Applied Economics* 57(1), 106–119 (Line 51 as "Zhang, Z. et al., 2025"; Appendix 412) | Metadata OK. Paper lacks DOI 10.1080/00036846.2024.2386843 (online 2024-08-13). | DOI registered (403 to this client). | SUPPORTED. Abstract (CEPS, 2SLS): tutoring significantly reduced standardised scores; effects larger for students in lower-ranked schools. | In-text "Zhang, Z. et al." and Appendix "Zhang, An & Chen" are inconsistent; use one form. |
| *New Express* (2026, 19 May), p. A16 (Appendix A2 PRIVATE_COST, Line 423) | Not in References list. | None. | NOT CHECKED (source missing from References). | Add to References or remove. |

## Problems (paper line numbers)

1. **Line 55, 421, 425 — wrong target / mismatched citation.** The *Nanfang Daily* reference (URL gz.gov.cn post_10844890) does not contain the 2026 plan totals (101,720 general places; 77,242 public; 22,509 private; ELITE 14,260). The page is a Guangzhou Daily article dated 6 June 2026 about applicant numbers. The reference's title and date ("May 18") do not match. Needs a correct source for all plan figures.
2. **Line 423 — uncited reference.** *New Express* (19 May 2026, p. A16) is cited in Appendix A2 but missing from References.
3. **Line 47, 175, 482 — Liu et al. (2024) 19.75%.** Not in the abstract, and full text was blocked. Cannot verify. The lower-SES finding (abstract) is consistent with "poorer families comply more" at Line 411, but "more influenced" is not the same as "comply more" (PARTLY).
4. **Line 47, 61, 176, 453, 483 — Wei (2024) 36.1% (2017) and 39.6% (senior high, first-tier).** The abstract reports 2018–19 data: 24.4% (elementary) and 15.5% (high school) in subject tutoring. Neither 36.1% for 2017 nor 39.6% is in the abstract. The 39.6% is used as the holiday-tutoring ceiling (Lines 176, 453) and the 2017 figure is attributed to Wei 2024. Likely mis-cited or the wrong year. Check full text.
5. **Line 47, 175, 178, 286, 290, 409–410, 414, 482, 485 — Wei (2026).** Unpublished CIEFR working paper with no URL or DOI. Only the 13.5% (2023) figure is corroborated by secondary reporting. The 36.9%/9.3% quartile figures, 20.1% (2025), and "3.2×" spending gap are unverified. Provide a URL or DOI.
6. **Line 177, 400, 484 — OECD (2019) 12.6%.** Not confirmed; the OECD average is about 12%. Check the B-S-J-Z row in the PISA 2018 Volume II tables.
7. **Line 51 — Zhang & Xie (2016) cited for "small, null or even negative effects."** Abstract finds positive effects on verbal performance and null on math. "Negative" is not supported by this source (PARTLY). Zhang, Z. et al. (2025) does support "negative."
8. **Line 75 — Reardon et al. (2016, 2018).** The 2016 paper does not estimate what admissions policies could achieve; only the 2018 paper does. Attribute the policy claim to 2018 only (PARTLY).
9. **Line 75 — Sutherland & Figari (2013).** "Every member state" is not in the abstract. Crossref dates the issue to 2012 while the paper says 2013; confirm the year and add the DOI (10.34196/ijm.00075).
10. **Line 153, 454 — Liu & Bray (2025).** The specific mechanisms ("fear of falling"/child slipping below family position; classmates' purchases) are not confirmed by the abstract text available. The general topic of parental heuristics and continuity matches (PARTLY).
11. **Line 61, 429 — Park et al. (2015), school value-added 0 to 0.20 SD.** No effect-size figure reached. The "0 to 0.20 SD" range is attributed jointly with Dee & Lan (2015), whose summary reports no meaningful gain for marginal students. Verify the magnitude or drop the attribution.
12. **Line 61, 431 — Wu et al. (2019), "studies... find gains of up to 0.435 SD, about seven-tenths... attributable to peers."** One rural county RD study; the 0.435 SD is for borderline students in magnet classes; the elite-school effect is insignificant; the 71% peer share is derived from "roughly 40%." Overgeneralised (PARTLY).
13. **Line 258 — Rao et al. (2025) and Wang et al. (2024) "bound" KG_EFF at 0 to 0.10 SD.** Rao finds a null association (no bound); Wang measures effects at ages 3–5. Neither measures persistence to age 15 (PARTLY).
14. **Line 401, Appendix A2 TEACH_SD — Rivkin et al. (2005) described as "US random-assignment and panel estimates, larger in mathematics."** Rivkin is panel-only (Texas); the abstract does not say mathematics is larger. Nye et al. (2004) is the random-assignment, larger-in-maths study. Correct the attribution. The 0.15–0.45 SD range is not from either source (the appendix already discloses this).
15. **Line 411, Appendix A2 BAN_GRAD — Yang (2026) as "evidence on how families kept buying tutoring."** Yang is a calibrated model, not evidence on behaviour (PARTLY).
16. **Line 411, Appendix A2 BAN_GRAD — Liu et al. (2024).** "More influenced by the policy" is not the same as "comply more" (PARTLY).
17. **Metadata gaps (no error in the text, but incomplete):** Park (2015) missing DOI 10.1016/j.jce.2015.10.013; Zhang & Xie (2016) missing DOI 10.1080/21620555.2015.1096193; Zhang, An & Chen (2025) missing DOI 10.1080/00036846.2024.2386843; Zhang, L. (2024) missing DOI 10.3868/s110-010-024-0018-8; Rao et al. (2025) missing volume 57(3) and pages 731–754; Sutherland & Figari (2013) missing DOI and year check (Crossref 2012); OECD (2019) missing DOI (search indicates 10.1787/26510a6c-en); Wei (2024) pages 738–761 omitted.
18. **In-text form inconsistency:** Line 51 uses "Zhang, Z. et al., 2025" while Appendix line 412 uses "Zhang, An & Chen (2025)." Use one form.
19. **Unverifiable entries:** Zhang, R., Huang, X., & Lü, H. (2012) (Appendix line 391; Gini figures) could not be found. Wei (2026) has no URL or DOI.

## Cannot verify (summary)

Full text or abstract was blocked for Liu et al. (2024), Liu & Bray (2025), Loyalka (2016), Park et al. (2015), Nye et al. (2004), Rivkin et al. (2005), Reardon et al. (2018), Wei (2024), Sieverding (2019) claims beyond the abstract, and the Morris, Nickow and Wang abstracts were read via Semantic Scholar. Wei (2026), OECD (2019) B-S-J-Z figure, Zhang R. (2012), and New Express (not in References) could not be checked.
# Fact-check: Wei (2024) tutoring rates and PISA 2018 ESCS variance

Produced via DeepSeek research (deepseek-research, two runs) plus a local spot-check. Confidence notes are in each section.

## 1. Wei (2024), ECNU Review of Education 7(3), 738-761, DOI 10.1177/20965311241243389

### (a) 39.6% for senior high (普通高中) in first-tier cities, before 2021?
YES, as a table cell only.
- Table 5, row "Senior high school", column "First-tier cities" = 39.6. Table 5 covers out-of-school SUBJECT-oriented tutoring (校外学科类补习), 2019 CIEFR-HS, academic year 2018-2019 (pre-2021).
- Table 5 caption: "Participation of elementary and high school students in out-of-school subject-oriented tutoring and related average expenditure in rural and urban areas across China."
- The running text never quotes 39.6. It quotes only the Total column for first-tier cities (46.2%).
- Page: approximately pp. 750-751 (page not verified). Table number is verified via secondary sources.

Verification status: I could not access the SAGE PDF or the full HTML tables. The 39.6 cell comes from DeepSeek's reading of SAGE full-text snippets and of a Chinese CIEFR brief table (魏易、陆伟 2021). My local check of the CIEFR brief (https://ciefr.pku.edu.cn/cbw/kyjb/1bc62e370349437daad82c582fa865c0.htm) confirmed the prose: first-tier 46.2%, second-tier 34%, and stage rates 25.3% (primary), 27.8% (junior), 18.1% (senior). The 39.6 table cell did NOT appear in the cached HTML, so I could not confirm it myself.

Verbatim prose (SAGE full text, via DeepSeek):
"According to the sample of students enrolled in elementary and high schools in the 2019 CIEFR-HS, on average, 24.4% of elementary and high school students participated in out-of-school subject-oriented tutoring in AY 2018-2019. As Table 5 shows, there was a significant rural-urban divide in the participation rate at 31.4% in urban areas compared to 14.1% in rural areas. Among urban subdivisions, the participation rate in first-tier cities was as high as 46.2%, compared to 34% in second-tier cities."

### (b) All tutoring participation rates reported

Table 5, subject-oriented tutoring, 2019 CIEFR-HS (AY 2018-19), %:

| Stage | Total | Urban | Rural | First-tier | Second-tier | County towns |
|---|---|---|---|---|---|---|
| Elementary | 25.3 | 32.4 | 14.9 | 44.1 | 36.5 | 20.8 |
| Junior high | 27.8 | 36.5 | 16.0 | 57.3 | 36.0 | 22.8 |
| Senior high | 18.1 | 23.2 | 9.0 | 39.6 | 25.7 | 16.0 |
| Total | 24.4 | 31.4 | 14.1 | 46.2 | 34.0 | 20.1 |

Table 6, interest-oriented tutoring (兴趣类), same survey, %:

| Stage | Total | Urban | Rural | First-tier | Second-tier | County towns |
|---|---|---|---|---|---|---|
| Elementary | 22.3 | 32.5 | 7.4 | 47.5 | 31.6 | 21.3 |
| Junior high | 9.6 | 14.5 | 2.9 | 24.0 | 12.2 | 10.3 |
| Senior high | 5.8 | 6.7 | 4.1 | 10.1 | 5.4 | 7.4 |
| Total | 15.5 | 22.2 | 5.5 | 34.9 | 20.8 | 15.2 |

Table 8, 2017 vs 2019 (no stage or tier breakdown), %:
- Subject tutoring: 2017 full sample 38.0; 2019 full sample 24.4; 2017 panel 34.0; 2019 panel 26.8
- Interest tutoring: 2017 full sample 21.0; 2019 full sample 15.5; 2017 panel 18.8; 2019 panel 14.1

Not reported: any regional (east/central/west) or income-quartile tutoring rate. Only the table cells above were reported by DeepSeek; I did not independently verify Tables 6 and 8.

### (c) 36.1%
NOT FOUND in the text or tables that were accessed. Not fully excluded, because the PDF was not accessible and figure images were not checked. Nearby values that do appear: 36.2% (urban household education spending as a share of income), 36% (rural higher-education spending share, Table 4), and about 36% of schools offering at least one after-school service (schools, not students).

Access note: SAGE journal pages and the PDF returned 504 errors. Accessed: DOAJ abstract, SAGE China mirror (prose only, table bodies stripped), OpenAlex (no repository full text), CIEFR 2021 brief and its archived copy, and a CIEFR WeChat copy. No ResearchGate, CORE or Scholar copy was found.

## 2. OECD (2019), PISA 2018 Results (Volume II), DOI 10.1787/b5fd1b8f-en

### ESCS variance explained in READING
YES, B-S-J-Z (China) = 12.6%. OECD average = 12.0%.
- Table II.1 [1/2], "Snapshot of socio-economic disparities in academic performance", Executive Summary, printed p. 16 (continues on p. 17). Column header: "Strength: Percentage of variance in reading performance explained by ESCS (R²)". Source note cites Table II.B1.2.3 (among others).
- Table II.B1.2.3 itself is an online-only annex table. DeepSeek could not download it, so the 12.6 point estimate rests on Table II.1 and on a third-party reproduction (OECD working paper "Benchmarking the performance of China's education system", Table 5.3, reproducing B-S-J-Z 12.6 and OECD average 12.0). Standard errors were not obtained.
- Chapter 2 text (p. 54 section on gradient strength; Figure II.2.5, p. 60) gives OECD average 12% without a China-specific figure in the text.
- B-S-J-Z mean reading score 555 and OECD average 487 are from the same table.

### DOI
CONFIRMED via Crossref (api.crossref.org/works/10.1787/b5fd1b8f-en): DOI 10.1787/b5fd1b8f-en, title "PISA 2018 Results (Volume II): Where All Students Can Succeed", OECD Publishing, published 2019-12-03. Direct doi.org and iLibrary fetches returned 404 from the research tool. The OECD landing page https://www.oecd.org/en/publications/pisa-2018-results-volume-ii_b5fd1b8f-en.html loaded.

## Caveats
- Wei (2024): the 39.6 cell and the table page numbers are from secondary text, not the primary PDF. Treat the page numbers as approximate.
- PISA: 12.6 is confirmed through Table II.1 (p. 16) and a third-party copy of Table II.B1.2.3. The annex table itself was not retrieved.
