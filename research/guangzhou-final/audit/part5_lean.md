# Part 5 — Lean parameter-spec cross-check (independent)

**Command:** `/Users/treymenefee/.elan/bin/lean /Users/treymenefee/gz_audit_2026-12-04/ParamSpec.lean` → **exit 0** (Lean 4.36.0, core only, no Mathlib import). Lean results: paper 77 rows (72 inputs A1–A7 + 5 targets A6/A8), code 93 params (89 baseline P + 3 tip-only + 1 sweep-side), code-only 21, paper-only 0, range disagreements 1, switches not off 3, non-numeric paper cells 6, A7 rows missing at the declared baseline 3.
Independent cross-check: the paper side is parsed only from `appendix_a_tables.md`; the code side only from `gz_v5_15bb774.py`/`gz_v5_tip.py` P defaults, `code_params.tsv` read lines and `ranges_effective_draft.json` (base verified identical to repo `ranges.json`; overrides verified at fit_reality_v2.py:29-44, fit_reality_v4.py:20-29, sweep_home.py:15, rev25_common.py:19-20, rev26_common.py:17, rev27_test.py:13-19, revision-2.4/spec/spec_common.py:14); `ParamSpec` = name, section, paperLo/Hi, codeLo/Hi, paperLine, codeLine, isSwitch, note (non-numeric cells kept verbatim in `note`, no numbers invented); part 1's table was not consulted (absent at write time).

```$ /Users/treymenefee/.elan/bin/lean /Users/treymenefee/gz_audit_2026-12-04/ParamSpec.lean
exit 0
== ParamSpec audit (paper Appendix A vs gz_v5.py / main-design settings)
paper rows: 77 (72 inputs, 5 targets)
code params: 93
switches in code params: 17

== (i) code params with no Appendix A row: 21
seed | paper=none | code=[0.000000,0.000000] | line=-/106 | fixed value (not drawn in main design)
N_PRIV | paper=none | code=[12.000000,12.000000] | line=-/211 | fixed value (not drawn in main design)
BOARD | paper=none | code=[1.000000,1.000000] | line=-/290 | SWITCH | P default switch value; paper A4 documents BOARD_SHARE but no BOARD switch row
CN_CORR | paper=none | code=[0.250000,0.250000] | line=-/119 | fixed value (not drawn in main design)
N_WEALTH | paper=none | code=[0.150000,0.150000] | line=-/119 | fixed value (not drawn in main design)
SCHOOLS | paper=none | code=[0.000000,0.000000] | line=-/171 | SWITCH | P default switch value
COHORT | paper=none | code=[151000.000000,151000.000000] | line=-/174 | fixed value (not drawn in main design)
ACAD_PLAN | paper=none | code=[101720.000000,101720.000000] | line=-/174 | fixed value (not drawn in main design)
BAN_TARGET | paper=none | code=[0.000000,0.000000] | line=-/131 | SWITCH | P default switch value
POST_RED_TERM | paper=none | code=[0.000000,0.000000] | line=-/310 | fixed value (not drawn in main design)
POST_RED_HOL | paper=none | code=[0.000000,0.000000] | line=-/312 | fixed value (not drawn in main design)
BED_SCALE | paper=none | code=[1.000000,1.000000] | line=-/226 | fixed value (not drawn in main design)
PRIV_FILL | paper=none | code=[0.800000,0.800000] | line=-/180 | fixed value (not drawn in main design)
DECAY_HOME | paper=none | code=[0.000000,0.000000] | line=-/148 | SWITCH | P default switch value
TUT_STD | paper=none | code=[0.000000,0.000000] | line=-/153 | SWITCH | P default switch value; default off; fit_reality_v4.py:21 FIX4 sets it True in the main design
REASSIGN_CLASS | paper=none | code=[0.000000,0.000000] | line=-/269 | SWITCH | P default switch value
TEACHER_PERSIST | paper=none | code=[0.000000,0.000000] | line=-/270 | SWITCH | P default switch value
BOARD_LINK | paper=none | code=[0.000000,0.000000] | line=-/287 | SWITCH | P default switch value; default off; fit_reality_v4.py:21 FIX4 sets it True in the main design
ROUTE_STD | paper=none | code=[0.000000,0.000000] | line=-/357 | SWITCH | P default switch value; default off; fit_reality_v4.py:21 FIX4 sets it True in the main design
TUT_FLOOR | paper=none | code=[0.000000,0.000000] | line=-/146 | SWITCH | P default switch value
BOARD_TAL | paper=none | code=[0.000000,0.000000] | line=-/266 | fixed value (not drawn in main design)

== (ii) paper inputs with no code param: 0


== (iii) range disagreements: 1
NH_TALENT | paper=[0.000000,0.000000] | code=[1.000000,1.000000]

== (iv) code switches whose default is not off/neutral: 3
REBAND | paper=[1.000000,1.000000] | code=[1.000000,1.000000] | line=-/269 | SWITCH | P default switch value; paper A5 says On
BOARD | paper=none | code=[1.000000,1.000000] | line=-/290 | SWITCH | P default switch value; paper A4 documents BOARD_SHARE but no BOARD switch row
NH_TALENT | paper=[0.000000,0.000000] | code=[1.000000,1.000000] | line=-/114 | SWITCH | P default switch value; paper A1 says No; fit_reality_v2.py:43 forces NH_TALENT=False in the main design

== (v) paper cells not encoded as a numeric range: 6
ZB_FLOOR | paper=none | code=[0.200000,0.400000] | line=189/- | Top 20-40%
HS_TEACH_SD | paper=none | code=[0.150000,0.450000] | line=243/- | = TEACH_SD
QF_BASIS | paper=none | code=none | line=-/- | by wealth or ability
COMP_INV | paper=none | code=[0.000000,0.250000] | line=-/- | As drawn
BOARD_FADE | paper=none | code=[0.000000,0.000000] | line=-/- | SWITCH | On/off
BOARD_PEER | paper=none | code=[0.000000,1.000000] | line=-/- | 0.5, 1.0

== (vi) A7 rows present only at tip e267324 (absent at baseline 15bb774): 3
BOARD_FADE | paper=none | code=[0.000000,0.000000] | line=-/- | SWITCH | On/off
BOARD_PEER | paper=none | code=[0.000000,1.000000] | line=-/- | 0.5, 1.0
COMP_EFF | paper=[0.050000,0.500000] | code=[0.050000,0.500000] | line=-/- | 

```

