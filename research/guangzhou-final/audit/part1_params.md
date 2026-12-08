# Part 1 — parameters: `gz_v5.py` vs paper Appendix A (audit only; no fixes)

- Baseline `gz_v5.py` at the paper's declared commit has **89 P inputs**; Appendix A1–A7 has **64 input rows** (A1 9, A2 16, A3 11, A4 9, A5 9, A6 3, A7 7; A1–A6 alone = the 57 the task prompt cites), naming 72 distinct inputs — **68/89 code inputs are documented**.
- No NAME typo among documented inputs, **no RANGE mismatch**, and only one under-cited Line cell (NOISE omits line 345): all 32 base ranges and every 2.5/2.6 override (HOL_SHARE 0.05–0.6, MED_INCOME 163,000, KG_ACC_SHARE 0.10, INC_SIGMA 0.48–0.58, PRE_SLOPE 0.2–1.0, …) match — the draft `ranges_effective_draft.json` keeps a stale HOL_SHARE base [0.2,0.6] but its override row is correct.
- Four inputs **active in the main design are absent** (TUT_STD, BOARD_LINK, ROUTE_STD = True in `FIX4`; N_PRIV = 12); the header claims (15bb774 / 365 lines / run() at 102) are all **TRUE**, but A7's three stress switches exist only at tip e267324 (380 lines, run() at 109) — Appendix A line numbers apply only to 15bb774.

## (A) Coverage matrix — 89 inputs (15bb774) × Appendix A (64 rows: A1–A6 = 57, A7 = 7; code default line = `P` definition line at 15bb774, verified against `code_params.tsv`; classes: 68 documented · 1 documented-under-different-name · 4 absent-active · 13 absent-inert · 2 derived · 1 internal = 89)

