# PARAMETERS: every input of `gz_v5.run()` in the Revision 2.3 (v4) design

Generated for `fit_reality_v4.py` (SEED 1122026, 20,480 settings, 40,000 pupils each; same draws and cohort seeds as v3 except for the Revision 2.3 changes below). Swept inputs are drawn independently from uniform ranges (`ranges.json`, with HOL_SHARE widened to 0.05-0.6, plus HOME_HS, BOARD_HOME, HOME_FADE_RATIO, TUT_TAL_SLOPE, and in v4 GROW and DYN_COMP, drawn from a separate RNG stream `SeedSequence([SEED, i, 23])` so every other input of a draw equals its v3 value); `HS_TEACH_SD` is set equal to `TEACH_SD`; `DECAY_HOME = DECAY * HOME_FADE_RATIO`. Settings are accepted when pre-gate share is 15-30%, post-gate share 20-40% and wealth R2 of zhongkao 8-17%. Revision 2.3 fixes in v4: `BOARD_LINK=True`, `ROUTE_STD=True`, `TUT_STD=True` (all default to off/False in `gz_v5.py`, which then reproduces Revision 2.2 and Revision 1.4 exactly). Unit convention (TUT_STD=True): tutoring effects are in SD of the relevant exam score, measured with all tutoring effects removed from the same cohort. "Assumption" means no direct empirical basis. The source column is a summary of the notes in `gz_v5.py` and `ASSUMPTIONS.md` (working-paper folder), not a fresh literature review.