| name | paper value/range (Appendix A, Line) | code value/range (P default → effective main design) | mismatch type | severity | note | agrees with part1? |
|---|---|---|---|---|---|---|
| NH_TALENT | No (A1 L114) | P default `True` (read L114) → forced `False` (fit_reality_v2.py:43) | SWITCH-DEFAULT / range [0,0] vs [1,1] (Lean iii, iv) | HIGH | P default means ability uses the non-local wealth shift, contradicting "No"; main design is off, so headline results unaffected — any run using P defaults is on | n/a (part1 absent) |
| BOARD | — (A4 documents only BOARD_SHARE=0.846, L255) | P default `True` (read L290) | SWITCH-ON, not an Appendix A row (Lean i, iv) | MED | boarding is on in every run; Appendix A has no BOARD switch row | n/a (part1 absent) |
| TUT_STD | — (no row) | P default `False` (read L153); FIX4 sets `True` (fit_reality_v4.py:21) | CODE-ONLY + switch on in main design (Lean i) | MED | default is off (paper claim ok) but the main design runs it on; no Appendix A row | n/a (part1 absent) |
| BOARD_LINK | — (no row) | P default `False` (read L287); FIX4 sets `True` (fit_reality_v4.py:21) | CODE-ONLY + switch on in main design (Lean i) | MED | same as TUT_STD: default off, main design on, undocumented in A | n/a (part1 absent) |
| ROUTE_STD | — (no row) | P default `False` (read L357); FIX4 sets `True` (fit_reality_v4.py:21) | CODE-ONLY + switch on in main design (Lean i) | MED | same as TUT_STD: default off, main design on, undocumented in A | n/a (part1 absent) |
| REBAND | On (A5 L269) | P default `True` (read L269) | switch on = paper says On (Lean iv) | INFO | consistent with Appendix A, so not a defect; listed because check (iv) flags any on-switch | n/a (part1 absent) |
| n | 40,000 (151,000 in checks) (A1 L103) | P default 60,000 (read L103); main design 40,000 (sweep chain) | DEFAULT-STALE, effective matches | MED | effective 40,000 matches paper; the P default is a different cohort | n/a (part1 absent) |
| MED_INCOME | ¥163,000/yr (A1 L112) | P default 200,000 (read L112) → effective 163,000 (rev25_common.py:19) | DEFAULT-STALE, effective matches | MED | effective matches paper; P default is the pre-2.5 value | n/a (part1 absent) |
| INC_SIGMA | 0.48–0.58 (A1 L112) | P default 0.7 (read L112) → effective [0.48,0.58] (rev25_common.py:14 SPEC27) | DEFAULT-STALE, effective matches | MED | effective range matches paper; P default 0.7 is the 2.4 value | n/a (part1 absent) |
| KG_ACC_SHARE | 0.10 (A2 L158) | P default 0.0 (read L158) → effective 0.10 (rev25_common.py:20) | DEFAULT-STALE, effective matches | MED | effective matches paper; P default 0.0 is the inert 2.4 value | n/a (part1 absent) |
| HOL_SHARE | 0.05–0.60 (A5 L297) | `ranges.json` [0.20,0.60]; effective [0.05,0.60] only via fit_reality_v2.py:29 | BASE-RANGE-STALE | MED | the published range set `ranges.json` does not carry the paper's lower bound; the v2 override does | n/a (part1 absent) |
| HOME_FADE_RATIO | 0–1 (A4 L148) | not a gz_v5 P key; drawn U(0,1) in fit_reality_v2.py:30, enters as `DECAY_HOME = DECAY*ratio` (fit_reality_v2.py:44) | NOT-IN-MODEL (sweep-side input) | LOW | Appendix A row exists but `gz_v5.py` never reads the name; correct behaviour lives in the fit script | n/a (part1 absent) |
| DECAY_HOME | — (derived, no A-row) | P default `None` = DECAY (read L148) | CODE-ONLY (derived) | LOW | derived quantity, not a free input; consistent with A4's DECAY + HOME_FADE_RATIO rows | n/a (part1 absent) |
| HS_TEACH_SD | = TEACH_SD (A4 L243) | P default 0.20 (read L243) → effective alias = TEACH_SD [0.15,0.45] | ALIAS (Lean v) | LOW | paper cell is an alias, not a numeric range; chain resolves it correctly | n/a (part1 absent) |
| EFF_SLOPE | 0 (0.5, 0.75 in checks) (A2 L145) | P default 0.0 fixed (read L145); not in any main-design range set | CHECK-VALUES-NOT-IN-RANGE-SOURCE | LOW | 0 main value matches; the "checks" 0.5/0.75 values are not in ranges.json or the fit chain — unverified where tested | n/a (part1 absent) |
| N_WEIGHT | 0 (0–0.2 extension) (A4 L265) | P default 0.0 fixed (read L265); no extension range in the main-design range set | EXTENSION-RANGE-NOT-DRAWN | LOW | main value matches; the 0–0.2 extension is not in `ranges_effective` (extension arms elsewhere) | n/a (part1 absent) |
| QF_CUT | 0–0.4 (A7) | P default `None` = off (read L333); extension range 0–0.4 (revision-2.4/spec/spec_common.py:14) | EXTENSION-ONLY | LOW | paper's "range tested" is an extension arm range, not a main-design draw; both agree on 0–0.4 | n/a (part1 absent) |
| BOARD_LAG | 0–0.15 (A7) | P default 0.0 (read L329); extension range 0–0.15 (revision-2.4/spec/spec_common.py:14) | EXTENSION-ONLY | LOW | default off in main design; extension range matches paper | n/a (part1 absent) |
| COMP_INV | As drawn (A7) | P default 0.0 (read L322); extension drawn U(0,0.25) (revision-2.4/full/common.py:16 NEW25) | RANGE-UNSTATED (Lean v) | LOW | paper states no numbers ("As drawn"); code draws 0–0.25, so the cell cannot be checked numerically | n/a (part1 absent) |
| BOARD_FADE | On/off (A7) | absent at baseline 15bb774; tip (e267324) default `False` (tip read L273) | TIP-ONLY (Lean vi) | MED | paper A7 stress test names an input that the paper's declared baseline commit does not contain | n/a (part1 absent) |
| BOARD_PEER | 0.5, 1.0 (A7) | absent at baseline; tip baseline 0.0, arms 0.5/1.0 (tip read L263,264,293,294) | TIP-ONLY (Lean vi) | MED | same: A7 row absent from gz_v5.py at 15bb774 | n/a (part1 absent) |
| COMP_EFF | 0.05–0.5 SD (A7) | absent at baseline; tip baseline 0.0, arms 0.05–0.50 (tip read L358) | TIP-ONLY (Lean vi) | MED | same: A7 row absent from gz_v5.py at 15bb774 | n/a (part1 absent) |
| ZB_FLOOR | Top 20–40% (A3 L189) | effective [0.2,0.4] (read L189) | ENCODING (paper cell not a numeric range, Lean v) | LOW | if "top 20–40%" is read as cohort share the code range agrees; no numeric mismatch, cell left as `none` per rule | n/a (part1 absent) |
| QF_BASIS | by wealth or ability (A7) | `'wealth'` (read L334) | TEXT CHOICE, unverified vs paper | LOW | paper cell is prose; code default chooses wealth-based quality index | n/a (part1 absent) |
| seed | — (no A-row) | 0 fixed (read L106) | CODE-ONLY (Lean i) | LOW | seed not documented in Appendix A | n/a (part1 absent) |
| N_PRIV | — (no A-row) | 12 fixed (read L211) | CODE-ONLY (Lean i) | MED | private-school count is an active structural input not listed in A (A3 lists N_HS/HS_CLASS only) | n/a (part1 absent) |
| CN_CORR | — (no A-row) | 0.25 fixed (read L119) | CODE-ONLY (Lean i) | LOW | inert while N_WEIGHT = 0 | n/a (part1 absent) |
| N_WEALTH | — (no A-row) | 0.15 fixed (read L119) | CODE-ONLY (Lean i) | LOW | inert while N_WEIGHT = 0 | n/a (part1 absent) |
| SCHOOLS | — (no A-row) | `None` = stylised structure (read L171) | CODE-ONLY switch (Lean i) | LOW | default off; real 216-campus structure used in checks | n/a (part1 absent) |
| COHORT | — (no A-row; A1 prose mentions 151,000 in checks) | 151,000 fixed (read L174) | CODE-ONLY (Lean i) | MED | active cohort size not an A1 row (only mentioned inside the `n` cell) | n/a (part1 absent) |
| ACAD_PLAN | — (no A-row; A3 source reports 101,720 seats) | 101,720 fixed (read L174) | CODE-ONLY (Lean i) | MED | active seat-count input not an A3 row; value appears only in the ACAD source text | n/a (part1 absent) |
| BAN_TARGET | — (no A-row) | `None` = off (read L131) | CODE-ONLY switch (Lean i) | LOW | policy-control default off | n/a (part1 absent) |
| POST_RED_TERM | — (no A-row) | 0.0 fixed (read L310) | CODE-ONLY (Lean i) | LOW | policy-control default neutral | n/a (part1 absent) |
| POST_RED_HOL | — (no A-row) | 0.0 fixed (read L312) | CODE-ONLY (Lean i) | LOW | policy-control default neutral | n/a (part1 absent) |
| BED_SCALE | — (no A-row) | 1.0 fixed (read L226) | CODE-ONLY (Lean i) | MED | boarding-capacity multiplier active in every run, not documented in A4 | n/a (part1 absent) |
| PRIV_FILL | — (no A-row) | 0.8 fixed (read L180) | CODE-ONLY (Lean i) | MED | private-place fill rate active in every run, not documented in A3 | n/a (part1 absent) |
| REASSIGN_CLASS | — (no A-row) | `None` = follow REBAND (read L269) | CODE-ONLY switch (Lean i) | LOW | switch defaults to neutral (inherit REBAND) | n/a (part1 absent) |
| TEACHER_PERSIST | — (no A-row) | `None` = follow REBAND (read L270) | CODE-ONLY switch (Lean i) | LOW | switch defaults to neutral (inherit REBAND) | n/a (part1 absent) |
| TUT_FLOOR | — (no A-row) | `None` = off (read L146) | CODE-ONLY switch (Lean i) | LOW | default off | n/a (part1 absent) |
| BOARD_TAL | — (no A-row) | 0.0 fixed (read L266) | CODE-ONLY (Lean i) | LOW | neutral value (no boarder talent bonus) | n/a (part1 absent) |

**Lean files:** [`ParamSpec.lean`](ParamSpec.lean) (generated, 77 + 93 rows, 11 `#eval` blocks) and [`part5_gen.py`](part5_gen.py); `part1_params.md` absent, so the agreement column is `n/a` throughout.