| code name | code default line | Appendix A row (or NONE) | classification |
|---|---|---|---|
| ACAD | 15 | A3: ACAD | documented |
| ACAD_PLAN | 54 | NONE | absent-inert |
| AFFORD | 23 | A3: AFFORD | documented |
| ART_BONUS | 41 | A6: ART_SHARE, ART_BONUS | documented |
| ART_SHARE | 40 | A6: ART_SHARE, ART_BONUS | documented |
| BAN_GRAD | 28 | A2: BAN_GRAD | documented |
| BAN_RED | 27 | A2: BAN_RED | documented |
| BAN_TARGET | 58 | NONE | absent-inert |
| BED_SCALE | 61 | NONE | absent-inert |
| BLOCK_ABOVE | 56 | A7: BLOCK_ABOVE, ELITE_BUY, ZONE_ADMIT | documented |
| BOARD | 31 | NONE | absent-inert |
| BOARD_HOME | 65 | A4: BOARD_HOME | documented |
| BOARD_LAG | 87 | A7: BOARD_LAG | documented |
| BOARD_LINK | 76 | NONE | absent-active |
| BOARD_SHARE | 66 | A4: BOARD_SHARE | documented |
| BOARD_TAL | 81 | NONE | absent-inert |
| CN_CORR | 48 | NONE | absent-inert |
| COHORT | 53 | NONE | absent-inert |
| COMP_INV | 82 | A7: COMP_INV | documented |
| DECAY | 17 | A4: DECAY | documented |
| DECAY_HOME | 68 | A4: HOME_FADE_RATIO (paper name; no code symbol) | documented-under-different-name |
| DYN_COMP | 78 | A4: DYN_COMP | documented |
| EFF_SLOPE | 57 | A2: EFF_SLOPE | documented |
| ELITE | 15 | A3: ELITE | documented |
| ELITE_BUY | 45 | A7: BLOCK_ABOVE, ELITE_BUY, ZONE_ADMIT | documented |
| FT_COST | 36 | A5: FT_COST | documented |
| FT_EFF | 37 | A5: FT_EFF | documented |
| FT_SHARE | 35 | A5: FT_SHARE | documented |
| GROW | 17 | A4: GROW | documented |
| HK_BONUS | 43 | A6: HK_SHARE, HK_BONUS | documented |
| HK_SHARE | 42 | A6: HK_SHARE, HK_BONUS | documented |
| HOL_SHARE | 33 | A5: HOL_SHARE | documented |
| HOME | 13 | A2: HOME | documented |
| HOME_HS | 64 | A4: HOME_HS | documented |
| HS_CLASS | 15 | A3: N_HS, HS_CLASS | documented |
| HS_TEACH_SD | 16 | A4: HS_TEACH_SD | documented |
| INC_SIGMA | 90 | A1: INC_SIGMA | documented |
| INSURE | 38 | A5: INSURE | documented |
| JR_CLASSES | 14 | A1: N_JUNIOR, JR_CLASSES | documented |
| KG_ACC_GAP | 97 | A2: KG_ACC_GAP | documented |
| KG_ACC_SHARE | 96 | A2: KG_ACC_SHARE | documented |
| KG_EFF | 94 | A2: KG_EFF | documented |
| KG_SHARE | 92 | A2: KG_SHARE | documented |
| MED_INCOME | 23 | A1: MED_INCOME | documented |
| MINBAN_PEN | 21 | A2: MINBAN_PEN | documented |
| NH_TALENT | 69 | A1: NH_TALENT | documented |
| NH_WEALTH | 20 | A1: NH_WEALTH | documented |
| NOISE | 17 | A2: NOISE | documented |
| NONHUKOU | 19 | A1: NONHUKOU | documented |
| N_HS | 15 | A3: N_HS, HS_CLASS | documented |
| N_JUNIOR | 14 | A1: N_JUNIOR, JR_CLASSES | documented |
| N_PRIV | 24 | NONE | absent-active |
| N_WEALTH | 49 | NONE | absent-inert |
| N_WEIGHT | 50 | A4: N_WEIGHT | documented |
| PEER | 16 | A3: TOP_TEACH, PEER | documented |
| POST_EFF | 34 | A5: POST_EFF | documented |
| POST_RED_HOL | 60 | NONE | absent-inert |
| POST_RED_TERM | 59 | NONE | absent-inert |
| PRE_EFF | 29 | A2: PRE_EFF | documented |
| PRE_SHARE | 26 | A2: PRE_SHARE | documented |
| PRE_SLOPE | 98 | A2: PRE_SLOPE | documented |
| PRIVATE_COST | 23 | A3: PRIVATE_COST | documented |
| PRIV_FILL | 62 | NONE | absent-inert |
| QF_BASIS | 86 | A7: QF_CUT, QF_BASIS | documented |
| QF_CUT | 85 | A7: QF_CUT, QF_BASIS | documented |
| QUOTA | 22 | A3: QUOTA | documented |
| REASSIGN_CLASS | 74 | NONE | derived |
| REBAND | 17 | A5: REBAND, REBAND_PERF | documented |
| REBAND_PERF | 30 | A5: REBAND, REBAND_PERF | documented |
| RHO_DEMAND | 39 | A5: RHO_DEMAND | documented |
| ROUTE_STD | 77 | NONE | absent-active |
| SCHOOLS | 52 | NONE | absent-inert |
| SCHOOL_VA | 16 | A3: SCHOOL_VA | documented |
| SEG | 13 | A1: SEG | documented |
| TAL_WEALTH | 13 | A1: TAL_WEALTH | documented |
| TEACHER_PERSIST | 74 | NONE | derived |
| TEACH_SD | 14 | A2: TEACH_SD | documented |
| TEACH_ZONE | 14 | A2: TEACH_ZONE | documented |
| TERM_SHARE | 32 | A5: TERM_SHARE | documented |
| TOP_BAND | 16 | A3: TOP_BAND | documented |
| TOP_TEACH | 16 | A3: TOP_TEACH, PEER | documented |
| TUT_FLOOR | 80 | NONE | absent-inert |
| TUT_STD | 72 | NONE | absent-active |
| TUT_TAL_SLOPE | 70 | A2: TUT_TAL_SLOPE | documented |
| ZB_FLOOR | 24 | A3: ZB_FLOOR | documented |
| ZHIBIAO | 15 | A3: ZHIBIAO | documented |
| ZONE_ADMIT | 46 | A7: BLOCK_ABOVE, ELITE_BUY, ZONE_ADMIT | documented |
| n | 13 | A1: n | documented |
| seed | 13 | NONE | internal |