| Input | Meaning | Value in v3 design | Source / basis |
|---|---|---|---|
| `n` | Synthetic pupils in the cohort | 40000 | computational design choice (the zhongkao cohort is about 151,000; 40,000 is a scaled-down sample) |
| `seed` | Random seed of the cohort (population, teachers, noise and tutoring draws) | per-setting cohort seed | per-setting cohort seed from SeedSequence([1122026, i]); design choice |
| `TAL_WEALTH` | Correlation of latent talent with log wealth | swept U(0, 0.3) | assumption (range 0-0.3) |
| `SEG` | Correlation of a family's wealth with the wealth of its junior-school zone (residential sorting) | fixed 0.6 | assumption |
| `HOME` | Home-input contribution to initial skill, SD of skill per SD of log wealth | swept U(0, 0.3) | assumption; flagged as a key driver |
| `N_JUNIOR` | Number of junior schools (zones) | fixed 300 | stylised design choice |
| `JR_CLASSES` | Classes (teachers) per junior school; pupils assigned at random within school | fixed 6 | stylised design choice (balanced-class rule) |
| `TEACH_SD` | SD of junior-teacher effects (SD units of model skill) | swept U(0.15, 0.45) | literature range for teacher effects roughly 0.17-0.50 SD, narrowed to 0.15-0.45 (ASSUMPTIONS.md) |
| `TEACH_ZONE` | Junior teacher-quality gradient per SD of zone wealth | swept U(0, 0.25) | assumption |
| `ACAD` | Initial share of the cohort given a public academic-track place | swept U(0.45, 0.7) | informant estimate of about 50%, earlier reports of 60-70% (ASSUMPTIONS.md); range widened to 0.45-0.70 |
| `ELITE` | Share of the cohort in elite-school seats (top decile) | fixed 0.1 | assumption |
| `ZHIBIAO` | Share of elite seats allocated by school-based quota (zhibiao) to local-hukou pupils | swept U(0.3, 0.6) | 2026 rule: at least 50% (official); range 0.3-0.6 deliberately straddles it |
| `N_HS` | Number of public academic high schools (first round(N_HS*ELITE/ACAD) are elite) | fixed 60 | stylised design choice |
| `HS_CLASS` | Target high-school class size | fixed 50 | stylised design choice |
| `SCHOOL_VA` | School value added per regular high school; elite schools get twice this (SD) | swept U(0, 0.5) | literature 0-0.20 SD (Park et al. 2015; Dee and Lan 2015), widened to 0-0.5; assumption |
| `TOP_BAND` | Share of each high school in the top (key) class band | fixed 0.125 | assumption (1/8); structural |
| `TOP_TEACH` | Cumulative teacher premium of the top band (half applied at each of two stages) | swept U(0.1, 0.35) | Wu et al. 2019 magnet-class effect 0.435 SD with teacher share ~29/71; range is a sensitivity choice |
| `PEER` | Cumulative peer premium of the top band (half per stage) | swept U(0.1, 0.35) | Wu et al. 2019 (peer share of 0.435 SD); range is a sensitivity choice |
| `HS_TEACH_SD` | SD of senior-high class-teacher effects | = TEACH_SD | tied to TEACH_SD in every setting |
| `GROW` | Senior-high learning growth per unit of the growth base (talent, or the DYN_COMP blend of talent and skill at 15) | swept U(0.25, 0.75) in v4 (fixed 0.5 in v3) | assumption; swept from Revision 2.3 |
| `DECAY` | Fraction of the teacher and pre-gate-tutoring parts of the head start that fades by senior high | swept U(0, 0.9) | unmeasured; flagged as highly influential; assumption |
| `REBAND` | Senior-2 class reshuffle on a composite ranking (and fresh year-2 teacher table) on/off | fixed True | informant evidence that classes are reshuffled; structural switch |
| `NOISE` | SD of exam noise (zhongkao, interim, gaokao) | swept U(0.25, 0.5) | assumption (same magnitude reused) |
| `NONHUKOU` | Share of the cohort without Guangzhou hukou | swept U(0.1, 0.4) | author saw 10-20% non-locals in an elite school; range assumption |
| `NH_WEALTH` | Mean log-wealth shift of non-hukou families | swept U(-0.6, 0) | assumption |
| `MINBAN_PEN` | Junior-teacher-quality penalty for non-hukou pupils (minban / purchased places) | swept U(0, 0.3) | assumption |
| `QUOTA` | Maximum share of public academic seats (and of elite seats) open to non-hukou pupils | swept U(0.08, 0.2) | 2026 rules: 8-15% core districts, 8-18% outer, 8-20% from 2027 (official) |
| `PRIVATE_COST` | Annual private-school place cost in yuan | fixed 75000 | assumption |
| `AFFORD` | Share of family income a family will spend on a private place | fixed 0.4 | assumption |
| `MED_INCOME` | Median family income scale (yuan/yr); income = MED_INCOME*exp(0.7*logw) | fixed 200000 | assumption |
| `N_PRIV` | Number of private high-school groups | fixed 12 | stylised design choice |
| `ZB_FLOOR` | Minimum score for zhibiao eligibility, as top share of the cohort | swept U(0.2, 0.4) | 2026 rules require a floor; level is assumption |
| `PRE_SHARE` | Wealth-weighted share of families buying pre-gate tutoring with no restriction | swept U(0.2, 0.6) | informant evidence; CIEFR 2017 survey 36% |
| `BAN_RED` | Central effective reduction in pre-gate tutoring from the Double Reduction restriction | swept U(0, 0.6); contrast (a) uses 0 and 0.4 | sensitivity assumption; not identified by household data |
| `BAN_GRAD` | Wealth gradient in the effective reduction (>0: poorer families comply more) | swept U(0, 1) | assumption motivated by Liu et al. 2024, Liu and Bray 2025, Yang 2026; not estimated |
| `PRE_EFF` | Pre-gate tutoring gain per taker. Under TUT_STD=True, in SD of zhongkao score | swept U(0, 0.15) | Chinese tutoring estimates mostly small/null/negative; 0-0.15 SD is the literature-motivated range |
| `REBAND_PERF` | Weight on senior-1 performance (vs zhongkao rank) in senior-2 class assignment | swept U(0, 0.5) | informant evidence |
| `BOARD` | Boarding regime: True = term tutoring only at weekends; False triples term demand | fixed True (ignored when BOARD_LINK=True) | structural scenario switch; True for Guangzhou |
| `TERM_SHARE` | Term-time tutoring take-up scale among academic pupils when boarding | swept U(0.02, 0.15) | informant and author observation; uncertain |
| `HOL_SHARE` | Holiday tutoring take-up scale among academic pupils | swept U(0.05, 0.6) | Wei 2024 first-tier senior high 39.6% (pre-policy ceiling); range widened to 0.05-0.6 in v2 |
| `POST_EFF` | Gaokao gain per term or holiday tutoring episode. Under TUT_STD=True, in SD of gaokao score among academic pupils | swept U(0, 0.1) | literature mixed, near zero in meta-analysis; 0-0.1 SD |
| `FT_SHARE` | Share of cohort in full-time institution study (keeps school place) | swept U(0, 0.05) | practitioner estimate ~5% (denominator unconfirmed); assumption |
| `FT_COST` | Annual cost of full-time institution study (yuan) | fixed 140000 | assumption: 60-80k yuan/semester per informants |
| `FT_EFF` | Gaokao effect of full-time institution study (instead of in-school teacher/peer effects). Under TUT_STD=True, in SD of gk | swept U(-0.2, 0.3) | sign unknown; assumption |
| `INSURE` | Strength of "fear of falling": take-up rises with (family wealth rank - child skill rank) | swept U(0, 2) | assumption (informant mechanism) |
| `RHO_DEMAND` | Peer escalation: take-up rises with classmates' take-up | swept U(0, 1) | assumption |
| `ART_SHARE` | Share of cohort on the art-exam route (wealth-weighted, weaker academically) | swept U(0, 0.06) | informant evidence |
| `ART_BONUS` | SD by which (gaokao-score SD when ROUTE_STD=True: multiplied by sd_gk0, median 1.38 among accepted settings; raw SD when False) the art route lowers the gaokao score needed for the same university | swept U(0.3, 1.2) | informant description; assumed scale |
| `HK_SHARE` | Share of cohort sitting as Hong Kong/Macau/Taiwan residents (wealth top 30%) | swept U(0, 0.02) | informant evidence |
| `HK_BONUS` | SD advantage (gaokao-score SD when ROUTE_STD=True; multiplied by sd_gk0) of the Hong Kong/Macau/Taiwan joint-exam route | swept U(0.5, 1.5) | informant description; assumed scale |
| `ELITE_BUY` | Share of elite seats bought (Hong Kong-style regime lever) | fixed 0.0 | not used (0) in Guangzhou scenarios |
| `ZONE_ADMIT` | Weight of neighbourhood in elite admission ranking (Hong Kong-style lever) | fixed 0.0 | not used (0) |
| `CN_CORR` | Correlation of cognitive and non-cognitive skill | fixed 0.25 | assumption; inert because N_WEIGHT=0 |
| `N_WEALTH` | Correlation of non-cognitive skill with log wealth | fixed 0.15 | assumption; inert because N_WEIGHT=0 |
| `N_WEIGHT` | Senior-high learning gain per SD of non-cognitive skill | fixed 0.0 | 0 = extension switched off |
| `SCHOOLS` | Real school-structure dict (plans, beds, cutoffs); None = stylised 60 + 12 schools | fixed None | None in v3 design (stylised schools) |
| `COHORT` | Zhongkao candidates 2026 (rescales real plans) | fixed 151000 | official figure; used only if SCHOOLS is set |
| `ACAD_PLAN` | Reported academic-track places | fixed 101720 | official figure; used only if SCHOOLS is set |
| `BLOCK_ABOVE` | Wealth quantile above which families buy no tutoring (policy counterfactual) | fixed None | None: not used |
| `EFF_SLOPE` | Tutoring-effect multiplier 1 + EFF_SLOPE*(2*wealth rank - 1); >0 favours the rich (intensive margin) | 0 in the fit; 0, 0.5, 0.75 in contrast (c) | 0 in the fit; 0.5 and 0.75 in contrasts. 0.5 gives 3:1 effect ratio, close to Wei 2026 spending gap of 3.2x |
| `BAN_TARGET` | Alternative way to set the restriction by a target cut in take-up | fixed None | None: not used |
| `POST_RED_TERM` | Proportional cut in term-time take-up | fixed 0.0 | 0: not used |
| `POST_RED_HOL` | Proportional cut in holiday take-up | fixed 0.0 | 0: not used |
| `BED_SCALE` | Multiplier on school boarding rates (only with SCHOOLS) | fixed 1.0 | 1: not used |
| `PRIV_FILL` | Share of private places filled (only with SCHOOLS) | fixed 0.8 | 2025 completion reported 60.4%; 0.8 assumed; not used |
| `HOME_HS` | Share of the faded home advantage restored by continuing family input in senior high (day pupils) | swept U(0, 1) | assumption; Revision 1.6 extension |
| `BOARD_HOME` | Boarders' continuing home input as a fraction of day pupils' | swept U(0, 0.5) | assumption |
| `BOARD_SHARE` | Share of academic pupils boarding | fixed 0.846 | 2026 public inventory beds / plan = 0.846 (official) |
| `DECAY_HOME` | Fade of the home part of the head start; set to DECAY * HOME_FADE_RATIO | = DECAY * HOME_FADE_RATIO | derived; Revision 1.7 extension (None = DECAY) |
| `NH_TALENT` | Whether non-local families' lower wealth also lowers their children's talent | False (fixed) | False in v2/v3 design: assumption |
| `TUT_TAL_SLOPE` | Tutoring-effect multiplier 1 + slope*(2*talent rank - 1); >0 favours abler pupils (complementarity) | swept U(0, 1) | assumption |
| `TUT_STD` | Tutoring effects in SD of the exam score (zk pre-gate; gk among academic pupils post-gate) | True (fixed) | Revision 2.2 unit fix; True in v3 |
| `REASSIGN_CLASS` | Recompute senior-2 bands/classes (None = follow REBAND) | fixed None (follows REBAND=True); contrast (b) sets explicitly | Revision 1.5 switch; contrast (b) sets True/False |
| `TEACHER_PERSIST` | Reuse the year-1 teacher table in year 2 (None = not REBAND) | fixed None (follows REBAND=True); contrast (b) sets explicitly | Revision 1.5 switch; contrast (b) uses False in both arms |
| `BOARD_LINK` | True (with SCHOOLS None): post-gate term-tutoring demand uses the per-pupil boarder flag `boarder_hs` (drawn from BOARD_SHARE on its own random stream, for every pupil): TERM_SHARE x1 for boarders, x3 for day pupils, instead of the global BOARD switch | True in v4 (default False) | Revision 2.3 fix; structural |
| `ROUTE_STD` | ART_BONUS and HK_BONUS are multiplied by `sd_gk0`, the gaokao-score SD used for post-gate tutoring, so they are in gaokao-SD units | True in v4 (default False; intended with TUT_STD=True) | Revision 2.3 fix |
| `DYN_COMP` | Dynamic complementarity / self-productivity (Cunha and Heckman): senior-high growth = GROW*((1-w)*tal + w*z15), z15 = skill at 15 (`skill15`, before exam noise) standardized to the mean and SD of tal in the cohort. w = 0 is the old talent-only growth | swept U(0, 1) in v4 (default 0) | assumption; Revision 2.3 extension |
| `HOME_FADE_RATIO` (design variable, not a run() input) | Ratio of home fade to DECAY: DECAY_HOME = DECAY * HOME_FADE_RATIO | swept U(0, 1) | assumption (Revision 1.7) |