Tip-only inputs (not in the 89; absent at 15bb774, present at e267324):

| tip-only name | tip P line | tip default | A7 row | tip read lines |
|---|---|---|---|---|
| BOARD_FADE | 100 | False | A7 | 273 |
| COMP_EFF | 102 | 0.0 | A7 | 358 |
| BOARD_PEER | 104 | 0.0 | A7 | 263–264, 293–294 |

## (B) Mismatches (no RANGE mismatch: see B2)

| # | Appendix A section+row (quote Input cell) | paper says (quote Value and Line cells) | code reality (file:line + snippet) | type | severity | note |
|---|---|---|---|---|---|---|
| 1 | no row — intro (paper_plain.txt:368–369) claims "Appendix A. Every input to the model" / "Each row corresponds to one input to run()" | not mentioned; A7 "Switches off in the main results" (paper_plain.txt:439) does not list it | `fit_reality_v4.py:21 FIX4 = dict(TUT_STD=True, ...)`; `gz_v5.py:72 TUT_STD=False`; acts at `gz_v5.py:153 s_pre = sd_zk0 if p['TUT_STD'] else 1.0` and `:340 s_post = sd_gk0 if p['TUT_STD'] else 1.0` | COVERAGE | HIGH | ON in every main-design/final setting (`final_common.main_setting` = `v4.setting` + `arms26(...)['rev26']`); it rescales PRE_EFF/POST_EFF/FT_EFF into score-SD units, i.e. it sets the units of A2/A5 effect ranges, yet the switch itself is undocumented |
| 2 | no row (same intro claim) | not mentioned; A7 does not list it | `fit_reality_v4.py:21 ... BOARD_LINK=True ...`; `gz_v5.py:76 BOARD_LINK=False`; acts at `gz_v5.py:287 if S is None and p['BOARD_LINK']:` / `:288 term_share = p['TERM_SHARE'] * np.where(boarder_hs, 1, 3)` | COVERAGE | HIGH | ON in every main-design setting; replaces the BOARD branch (`:290`) with the per-pupil boarder flag, giving day pupils (~15.4%) ×3 term-tutoring demand — bears on the senior-high participation target |
| 3 | no row (same intro claim) | not mentioned; A7 does not list it | `fit_reality_v4.py:21 ... ROUTE_STD=True ...`; `gz_v5.py:77 ROUTE_STD=False`; acts at `:357 s_route = sd_gk0 if p['ROUTE_STD'] else 1.0` and `:358 gk_eff = gk + p['ART_BONUS'] * s_route * art + p['HK_BONUS'] * s_route * hkr` | COVERAGE | HIGH | ON in every main-design setting; A6's "0.3–1.2 SD"/"0.5–1.5 SD" route bonuses are multiplied by sd_gk0, and the switch is undocumented |
| 4 | no row — A3 has only "N_HS, HS_CLASS" (60 public schools; 50) | — | `gz_v5.py:24 N_PRIV=12` (not in ranges.json); `:211 n_priv = p['N_PRIV']`; `:214 if private.any(): assign(private, H, H + n_priv)` | COVERAGE | MED | main design is the stylised 60 public + **12 private** senior highs; N_PRIV is fixed, not drawn, and sets the private-school block used for bands/teacher draws/peer groups; A3 documents only the public count |
| 5 | A4 (paper_plain.txt:412) "HOME_FADE_RATIO" | Value "0–1", Line "148" | no `HOME_FADE_RATIO` in `P` (89 keys); `gz_v5.py:148 dh = p['DECAY'] if p['DECAY_HOME'] is None else p['DECAY_HOME']`; the 0–1 draw is `fit_reality_v2.py:30 NEW2 = {'HOME_FADE_RATIO': (0.0, 1.0), ...}` and `:43–44 'DECAY_HOME': p['DECAY'] * r['HOME_FADE_RATIO']` | NAME | MED | paper-only name: not an input to `run()`; Line 148 acts on DECAY_HOME, not on any HOME_FADE_RATIO symbol; the quantity is a design draw converted to DECAY_HOME outside gz_v5.py |
| 6 | A7 (paper_plain.txt:439) "BOARD_FADE" / "BOARD_PEER" / "COMP_EFF" | Status "Stress test (Section 6.5)"; BOARD_FADE "On/off", BOARD_PEER "0.5, 1.0", COMP_EFF "0.05–0.5"; A7 has no Line column | absent at 15bb774 (`P` ends at line 99, file 365 lines); present at tip e267324: `P` lines 100/102/104 (False/0.0/0.0), used at tip 263–264, 273, 293–294, 358 | COVERAGE | MED | A7's three "later switches" cannot be run at the declared commit; paper_plain.txt:369 acknowledges they "shift subsequent lines", but the appendix names inputs absent from 15bb774 (no Line cells exist to break, A7 has none) |
| 7 | A2 (paper_plain.txt:381) "NOISE" | Value "0.25–0.5 SD", Line "152, 162, 268, 338" | `gz_v5.py:345 gk = skill18 + p['NOISE'] * eps_gk` is a 5th read line and is not cited (other reads 152, 162, 268, 338 are) | LINE | LOW | only under-cited read line among all 68 documented inputs (checked every Line cell against `code_params.tsv` read lines at 15bb774) |
| 8 | A7 title "Switches off in the main results": no rows for BAN_TARGET, POST_RED_TERM, POST_RED_HOL, TUT_FLOOR, BOARD_TAL | — | `gz_v5.py:58 BAN_TARGET=None`; `:59 POST_RED_TERM=0.0`; `:60 POST_RED_HOL=0.0`; `:80 TUT_FLOOR=None`; `:81 BOARD_TAL=0.0` (branches at `:131`, `:146`, `:266`, `:310`, `:312`) | COVERAGE | LOW | all off/None in the main design, so no reported-result effect; A7 lists 10 other names but is incomplete under the intro's "Every input" |
| 9 | A3 (paper_plain.txt:399) "216-campus check uses real plans" (Source/Status cells) — no rows for SCHOOLS, COHORT, ACAD_PLAN, PRIV_FILL, BED_SCALE | — | `gz_v5.py:52 SCHOOLS=None`; `:53 COHORT=151_000`; `:54 ACAD_PLAN=101_720`; `:61 BED_SCALE=1.0`; `:62 PRIV_FILL=0.8`; all read only inside `if S is not None:` (`:172`–`:226`); 216-campus check: `final_campus.py:13,21` imports `legacy_rerun.SCHOOLS, N_FULL` | COVERAGE | LOW | inert in the 20,480-setting design (SCHOOLS=None) but active in the real-plan check whose counts (101,720 seats; 151,000) appear in A3's Source reports; none of the five is an Appendix A row |
| 10 | no row | — | `gz_v5.py:31 BOARD=True`; its branch `:290 term_share = p['TERM_SHARE'] * (1 if p['BOARD'] else 3)` is unreachable in the main design because BOARD_LINK=True takes `:287` | COVERAGE | LOW | switch value is irrelevant in the main design; it is dead while the (undocumented) BOARD_LINK switch is ON |
| 11 | no rows for CN_CORR, N_WEALTH (A4 documents only "N_WEIGHT" 0 (0–0.2 extension)) | — | `gz_v5.py:48 CN_CORR=0.25`; `:49 N_WEALTH=0.15`; used at `:119`/`:122` to build ncog; ncog enters skill16 only as `:265 ... + p['N_WEIGHT'] * ncog` with N_WEIGHT=0.0 fixed in the main design | COVERAGE | LOW | inert in the main design; the two correlation inputs of the documented non-cognitive extension are unlisted |
| 12 | no rows (A5 documents only REBAND) | A5 (paper_plain.txt:423) "REBAND, REBAND_PERF" = "On; 0–0.5" | `gz_v5.py:74 REASSIGN_CLASS=None, TEACHER_PERSIST=None`; `:269 reassign_class = p['REBAND'] if p['REASSIGN_CLASS'] is None else p['REASSIGN_CLASS']`; `:270 persist_teacher = (not p['REBAND']) if p['TEACHER_PERSIST'] is None else ...` | COVERAGE (derived) | LOW | effective values Reassign=True, Persist=False follow REBAND=On; the two derived switches are never named in Appendix A |
| 13 | no row | — | `gz_v5.py:13 seed=0`; design supplies the cohort seed: `fit_reality_v2.py:36 design, cohort = np.random.SeedSequence([SEED, i]).spawn(2)` | COVERAGE (internal) | LOW | RNG seed needed for paired arms; not a behavioural input |
| 14 | A6 (paper_plain.txt:434) "Selective places" | Plain meaning "Fairness-test target", Value "Top 10% of cohort", Line "360", Status "Design" | no P key; hard-coded at `gz_v5.py:360 uni = gk_acad >= np.sort(gk_acad)[::-1][int(.10 * n) - 1]` | CONTRACT | LOW | row is a target, not an input to `run()`; the intro's "Each row corresponds to one input to run()" fails here (Status "Design" partly flags it) |

## (B2) Range and fixed-value verification against the main design (all match; no RANGE mismatch)

| # | Appendix A input(s) | paper Value | effective main-design value / range (source:line) | verdict |
|---|---|---|---|---|
| R1 | 32 base ranges (A1–A6) | as tabulated | `ranges.json` (32 keys) loaded by `sweep.py:11`, re-exported `fit_reality_v2.py:29` | match 32/32 |
| R2 | HOL_SHARE | 0.05–0.60 | `fit_reality_v2.py:29 RANGES = {**sweep.RANGES, 'HOL_SHARE': [0.05, 0.6]}` (ranges.json base 0.2–0.6 is superseded) | match; draft JSON keeps stale base 0.2–0.6, its override row is correct |
| R3 | HOME_HS; BOARD_HOME | 0–1; 0–0.5 | `sweep_home.py:15 NEW = {'HOME_HS': (0.0, 1.0), 'BOARD_HOME': (0.0, 0.5)}` | match |
| R4 | HOME_FADE_RATIO; TUT_TAL_SLOPE | 0–1; 0–1 | `fit_reality_v2.py:30 NEW2` (both U(0,1)) | match |
| R5 | GROW; DYN_COMP | 0.25–0.75; 0–1 | `fit_reality_v4.py:20 NEW4 = {'GROW': (0.25, 0.75), 'DYN_COMP': (0.0, 1.0)}` | match |
| R6 | INC_SIGMA; KG_EFF; KG_ACC_GAP | 0.48–0.58; 0–0.10; 0–0.05 | `rev25_common.py:14–18 SPEC27`, drawn `:25–26` | match |
| R7 | PRE_SLOPE | 0.2–1.0 | `rev26_common.py:17 PRE_SLOPE_RANGE = (0.2, 1.0)`, drawn `:24–26`, arm `:29–31` | match |
| R8 | MED_INCOME | ¥163,000 | `rev25_common.py:19 MED_INCOME_25 = 163_000`, applied `:30` in `rev25` arm (P default 200,000) | match |
| R9 | KG_ACC_SHARE | 0.10 | `rev25_common.py:20 KG_ACC_SHARE_25 = 0.10`, applied `:32` (P default 0.0) | match |
| R10 | NH_TALENT | No | `fit_reality_v2.py:43 'NH_TALENT': False` (P default True) | match |
| R11 | HS_TEACH_SD | = TEACH_SD | `fit_reality_v2.py:39 p['HS_TEACH_SD'] = p['TEACH_SD']`; also `sweep.py:100` (P default 0.20) | match |
| R12 | n | 40,000 (151,000 in checks) | `sweep.py:12 N, DRAWS, SEED = 40000, 1024, 27112026`; `common.py:14 N_PUPILS = 40000`; checks `final_repeats.py:41` (151_000), `legacy_rerun.py:37 N, N_FULL = 40_000, 151_000` | match; the design's 20,480 draws / SEED 1122026 come from `fit_reality_v2.py:28 SEED, DRAWS = 1122026, 20480` (sweep.py's 1024/27112026 is superseded by the fit script) |
| R13 | N_WEIGHT | 0 (0–0.2 extension) | P default 0.0 (`gz_v5.py:50`); extension draw `full/common.py:27 rng24.uniform(0, .2)` | match (main design 0) |
| R14 | QF_CUT; BOARD_LAG | 0–0.4; 0–0.15 | `spec/spec_common.py:14 SPEC26 = {'QF_CUT': (0.0, 0.4), 'BOARD_LAG': (0.0, 0.15)}` | match |
| R15 | COMP_INV | "As drawn" | `full/common.py:16 NEW25 = {..., 'COMP_INV': (0.0, 0.25)}` | "As drawn" true; range 0–0.25 |
| R16 | BOARD_FADE; BOARD_PEER; COMP_EFF | On/off; 0.5, 1.0; 0.05–0.5 | `rev27_test.py:12–19 ARMS` (False/0.0/0.0 baseline) | match at tip only (see (B) #6) |
| R17 | BLOCK_ABOVE, ELITE_BUY, ZONE_ADMIT | Off | `gz_v5.py:56 None`; `:45 0.0`; `:46 0.0` | match |
| R18 | EFF_SLOPE | 0 (0.5, 0.75 in checks) | P default 0.0 (`gz_v5.py:57`); check arms `final_common.py:53 'eff50': {'EFF_SLOPE': 0.5}, 'eff75': {'EFF_SLOPE': 0.75}` | match |
| R19 | fixed design values: SEG 0.6, ELITE 0.10, KG_SHARE 0.0874, BOARD_SHARE 0.846, AFFORD 0.40, PRIVATE_COST 75,000, FT_COST 140,000, N_HS 60, HS_CLASS 50, TOP_BAND 1/8, N_JUNIOR 300, JR_CLASSES 6 | as tabulated | all are P defaults (`gz_v5.py:13–66`) and none appears in `ranges.json` | match |

## (C) Appendix A header verification (paper_plain.txt:369) and tip differences

| # | paper claim (quote) | verification (git, read-only) | verdict |
|---|---|---|---|
| 1 | "commit 15bb774" | `git log --oneline -1 15bb774` → `15bb774 Revision 2.6: PRE_SLOPE switch, fourth fit target (CIEFR 2025 tutoring by income), full sweep, paper switched to 2.6`; `git merge-base --is-ancestor 15bb774 e267324` → true; `git show 15bb774:research/guangzhou-revision-1.6-home-input/gz_v5.py \| diff - gz_v5_15bb774.py` → no output (byte-identical) | TRUE |
| 2 | "365 lines" | `git show 15bb774:research/guangzhou-revision-1.6-home-input/gz_v5.py \| wc -l` → `365` | TRUE |
| 3 | "run() starts at line 102" | `git show 15bb774:...gz_v5.py \| grep -n '^def run'` → `102:def run(**kw):` | TRUE |

| tip e267324 vs 15bb774 | value |
|---|---|
| `gz_v5.py` length / `run()` line | 380 lines (vs 365) / line 109 (vs 102) |
| `P` keys | 92 (89 + BOARD_FADE, COMP_EFF, BOARD_PEER; tip lines 100/102/104, all off) |
| 15bb774 line → tip line | +7 for lines 100–255; +9 for 256–263; +11 for 264–281; +13 for 282–343; +15 for 344–365 (e.g. n 103→110, DECAY 148→155, BOARD_SHARE 255→262, REBAND 269→280, TERM_SHARE 288→301, NOISE 338→351, POST_EFF 341→354, FT_EFF 344→359) |
| consequence | every Appendix A Line cell (A1–A6) is a 15bb774 line and **does not apply to tip**; A7's three stress switches exist only at tip (see (B) #6) |
