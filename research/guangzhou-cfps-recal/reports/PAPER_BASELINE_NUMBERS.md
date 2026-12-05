# Guangzhou sorting paper - baseline headline numbers

Complete inventory of the **current** headline numbers in the frozen English baseline build, extracted so an old-vs-new comparison table can be built without re-reading the paper.

## Provenance

| Field | Value |
|---|---|
| Input file | `/tmp/gzhandoff/manuscript/Guangzhou_Sorting_Menefee_2026-12-05_English.docx` (read-only) |
| SHA-256 | `149a98036c6cd1f010725acfe5bf83054d040d1b117ad8eecbc437583b16b08a` (matches `MANIFEST.txt` baseline) |
| Document title | Does the Sorting Machine Find Talent? Shadow Education, Boarding and Family Background in Guangzhou |
| Build date on title page | 5 December 2026, working paper, draft for review |
| Manuscript status note | `MANIFEST.txt`: "Editorial restructuring not yet applied. Yang replication archive and CFPS data not included." |
| Extracted with | python-docx 1.2.0, walking `w:p` and `w:tbl` children in document order |
| Paragraphs processed | 292 |
| Tables processed | 25 (all text tables; row counts in the inventory below) |
| Figures (images) | 4 |
| Items in this report | 296 |

Companion machine-readable file: `atlas-discovery/reports/gz-cfps/paper_baseline_numbers.csv` (columns `item,value,unit,ci_or_interval,location,notes`; the `notes` column carries the verbatim quote and any caveat). Both files are generated from one record set, so a row here always matches a row there.

## How to read the columns

- **Value** is transcribed exactly as printed, including the text's own rounding (`56.7`, `1.048`, `-2.8`, `<1`, `319 of 342`). Nothing is recomputed or re-rounded.
- **Interval / type** says what kind of quantity the value is: `p5-p95` (5th-95th percentile across the 342 calibrated settings), `range` (min-max of a swept input), `median`, `mean`, `p25`/`p10`, `p95` only, or blank when the text gives a bare point value.
- **Location** gives the section and the paragraph/table anchor. `Pnnnn` is the 1-based paragraph index in document order, so `P0059` can be located mechanically. `Table F1 row T20R2` means table F1, its 2nd data row.
- **Quote** is a verbatim fragment (<= 25 words) that re-finds the number in the docx.
- `pp` = percentage points; `SD` = standard deviations of the relevant score; `RMB` values are nominal yuan per year.

> **Units convention in the paper:** every headline finding is a median with a 5th-95th percentile range across the 342 calibrated settings **except** the Shapley decomposition, which is reported as exact **means** so the shares sum to 100.0%. The two must not be mixed in one column of a comparison table.

## Table inventory (verification of table coverage)

All 25 tables in the document, with the row/column count actually read. No table is an image.

| # | Caption | Rows | Cols | Caption para | Section |
|---|---|---|---|---|---|
| T1 | Empirical status of links in China's examination sorting pipeline | 17 | 4 | P0023 | §2.3 |
| T2 | Four units of analysis for educational equity in urban China | 5 | 3 | P0035 | §3.3 |
| T3 | Five standards of educational equity (342 calibrated settings) | 6 | 4 | P0062 | §5.1 |
| T4 | Two sensitivity lenses: top total-effect Sobol drivers | 7 | 3 | P0078 | §5.4 |
| T5 | Proposed mechanism-level decomposition of HOME | 9 | 3 | P0092 | §6.2 |
| T6 | Consolidated agenda: 16 prioritised research questions | 17 | 4 | P0109 | §7 |
| T7 | Table A1. Fee schedules and financial assistance | 7 | 3 | P0220 | App. A |
| T8 | Table B1. Cohort and families | 10 | 8 | P0226 | App. B |
| T9 | Table B2. Skill at age 15 and the zhongkao | 17 | 8 | P0228 | App. B |
| T10 | Table B3. First gate: senior-high admission | 12 | 8 | P0230 | App. B |
| T11 | Table B4. Senior high and boarding | 10 | 8 | P0232 | App. B |
| T12 | Table B5. Re-sorting and senior-high tutoring | 10 | 8 | P0234 | App. B |
| T13 | Table B6. Second gate: gaokao and alternative routes | 4 | 8 | P0236 | App. B |
| T14 | Table B7. Mechanism extension switches | 8 | 5 | P0238 | App. B |
| T15 | Table B8. Four empirical calibration targets | 5 | 4 | P0240 | App. B |
| T16 | Table C1. Stage-by-stage mathematical specification | 7 | 3 | P0245 | App. C |
| T17 | Table C2. Candidate equations for future extensions | 13 | 3 | P0258 | App. C |
| T18 | Table D1. Prior-to-calibrated identification diagnostic | 13 | 5 | P0262 | App. D |
| T19 | Table E1. Verification and robustness checks | 10 | 3 | P0266 | App. E |
| T20 | Table F1. Exact Shapley decomposition of the gap | 8 | 5 | P0270 | App. F |
| T21 | Table F2. Double Reduction x boarding factorial | 8 | 4 | P0273 | App. F |
| T22 | Table F3. Extreme-decile counterfactuals and affordability | 11 | 3 | P0276 | App. F |
| T23 | Table F4. S* sensitivity checks | 9 | 5 | P0280 | App. F |
| T24 | Table G1. Register of outstanding empirical checks | 8 | 3 | P0288 | App. G |
| T25 | Table G2. Register of mechanisms omitted from the baseline | 13 | 3 | P0291 | App. G |

Row counts include the header row. Tables B1-B7 are 8-column registry tables (Input / Plain meaning / Value / Source and locator / Source reports / Status / Fit / Line).

## Quote and value verification

Two automated checks were run against the docx itself:

| Check | Result |
|---|---|
| Every quote occurs verbatim in a paragraph, table cell, or cell-joined table row | **296 / 296 pass** |
| Every numeric value also occurs in the specific chunk its quote came from | **272 / 272 pass** for all values sourced from body text or a table; the only 15 non-passes are the Figure 2/3/4 chart labels, which have no body text at all |

Typographic folding applied when matching (documented so a later reader is not misled): the docx prints `¥` before money amounts, `–` for ranges, `−` for negative signs, `×` for multiplication, `→` for arrows and `≈` for approximations. The `value` column of this report and of the CSV uses the ASCII forms (`-`, `x`, `->`, `~`) so that a spreadsheet can compare cells directly; no digit, decimal place, or rounding was altered. The `Quote` column reproduces the sentence with its original punctuation.

## 1. Abstract headline numbers

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 1 | Able pupils from poorer 40% reaching a selective university seat | `56.7` | % | median | Abstract (P0004) | "56.7% of able pupils from the poorer 40% of local families reach a selective university seat" | Headline claim; median across 342 calibrated settings |
| 2 | Able pupils from richer 40% reaching a selective university seat | `82.8` | % | median | Abstract (P0004) | "versus 82.8% from the richer 40%" | Headline claim |
| 3 | Able pupils from poorest wealth decile reaching a selective seat | `44.3` | % | median | Abstract (P0004) | "44.3% vs. 89.7% at the bottom and top wealth deciles" | Extreme-decile arm |
| 4 | Able pupils from richest wealth decile reaching a selective seat | `89.7` | % | median | Abstract (P0004) | "44.3% vs. 89.7% at the bottom and top wealth deciles" | Extreme-decile arm |
| 5 | Shapley share of decomposed gap: pre-15 home environment | `60.5` | % of gap | - | Abstract (P0004) | "assigns 60.5% of the decomposed gap to pre-15 home environment" | Exact mean Shapley |
| 6 | Shapley share: neighbourhood junior-school teachers | `20.3` | % of gap | - | Abstract (P0004) | "and 20.3% to neighbourhood junior-school teachers" | Exact mean Shapley |
| 7 | Shapley share: alternative admission routes | `10.2` | % of gap | - | Abstract (P0004) | "against 10.2% for alternative admission routes" | Art + HK/Macau/Taiwan |
| 8 | Shapley share: private tutoring | `9.1` | % of gap | - | Abstract (P0004) | "9.1% for private tutoring" | Pre + post tutoring combined |
| 9 | Shapley share: kindergarten | `2.6` | % of gap | - | Abstract (P0004) | "2.6% for kindergarten" | Premium kindergarten |
| 10 | Shapley share: weekday boarding | `-2.8` | % of gap | - | Abstract (P0004) | "and -2.8% for weekday boarding" | Negative = narrows the gap |
| 11 | Parameter settings swept | `20,480` | count | - | Abstract (P0004) | "I sweep unmeasured links across 20,480 parameter settings" | Full uniform draw |
| 12 | Settings retained after calibration | `342` | count | - | Abstract (P0004) | "retain 342 settings matching four empirical benchmarks" | 1.67% of draws (App. D) |
| 13 | Empirical benchmarks matched | `4` | count | - | Abstract (P0004) | "matching four empirical benchmarks" | See Table B8 |
| 14 | Empirical research questions in agenda | `16` | count | - | Abstract (P0004) | "a 16-question empirical research agenda" | Table 6 |

## 2. Section 1 headline claims

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 15 | Able poorer-40 reach rate (stated as 'about 57%') | `57` | % | rounded | §1 Introduction (P0010) | "about 57% of able pupils from the poorer 40% of local families" | Prose rounding of 56.7%; do not treat as a separate estimate |
| 16 | Able richer-40 reach rate (stated as 'about 83%') | `83` | % | rounded | §1 Introduction (P0010) | "compared with about 83% from the richer 40%" | Prose rounding of 82.8% |
| 17 | Poorest-tenth reach rate | `44.3` | % | median | §1 Introduction (P0010) | "44.3% of able pupils from the poorest tenth of local families reach a selective place" | Repeats abstract value |
| 18 | Richest-tenth reach rate | `89.7` | % | median | §1 Introduction (P0010) | "against 89.7% from the richest tenth" | Repeats abstract value |
| 19 | Equal-ability ratio T (§1 restatement) | `1.72` | ratio | - | §1 Introduction (P0010) | "measured across ten narrow ability bands within the top fifth of starting ability, the equal-ability ratio T is 1.72" | Explicitly NOT the simple quotient of the top-tenth rates |
| 20 | Lift in able poorer pupils' chances from removing all tutoring (bottom 40%) | `<1` | pp | less than 1 | §1 Introduction (P0010) | "Removing all private tutoring raises able poorer pupils' chances by less than one percentage point in the bottom 40%" | Stated as inequality, not a point estimate |
| 21 | Lift in able poorest-tenth chances from removing all tutoring | `1.6` | pp | median | §1 Introduction (P0010) | "and by 1.6 points in the poorest tenth" | Paired median |
| 22 | Distinct standards of educational equity discussed | `3` | count | - | §1 Introduction (P0008) | "educational equity carries at least three distinct meanings in policy and research" | equalising outcomes / adequate floor / fair competition |

## 3. Section 8 (Conclusion) restatements

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 23 | Equal-ability ratio T (§8 restatement) | `1.72` | ratio | - | §8 Conclusion (P0118) | "richer local pupils are 1.72 times as likely as equally able poorer peers to win a selective seat" | Restates §5.1 |
| 24 | Able poorer-40 vs richer-40 reach rates (§8 restatement) | `56.7 / 82.8` | % | - | §8 Conclusion (P0118) | "56.7% from the poorer 40% reach one against 82.8% from the richer 40%" | Restates §5.1; two values in one row |
| 25 | Poorest- vs richest-decile reach rates (§8 restatement) | `44.3 / 89.7` | % | - | §8 Conclusion (P0118) | "44.3% against 89.7% at the bottom and top wealth deciles" | Restates §5.1; two values in one row |

## 4. Selective-admission reach rates (Table 3 and §5.1)

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 26 | Able poorer-40 reach rate | `56.7` | % | p5-p95: 44.1-69.2 | Table 3, rows T3R2-T3R6; §5.1 para 1 (P0059) | "a median of 56.7% from the poorer 40% of families reach a selective university seat" | Median across 342 settings; interval from P0059 |
| 27 | Able richer-40 reach rate | `82.8` | % | p5-p95: 73.9-90.2 | Table 3, rows T3R2-T3R6; §5.1 para 1 (P0059) | "compared with 82.8% from the richer 40% (73.9%-90.2%)" | Median; interval from P0059 |
| 28 | Richer-minus-poorer 40/40 gap | `25.7` | pp | median | Table 3, rows T3R2-T3R6; §5.1 para 1 (P0059) | "a 25.7 percentage-point gap" | Median of paired differences |
| 29 | Same gap computed as difference of separate medians | `26.1` | pp | - | §5.1 para 2 (P0060) | "subtracting the separate medians gives 26.1 points" | Reported alongside 25.7 to show paired-vs-separate discrepancy |
| 30 | Equal-ability ratio T | `1.72` | ratio | range 1.32-2.29 | Table 3, rows T3R2-T3R6; §5.1 para 1 (P0059) | "richer pupils are 1.72 times as likely as equally able poorer peers to earn a selective seat" | Averaged across ten narrow ability bands in top fifth |
| 31 | Settings in which richer peers lead on T | `100` | % of settings | - | Table 3 row T3R2 | "richer peers lead in 100% of settings" | Direction is universal |
| 32 | Poorest-decile reach rate | `44.3` | % | median | Table 3 row T3R3; §5.1 para 2 (P0060) | "44.3% from the poorest tenth of local families reach a selective university seat" | - |
| 33 | Richest-decile reach rate | `89.7` | % | median | Table 3 row T3R3; §5.1 para 2 (P0060) | "compared with 89.7% from the richest tenth" | - |
| 34 | Poorest-minus-richest decile gap | `44.5` | pp | median | Table 3 row T3R3; §5.1 para 2 (P0060) | "a 44.5-point gap" | Median of paired differences |
| 35 | Same decile gap computed as difference of separate medians | `45.4` | pp | - | §5.1 para 2 (P0060) | "subtracting the separate medians gives 26.1 points (45.4 points)" | - |
| 36 | Wealth concentration index of selective seats | `0.32` | index | - | Table 3 row T3R4; §5.1 para 2 (P0060) | "a Gini-type concentration index yields 0.32 for selective places by wealth" | Gini-type |
| 37 | Concentration index under pure starting ability | `0.16` | index | - | Table 3 row T3R4; §5.1 para 2 (P0060) | "compared with 0.16 if places went purely by starting ability" | Counterfactual benchmark |
| 38 | Equal-score ratio S at identical zhongkao scores | `1.048` | ratio | range 0.85-1.24 | Table 3 row T3R5; §5.4 (P0076) | "Ratio S at identical zhongkao scores \| 1.048 (0.85-1.24); richer lead in 63% of settings" | Conditional finding |
| 39 | Excess likelihood of richer pupils at equal zhongkao score | `4.8` | % more likely | - | §5.4 (P0076) | "richer pupils are typically 4.8% more likely than poorer pupils to reach a selective university" | Equivalent statement of S = 1.048 |
| 40 | Settings in which richer pupils lead on S | `63` | % of settings | - | Table 3 row T3R5; §5.4 (P0076) | "richer lead in 63% of settings" | Flips below 1.0 under strong fade-out |
| 41 | Able local pupils excluded from academic senior high | `0.0` | % | median | Table 3 row T3R6; §5.2 (P0067) | "0.0% local vs. 1.9% non-local" | Locals |
| 42 | Able non-local pupils excluded from academic senior high | `1.9` | % | p95: 16.0 | Table 3 row T3R6; §5.2 (P0067) | "0.0% local vs. 1.9% non-local (95th pct: 16.0%)" | Tail risk from public quota cap |

## 5. Gates and stages: where the gap is built

The paper contains **no numeric stage-by-stage gap table**. The gate results are Figure 2 (reach rates by gate, an image) and Figure 3 (gap by channel in SD, an image), plus two prose sentences. Figures 2 and 3 are images, not tables; their printed labels are transcribed below and flagged.

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 43 | Able local pupils lost at the academic-vocational divide | `0` | % | median loss | §5.2 para 1 (P0067) | "Almost no able local pupil is deflected at the academic-vocational divide" | Gate 1 (zhongkao) |
| 44 | Able non-local pupils lost at the academic-vocational divide | `1.9` | % | median; p95 16 | §5.2 para 1 (P0067) | "1.9% median, up to 16% at the 95th percentile, for non-locals facing the public quota" | Gate 1 (zhongkao) |
| 45 | Reach academic senior high (poorer 40% vs richer 40%) | `100.0 / 100.0` | % | - | Figure 2 (image) - bar labels | "Share of able local pupils (top tenth of starting ability) from poorer and richer families passing each gate" | READ FROM FIGURE IMAGE, not a text table |
| 46 | Enter an elite senior high (poorer 40% vs richer 40%) | `55.1 / 82.8` | % | - | Figure 2 (image) - bar labels | "Share of able local pupils (top tenth of starting ability) from poorer and richer families passing each gate" | READ FROM FIGURE IMAGE; 27.7 pp gap not printed in text |
| 47 | Reach a selective university place (poorer 40% vs richer 40%) | `56.7 / 82.8` | % | - | Figure 2 (image) - bar labels | "Share of able local pupils (top tenth of starting ability) from poorer and richer families passing each gate" | READ FROM FIGURE IMAGE; matches Table 3 |
| 48 | Gate at which the socioeconomic gap becomes visible | `elite senior-high entry` | qualitative | - | §5.2 para 1 (P0067) | "the socioeconomic admission-rate gap becomes starkly visible at entry to elite demonstration senior high schools" | No numeric stage decomposition printed in text |
| 49 | Richer-minus-poorer skill gap, home channel at age 15 | `0.27` | SD | - | Figure 3 (image) - bar label | "Richer-minus-poorer skill gap among able local pupils by channel" | READ FROM FIGURE IMAGE |
| 50 | Richer-minus-poorer skill gap, home channel at age 18 | `0.25` | SD | - | Figure 3 (image) - bar label | "Richer-minus-poorer skill gap among able local pupils by channel" | READ FROM FIGURE IMAGE |
| 51 | Richer-minus-poorer skill gap, junior teachers at age 15 | `0.12` | SD | - | Figure 3 (image) - bar label | "Richer-minus-poorer skill gap among able local pupils by channel" | READ FROM FIGURE IMAGE |
| 52 | Richer-minus-poorer skill gap, junior teachers at age 18 | `0.08` | SD | - | Figure 3 (image) - bar label | "Richer-minus-poorer skill gap among able local pupils by channel" | READ FROM FIGURE IMAGE |
| 53 | Richer-minus-poorer skill gap, art & HK routes at age 18 | `0.06` | SD | - | Figure 3 (image) - bar label | "Richer-minus-poorer skill gap among able local pupils by channel" | READ FROM FIGURE IMAGE |
| 54 | Total richer-minus-poorer skill gap at age 15 | `0.47` | SD | - | Figure 3 (image) - bar label | "Richer-minus-poorer skill gap among able local pupils by channel" | READ FROM FIGURE IMAGE |
| 55 | Total richer-minus-poorer skill gap at age 18 | `0.54` | SD | - | Figure 3 (image) - bar label | "Richer-minus-poorer skill gap among able local pupils by channel" | READ FROM FIGURE IMAGE |
| 56 | Total gap at age 15 without the 2021 commercial tutoring restriction | `0.47` | SD | - | Figure 3 (image) - bar label | "with an additional age-15 counterfactual without the 2021 commercial tutoring restriction" | READ FROM FIGURE IMAGE |
| 57 | Able poorer pupils who miss a selective seat despite sufficient true skill | `1 in 5` | share | roughly | §5.2 para 2 (P0068) | "roughly one in five able poorer pupils who miss a selective university seat had sufficient true skill" | Displaced by random test-day variation |

## 6. Shapley decomposition of the admission gap (Table F1)

This is the only exact decomposition in the paper, and it decomposes the **admission gap**, not T, S or S*. Shares are means and sum to 100.0%; the 2.02 pp outside-six residual sits beside the six mechanisms.

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 58 | Total gap generated by the six mechanisms | `23.71` | pp | mean | §5.3 (P0073); Table F1 row T20R8 | "100.0% of the 23.71 percentage-point gap generated by the six mechanisms" | Mean Shapley total |
| 59 | Residual from background inputs outside the six mechanisms | `2.02` | pp | mean | §5.3 (P0073); Table F1 caption | "2.02 points remain from background inputs outside the six" | Interaction remainder / outside-six inputs |
| 60 | Home environment: mean Shapley contribution | `14.35` | pp | mean | Table F1 row T20R2; §5.3 (P0073) | "Home environment (HOME) \| +14.35 \| 60.5% \| +14.39 \| +13.64" | Signed + |
| 61 | Home environment: share of decomposed gap | `60.5` | % | mean | Table F1 row T20R2; §5.3 (P0073) | "home environment before age 15 accounts for 60.5%" | - |
| 62 | Home environment: median Shapley contribution | `14.39` | pp | median | Table F1 row T20R2 | "Home environment (HOME) \| +14.35 \| 60.5% \| +14.39 \| +13.64" | Medians yield same ranking |
| 63 | Home environment: one-at-a-time removal | `13.64` | pp | median | Table F1 row T20R2 | "Home environment (HOME) \| +14.35 \| 60.5% \| +14.39 \| +13.64" | Distinct quantity from Shapley |
| 64 | Neighbourhood junior teachers: mean Shapley contribution | `4.83` | pp | mean | Table F1 row T20R3; §5.3 (P0073) | "neighbourhood junior-school teachers for 20.3% (+4.83 points)" | - |
| 65 | Neighbourhood junior teachers: share of gap | `20.3` | % | mean | Table F1 row T20R3; §5.3 (P0073) | "neighbourhood junior-school teachers for 20.3%" | - |
| 66 | Neighbourhood junior teachers: median Shapley | `4.27` | pp | median | Table F1 row T20R3 | "Neighbourhood junior teachers (TEACH_ZONE) \| +4.83 \| 20.3% \| +4.27 \| +4.19" | - |
| 67 | Neighbourhood junior teachers: one-at-a-time removal | `4.19` | pp | median | Table F1 row T20R3 | "Neighbourhood junior teachers (TEACH_ZONE) \| +4.83 \| 20.3% \| +4.27 \| +4.19" | - |
| 68 | Alternative routes: mean Shapley contribution | `2.42` | pp | mean | Table F1 row T20R4; §5.3 (P0073) | "alternative admission routes (art and Hong Kong/Macau/Taiwan) for 10.2% (+2.42 points)" | - |
| 69 | Alternative routes: share of gap | `10.2` | % | mean | Table F1 row T20R4; §5.3 (P0073) | "alternative admission routes for 10.2%" | - |
| 70 | Alternative routes: median Shapley | `2.26` | pp | median | Table F1 row T20R4 | "Alternative routes (Art & HK/Macau/Taiwan) \| +2.42 \| 10.2% \| +2.26" | - |
| 71 | Private tutoring (pre + post): mean Shapley contribution | `2.17` | pp | mean | Table F1 row T20R5; §5.3 (P0073) | "all private tutoring combined for 9.1% (+2.17 points)" | - |
| 72 | Private tutoring (pre + post): share of gap | `9.1` | % | mean | Table F1 row T20R5; §5.3 (P0073) | "all private tutoring combined for 9.1%" | - |
| 73 | Private tutoring (pre + post): median Shapley | `2.04` | pp | median | Table F1 row T20R5 | "Private tutoring (pre + post) \| +2.17 \| 9.1% \| +2.04 \| +1.59" | - |
| 74 | Private tutoring (pre + post): one-at-a-time removal | `1.59` | pp | median | Table F1 row T20R5 | "Private tutoring (pre + post) \| +2.17 \| 9.1% \| +2.04 \| +1.59" | - |
| 75 | Premium kindergarten: mean Shapley contribution | `0.62` | pp | mean | Table F1 row T20R6; §5.3 (P0073) | "premium kindergarten for 2.6% (+0.62 points)" | - |
| 76 | Premium kindergarten: share of gap | `2.6` | % | mean | Table F1 row T20R6; §5.3 (P0073) | "premium kindergarten for 2.6%" | - |
| 77 | Premium kindergarten: median Shapley | `0.59` | pp | median | Table F1 row T20R6 | "Premium kindergarten \| +0.62 \| 2.6% \| +0.59" | - |
| 78 | Weekday boarding: mean Shapley contribution | `-0.67` | pp | mean | Table F1 row T20R7; §5.3 (P0073) | "while weekday boarding narrows the gap by 2.8% (-0.67 points)" | Negative = equalising |
| 79 | Weekday boarding: share of gap | `-2.8` | % | mean | Table F1 row T20R7; §5.3 (P0073) | "while weekday boarding narrows the gap by 2.8%" | - |
| 80 | Weekday boarding: median Shapley | `-0.50` | pp | median | Table F1 row T20R7 | "Weekday boarding \| -0.67 \| -2.8% \| -0.50 \| -1.01" | - |
| 81 | Weekday boarding: one-at-a-time removal | `-1.01` | pp | median | Table F1 row T20R7 | "Weekday boarding \| -0.67 \| -2.8% \| -0.50 \| -1.01" | - |
| 82 | Median Shapley total (sum of six) | `23.90` | pp | median | Table F1 row T20R8 | "23.90 (median total)" | Compare mean total 23.71 |

## 7. Mechanism / channel removal (one-at-a-time)

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 83 | Removing all tutoring: paired median change, poorest tenth | `1.6` | pp | p5-p95: -4.5 to +8.0 | §5.3 para 2 (P0074); Table F3 row T22R2/T22R3 | "raises selective-university admission for able pupils in the poorest tenth by a paired median difference of just +1.6 percentage points" | Table F3 prints +1.56 pp, p5-p95 -4.47 to +7.96 |
| 84 | Separate arm medians, poorest tenth: baseline vs no tutoring | `44.3 vs 45.3` | % | - | §5.3 para 2 (P0074) | "separate arm medians 44.3% vs. 45.3%" | - |
| 85 | Narrowing of the 44.5-pt extreme-decile gap from removing tutoring | `2.8` | pp | - | §5.3 para 2 (P0074) | "narrowing the 44.5-point extreme-decile gap by 2.8 points" | - |
| 86 | Removing pre-15 home contribution: change in poorest-tenth admission | `17.8` | pp | median | §5.3 para 2 (P0074) | "removing the pre-15 home contribution raises their admission rate by +17.8 points" | Table F3 prints +17.77 pp, p5-p95 +2.19 to +33.33 |
| 87 | Poorest-tenth admission rate with home contribution removed | `62.1` | % | median | §5.3 para 2 (P0074); Table F3 row T22R2 | "raises their admission rate by +17.8 points (to 62.1%)" | - |
| 88 | Cut in extreme-decile gap from removing home contribution | `-23.9` | pp | - | §5.3 para 2 (P0074) | "cuts the extreme-decile gap by more than half (-23.9 points)" | More than half |
| 89 | Tutoring x wealth-effectiveness EFF_SLOPE = 0.50: narrowing of 40/40 gap | `3.3` | pp | - | §5.3 para 2 (P0074) | "raises tutoring's narrowing of the 40/40 gap from 1.6 percentage points to 3.3 points" | Richer families buy 3x more effective tutoring |
| 90 | EFF_SLOPE = 0.50: share of gap | `11.3` | % | - | §5.3 para 2 (P0074) | "3.3 points (11.3% of the gap)" | - |
| 91 | Tutoring x wealth-effectiveness EFF_SLOPE = 0.75: narrowing of 40/40 gap | `3.9` | pp | - | §5.3 para 2 (P0074) | "and 3.9 points (13.9%)" | Richer families buy 7x more effective tutoring |
| 92 | EFF_SLOPE = 0.75: share of gap | `13.9` | % | - | §5.3 para 2 (P0074) | "3.9 points (13.9%)" | - |
| 93 | Home environment narrowing of 40/40 gap (comparison arm) | `13.6` | pp | - | §5.3 para 2 (P0074) | "still well below home environment (13.6 points)" | Benchmark for the above |
| 94 | Nickow et al. meta-analytic tutoring benchmark cited | `0.29` | SD | - | §5.3 para 2 (P0074) | "match or exceed the Nickow et al. (2024) meta-analytic benchmark (0.29 SD" | External benchmark, not a model output |
| 95 | Settings still refitting after doubling the tutoring ceiling | `319 of 342` | count | - | §5.3 para 2 (P0074); App. F4 (P0279) | "319 of 342 settings still refit" | - |
| 96 | Doubled ceiling: median narrowing of T from removing tutoring | `0.12` | ratio | median | §5.3 para 2 (P0074); App. F4 (P0279) | "removing tutoring narrows the equal-ability ratio T by a median of 0.12" | - |
| 97 | Doubled ceiling: median narrowing of T from removing home | `0.46` | ratio | median | §5.3 para 2 (P0074); App. F4 (P0279) | "against 0.46 for home environment" | Home is ~4x larger |
| 98 | Doubled ceiling: settings where tutoring outweighs home | `9.4` | % of refitted settings | - | §5.3 para 2 (P0074); App. F4 (P0279) | "tutoring outweighs home in only 9.4% of refitted settings" | - |
| 99 | Same share in the un-doubled baseline | `3.8` | % of settings | - | App. F4 (P0279) | "up from 3.8%" | - |
| 100 | Removal of all pre-zhongkao tutoring: effect on 40/40 gap | `-0.622` | pp | median; p5-p95 -3.59 to +2.44; mean -0.707 | Table F2 row T21R7; §5.5 (P0083) | "Removing all pre-zhongkao tutoring (nopre - base) \| -0.622 \| -0.707 \| -3.59 to +2.44" | Prose (P0083) states the same effect as 0.62 points, rounded and unsigned |

## 8. S, S* and the Sobol total-effect rankings

Two different sources are mixed here and are labelled as such: Table 4 gives the top **6** drivers per lens in text, while Figure 4 gives the top **10** for S *only*, as an image. There is no Sobol ranking for S* anywhere in the document.

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 101 | S: equal-score ratio, main result | `1.048` | ratio | range 0.85-1.24 | §5.4 para 1 (P0076); Table F4 row T23R2 | "S = 1.048; range 0.85-1.24" | Table F4 prints S = 1.05 |
| 102 | S under strong fade-out | `0.96` | ratio | - | §5.4 para 1 (P0076) | "pulls S below parity to 0.96" | Restriction of the 342 settings |
| 103 | S under weak fade-out | `1.10` | ratio | - | §5.4 para 1 (P0076) | "under weak fade-out, S rises to 1.10" | - |
| 104 | S when boarding fades home advantage as fast as school gains | `1.01` | ratio | - | §5.4 para 1 (P0076) | "if weekday boarding causes home advantages to fade as fast as school gains, S drops to 1.01" | Near parity |
| 105 | S*: equal-score AND equal-ability ratio, main result | `1.36` | ratio | range 1.15-1.69 | §5.4 para 1 (P0076); Table F4 row T23R2 | "S* (median 1.36; range 1.15-1.69; richer pupils lead in 100% of settings" | - |
| 106 | Settings in which richer pupils lead on S* | `100` | % of settings | - | §5.4 para 1 (P0076) | "richer pupils lead in 100% of settings" | Direction favoured by baseline assumptions |
| 107 | Sobol total-effect, T lens, rank 1: home environment by age 15 | `63.4` | % | - | Table 4 row T4R2; §5.4 para 2 (P0077) | "pre-15 home advantage has the largest total-effect index (63.4%)" | - |
| 108 | Sobol total-effect, T lens, rank 2: fade-out of earlier advantage | `12.0` | % | - | Table 4 row T4R3 | "followed by fade-out (12.0%)" | - |
| 109 | Sobol total-effect, T lens, rank 3: neighbourhood junior-school teachers | `10.8` | % | - | Table 4 row T4R4 | "neighbourhood teachers (10.8%)" | - |
| 110 | Sobol total-effect, T lens, rank 4: compounding of acquired skill | `9.3` | % | - | Table 4 row T4R5 | "and dynamic compounding (9.3%)" | - |
| 111 | Sobol total-effect, T lens, rank 5: relative home fade rate | `3.5` | % | - | Table 4 row T4R6 | "Relative home fade rate (3.5%)" | - |
| 112 | Sobol total-effect, T lens, rank 6: junior-school teacher dispersion | `2.7` | % | - | Table 4 row T4R7 | "Junior-school teacher dispersion (2.7%)" | - |
| 113 | Sobol total-effect, S lens, rank 1: fade-out of earlier advantage | `23.1` | % | - | Table 4 row T4R2; §5.4 para 2 (P0077) | "the ranking flips: fade-out (23.1%)" | - |
| 114 | Sobol total-effect, S lens, rank 2: compounding of acquired skill | `18.4` | % | - | Table 4 row T4R3 | "compounding (18.4%)" | - |
| 115 | Sobol total-effect, S lens, rank 3: examination-day noise | `13.9` | % | - | Table 4 row T4R4 | "and examination noise (13.9%) lead" | - |
| 116 | Sobol total-effect, S lens, rank 4: home environment by age 15 | `13.4` | % | - | Table 4 row T4R5 | "ahead of home advantage (13.4%)" | - |
| 117 | Sobol total-effect, S lens, rank 5: baseline ability-wealth correlation | `12.8` | % | - | Table 4 row T4R6 | "the baseline ability-wealth link (12.8%)" | - |
| 118 | Sobol total-effect, S lens, rank 6: neighbourhood junior-school teachers | `12.7` | % | - | Table 4 row T4R7 | "and neighbourhood teachers (12.7%)" | - |
| 119 | Sobol top-10 for S, rank 7: home vs. school fade rate | `7.5` | % | - | Figure 4 (image) - bar label | "Total-effect Sobol sensitivity indices for equal-score predictive parity (S)" | READ FROM FIGURE IMAGE; hatched bar (* unmeasured in China) |
| 120 | Sobol top-10 for S, rank 8: art-route share | `6.5` | % | - | Figure 4 (image) - bar label | "Total-effect Sobol sensitivity indices for equal-score predictive parity (S)" | READ FROM FIGURE IMAGE; hatched bar (* unmeasured in China) |
| 121 | Sobol top-10 for S, rank 9: teacher quality spread | `6.4` | % | - | Figure 4 (image) - bar label | "Total-effect Sobol sensitivity indices for equal-score predictive parity (S)" | READ FROM FIGURE IMAGE; solid bar (partially anchored in published literature) |
| 122 | Sobol top-10 for S, rank 10: Hong Kong-route share | `5.0` | % | - | Figure 4 (image) - bar label | "Total-effect Sobol sensitivity indices for equal-score predictive parity (S)" | READ FROM FIGURE IMAGE; hatched bar (* unmeasured in China) |
| 123 | Figure 4 legend: hatched bars | `* Unmeasured in China (swept across wide prior)` | designation | - | Figure 4 (image) - legend | "Total-effect Sobol sensitivity indices for equal-score predictive parity (S), showing the ten largest of 42 swept inputs" | Image legend text reads '* Unmeasured in China (swept across wide prior)'; the word 'hatched' never appears in the document text |
| 124 | Figure 4 legend: solid bars | `Partially anchored in published literature` | designation | - | Figure 4 (image) - legend | "Total-effect Sobol sensitivity indices for equal-score predictive parity (S), showing the ten largest of 42 swept inputs" | Image legend text reads 'Partially anchored in published literature' |
| 125 | Number of swept inputs in the Sobol design | `42` | count | - | Figure 4 caption; App. D (P0261) | "the ten largest of 42 swept inputs" | Top-10 shown of 42 |
| 126 | Sobol design size (runs) | `180,224` | runs | - | App. D (P0261) | "the global Sobol variance decomposition is a separate 180,224-run design" | - |
| 127 | Sobol base sample N_BASE | `4,096` | count | - | App. D (P0261) | "N_BASE = 4,096 across 42 inputs in final_sobol.py" | - |

## 9. Table F4: S* sensitivity across post-15 mechanisms

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 128 | S* main result | `1.36` | ratio | - | Table F4 row T23R2 | "Main results \| 1.36 \| 100% \| 1.05 \| 56.7% / 82.8%" | - |
| 129 | S main result (Table F4) | `1.05` | ratio | - | Table F4 row T23R2 | "Main results \| 1.36 \| 100% \| 1.05 \| 56.7% / 82.8%" | Rounded to 1.05 here; 1.048 in text |
| 130 | S* when boarders' home head start fades as fast as school gains | `1.30` | ratio | - | Table F4 row T23R3 | "Boarders' home head start fades as fast as school gains \| 1.30 \| 100% \| 1.01" | S falls to 1.01 |
| 131 | S* when boarders' peer premium doubled | `1.36` | ratio | - | Table F4 row T23R4 | "Boarders' peer premium doubled \| 1.36 \| 100% \| 1.05" | - |
| 132 | S* with compensating gain for poorer pupils, 0.1 SD | `1.31` | ratio | - | Table F4 row T23R5 | "Compensating gain for poorer pupils, 0.1 SD \| 1.31 \| 100% \| 1.00" | - |
| 133 | S* with compensating gain, 0.2 SD | `1.25` | ratio | - | Table F4 row T23R6 | "Compensating gain, 0.2 SD \| 1.25 \| 99% \| 0.96" | S flips below parity |
| 134 | S* with compensating gain, 0.3 SD | `1.20` | ratio | - | Table F4 row T23R7 | "Compensating gain, 0.3 SD \| 1.20 \| 95% \| 0.92" | - |
| 135 | S* with compensating gain, 0.5 SD | `1.11` | ratio | - | Table F4 row T23R8 | "Compensating gain, 0.5 SD \| 1.11 \| 79% \| 0.84" | - |
| 136 | S* with boarding fade + peers doubled + 0.2 SD compensating gain | `1.20` | ratio | - | Table F4 row T23R9 | "Boarding fade, peers doubled, and compensating gain 0.2 SD together \| 1.20 \| 97% \| 0.93" | - |
| 137 | S* above 1 in main results | `100` | % of settings | - | Table F4 row T23R2 | "Main results \| 1.36 \| 100%" | - |

## 10. Selective cut-off sweep: top 5 / 10 / 15 / 20%

There is **no cut-off table** in this build. Everything below comes from one prose sentence in Appendix F4 (P0279). Only the gap and T are printed.

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 138 | Cut-off sweep, top 5%: able-pupil gap | `28` | pp | - | App. F4 (P0279) | "the able-pupil gap moving from 28 points (T = 2.17) at top 5%" | Prose only; no table printed for this sweep |
| 139 | Cut-off sweep, top 5%: T | `2.17` | ratio | - | App. F4 (P0279) | "28 points (T = 2.17) at top 5%" | - |
| 140 | Cut-off sweep, top 10%: able-pupil gap | `26` | pp | - | App. F4 (P0279) | "to 26 points (T = 1.73) at 10%" | Note: T = 1.73 here vs 1.72 in main text |
| 141 | Cut-off sweep, top 10%: T | `1.73` | ratio | - | App. F4 (P0279) | "26 points (T = 1.73) at 10%" | Slight discrepancy vs main-text 1.72 |
| 142 | Cut-off sweep, top 15%: able-pupil gap | `16` | pp | - | App. F4 (P0279) | "16 points (T = 1.46) at 15%" | - |
| 143 | Cut-off sweep, top 15%: T | `1.46` | ratio | - | App. F4 (P0279) | "16 points (T = 1.46) at 15%" | - |
| 144 | Cut-off sweep, top 20%: able-pupil gap | `9` | pp | - | App. F4 (P0279) | "and 9 points (T = 1.29) at 20%" | - |
| 145 | Cut-off sweep, top 20%: T | `1.29` | ratio | - | App. F4 (P0279) | "9 points (T = 1.29) at 20%" | - |
| 146 | Cut-off sweep: S and S* behaviour | `T, S, S* above 1 at every cut-off` | qualitative | - | App. F4 (P0279) | "keeps T, S, and S* above 1 at every cut-off" | No per-cut-off S or S* numbers are printed |

## 11. Ghost seats and full-time private preparation

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 147 | Ghost seats (full-time private preparation) share of cohort | `2.7` | % of cohort | - | §5.3 para 2 (P0074) | "ghost seats (full-time private preparation, 2.7% of the cohort)" | - |
| 148 | Ghost seats: contribution to the overall gap | `0.000` | SD | - | §5.3 para 2 (P0074) | "contribute effectively zero (0.000 SD) to the overall gap" | - |
| 149 | FT_SHARE parameter range (share in full-time private prep) | `0-0.05` | share | range 0 to 0.05 | Table B5 row T12R8 | "FT_SHARE \| Share in full-time private preparation \| 0-0.05" | Source note: 'About 5% (denominator unclear)' |
| 150 | FT_COST parameter value (annual cost of full-time prep) | `140,000` | RMB/yr | - | Table B5 row T12R9 | "FT_COST \| Annual cost of full-time preparation \| 140,000" | Informant range 60,000-80,000 per semester |
| 151 | FT_EFF parameter range (score gain or loss) | `-0.2 to +0.3` | SD | range -0.2 to +0.3 | Table B5 row T12R10 | "FT_EFF \| Score gain or loss from full-time preparation \| -0.2 to +0.3 SD" | Open guess |

## 12. Policy counterfactuals: Double Reduction, boarding, routes

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 152 | Double Reduction total effect on 40/40 gap: median | `0.001` | pp | p5-p95: -2.36 to +2.70; mean -0.004 | §5.5 (P0083); Table F2 row T21R2 | "median change +0.001 percentage points; mean -0.004 points; 5th-95th percentile range -2.36 to +2.70 points" | Virtually zero net effect |
| 153 | Double Reduction total effect with boarding OFF: median | `0.069` | pp | p5-p95: -2.37 to +2.55; mean +0.038 | Table F2 row T21R3 | "Total Double Reduction effect with boarding OFF (allday - allday_nored)" | - |
| 154 | Double Reduction x boarding interaction: median | `-0.046` | pp | p5-p95: -1.06 to +1.12; mean -0.041 | §5.5 (P0083); Table F2 row T21R4 | "The Double Reduction x boarding interaction is effectively zero (-0.046 percentage points median; -0.041 mean)" | - |
| 155 | Pure volume cut under uniform compliance (BAN_GRAD = 0): median | `-0.068` | pp | p5-p95: -2.70 to +2.32; mean -0.203 | Table F2 row T21R5 | "Pure volume cut under uniform compliance (BAN_GRAD = 0 vs. nored)" | Prose: 'mean of -0.20' |
| 156 | Pure differential compliance effect: median | `0.079` | pp | p5-p95: -1.26 to +1.66; mean +0.199 | Table F2 row T21R6 | "Pure differential compliance effect (base vs. BAN_GRAD = 0)" | Prose: 'widens it back by +0.20' |
| 157 | Removing senior-high boarding (everyone to day school): median | `1.010` | pp | p5-p95: -0.09 to +3.82; mean +1.340 | §5.5 (P0083); Table F2 row T21R8 | "Removing senior-high boarding (allday - base) \| +1.010 \| +1.340 \| -0.09 to +3.82" | Prose (P0083) states the same effect as roughly 1.0 to 1.2 points, with the gap moving 25.72 -> 26.93 |
| 158 | Able-pupil gap, baseline | `25.72` | pp | - | §5.5 (P0083) | "from 25.72 to 26.93 points" | - |
| 159 | Able-pupil gap with boarding switched off | `26.93` | pp | - | §5.5 (P0083) | "from 25.72 to 26.93 points" | - |
| 160 | Removing alternative routes: change in S | `-0.07` | ratio | - | §5.5 (P0083) | "Removing alternative admission routes (art and Hong Kong/Macau/Taiwan) has a larger equalising impact on equal-score parity (reducing S by 0.07" | Routes-off result; no table printed |
| 161 | Removing alternative routes: change in able poorer placement | `3.0` | pp | - | §5.5 (P0083) | "raising able poorer placement by +3.0 percentage points in 99% of settings" | Routes-off result; 99% of settings |
| 162 | Delayed boarding gain (BOARD_LAG extension): reduction in S | `2.16` | pp | median; beyond 2 SE in 99.1% of settings | App. F4 (P0279) | "adding a delayed boarding gain reduces S by a median of 2.16 percentage points" | Extension arm, off in frozen baseline |

## 13. Affordability of an earned public seat

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 163 | Simulated median local household income | `162,937` | RMB/yr | median | §5.5 para 2 (P0084); Table F3 row T22R4; Note 6 (P0126) | "the simulated median local household income is 162,937 per year" | - |
| 164 | Simulated median income, bottom 40% | `104,719` | RMB/yr | median | Table F3 row T22R4 | "Simulated annual income: all local / bottom 40% / bottom 10% (D1) \| 162,937 / 104,719 / 68,587" | - |
| 165 | Simulated median income, bottom decile | `68,587` | RMB/yr | median; p5-p95 62,957-74,280 | §5.5 para 2 (P0084); Table F3 row T22R4 | "the bottom-decile median is 68,587" | - |
| 166 | Local households below 2026 three-person dibao (47,772) | `1.0` | % of local households | p5-p95 0.50-1.68 | §5.5 para 2 (P0084); Table F3 row T22R6 | "1.0% of local households below Guangzhou's 2026 three-person minimum living allowance of 47,772" | - |
| 167 | Local households below marginal low-income threshold (71,658) | `6.0` | % of local households | - | §5.5 para 2 (P0084) | "6.0% below the 71,658 marginal low-income threshold" | - |
| 168 | Median household income of able bottom-decile selective winners | `71,290` | RMB/yr | p25 62,487; p10 53,802; p5-p95 64,185-77,953 | §5.5 para 2 (P0084); Table F3 row T22R5 | "median household income is 71,290 (25th percentile 62,487; 10th percentile 53,802" | - |
| 169 | Able bottom-decile winners below dibao (47,772) | `5.0` | % of winners | p5-p95 0.06-12.95 | §5.5 para 2 (P0084); Table F3 row T22R6 | "5.0% below 47,772" | Table F3 prints 5.03% |
| 170 | Regulated provincial tuition + air-conditioned boarding | `3,350` | RMB/yr | sum of 2,350 + 1,000 | §5.5 para 2 (P0084) | "regulated provincial public senior-high tuition (2,350) plus air-conditioned boarding (1,000) totals 3,350" | - |
| 171 | That outlay as share of able bottom-decile winner median income | `4.7` | % of income | - | §5.5 para 2 (P0084); Table F3 row T22R7 | "4.7% of able bottom-decile winners' median income before any assistance" | - |
| 172 | Direct outlay net of average senior-high grant (2,300) | `1,050` | RMB/yr | - | §5.5 para 2 (P0084) | "Applying the average senior-high grant (2,300) lowers direct school and dormitory outlay to 1,050" | - |
| 173 | Net outlay as share of income | `1.5` | % of income | - | §5.5 para 2 (P0084); Table F3 row T22R7 | "(1.5% of income)" | - |
| 174 | Illustrative gross annual budget (3,350 + 5,000 meals + 1,000 other - 2,300) | `7,050` | RMB/yr | - | §5.5 para 2 (P0084); Table F3 row T22R8 | "gross annual budget adding 5,000 for canteen meals and 1,000 for incidentals (net 7,050 after the average grant" | - |
| 175 | Illustrative budget as share of able winner median income | `9.9` | % of income | - | §5.5 para 2 (P0084); Table F3 row T22R8 | "or 9.9% of able winners' median income" | Described as an overstatement |
| 176 | University national student loan ceiling | `20,000` | RMB/yr | - | §5.5 para 2 (P0084); Table A1 row T7R7 | "collateral-free interest-free national loans up to 20,000 per year" | - |
| 177 | Average undergraduate need-based grant | `3,700` | RMB/yr | range 2,500-5,000 | §5.5 para 2 (P0084); Table A1 row T7R6 | "average grants of 3,700" | - |

## 14. Calibration, screening and fit diagnostics

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 178 | Parameter draws | `20,480` | draws | - | App. D (P0261); §4.3 (P0054) | "All 42 uncertain parameters are sampled jointly across 20,480 independent uniform random draws" | SEED 1122026, fit_reality_v2.py |
| 179 | Uncertain inputs swept | `42` | count | - | §4.3 (P0054); App. D (P0261) | "I draw 20,480 parameter combinations across all 42 uncertain inputs" | The 42 are NOT individually enumerated in the document |
| 180 | Settings retained | `342` | settings | - | App. D (P0261) | "Exactly 342 settings (1.67%) satisfy all criteria simultaneously" | - |
| 181 | Retention rate | `1.67` | % of draws | - | App. D (P0261) | "Exactly 342 settings (1.67%) satisfy all criteria simultaneously" | - |
| 182 | Screen 1: pre-zhongkao tutoring participation window | `15-30` | % | window 15 to 30 | Table B8 row T15R2; App. D (P0261) | "pre-zhongkao tutoring participation 15%-30%" | Source reports: 19.75% at one Guangzhou school; 20.1% nationally 2025 |
| 183 | Screen 2: senior-high tutoring participation window | `20-40` | % | window 20 to 40 | Table B8 row T15R3; App. D (P0261) | "senior-high tutoring participation 20%-40%" | Source reports: 39.6% subject tutoring, first-tier-city senior high, 2018-19 |
| 184 | Screen 3: zhongkao score variance explained by wealth | `8-17` | % | window 8 to 17 | Table B8 row T15R4; App. D (P0261) | "the socioeconomic variance share in zhongkao scores (8%-17%, anchored to PISA B-S-J-Z)" | Source reports: 12.6% in B-S-J-Z (OECD average 12.0%) |
| 185 | Screen 4: pre-zhongkao tutoring top/bottom wealth-quartile ratio | `2.5-6.0` | ratio | window 2.5 to 6.0 | Table B8 row T15R5; App. D (P0261) | "its top-to-bottom wealth-quartile ratio (2.5-6.0)" | Source reports: 36.9% vs 9.3% (ratio 4.0) |
| 186 | Screen 5: local-demand ceiling | `<0.90` | ceiling | strictly below 0.90 | §4.3 (P0054); App. D (P0261); Note 2 (P0122) | "plus a local-demand ceiling below 0.90" | Called a 'local-demand screen < 0.9' in Note 2 |
| 187 | Synthetic cohort size per setting | `40,000` | pupils | - | §4.2 (P0045); Table B1 row T8R2 | "synthetic cohort of 40,000 pupils (verified at full city scale of 151,000 pupils in robustness checks)" | Listed as 'Design (scaled)' |
| 188 | Full city-scale cohort in robustness checks | `151,000` | pupils | - | §4.2 (P0045); Table E1 row T19R4 | "Ten fresh full-size cohorts (151,000 pupils) per setting" | - |
| 189 | Reported conventional fit statistic (R-squared / RMSE) | `None reported` | none | - | App. D; Table D1; Table E1 | "Every headline finding reports the median and 5th-95th percentile range across those 342 calibrated settings" | No R2, RMSE, or likelihood is printed anywhere; fit is reported only via Table D1 SD ratios and Table E1 checks |

## 15. Table D1: prior-to-calibrated identification diagnostic

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 190 | Prior-to-calibrated SD ratio: HOL_SHARE (senior-high holiday tutoring) | `0.37` | ratio | prior SD 0.159; calibrated SD 0.059 | Table D1 row T18R2 | "cross-sectional benchmarks strongly constrain senior-high holiday tutoring (SD ratio 0.37)" | Prior median 0.326 -> calibrated 0.133 |
| 191 | SD ratio: PRE_SHARE (pre-zhongkao tutoring base) | `0.81` | ratio | prior SD 0.116; calibrated SD 0.093 | Table D1 row T18R3 | "pre-gate tutoring share/slope (0.81-0.83)" | Prior median 0.401 -> 0.337 |
| 192 | SD ratio: PRE_SLOPE (pre-gate wealth slope) | `0.83` | ratio | prior SD 0.231; calibrated SD 0.191 | Table D1 row T18R4 | "pre-gate tutoring share/slope (0.81-0.83)" | Prior median 0.600 -> 0.619 |
| 193 | SD ratio: BAN_RED (Double Reduction cut) | `0.91` | ratio | prior SD 0.173; calibrated SD 0.158 | Table D1 row T18R5 | "BAN_RED (Double Reduction cut) \| 0.173 \| 0.158 \| 0.91" | Prior median 0.302 -> 0.366 |
| 194 | SD ratio: TAL_WEALTH (ability-wealth correlation) | `0.91` | ratio | prior SD 0.087; calibrated SD 0.079 | Table D1 row T18R6 | "TAL_WEALTH (ability-wealth correlation) \| 0.087 \| 0.079 \| 0.91" | Prior median 0.149 -> 0.160 |
| 195 | SD ratio: HOME (pre-15 home advantage) | `0.93` | ratio | prior SD 0.087; calibrated SD 0.080 | Table D1 row T18R7 | "shift HOME modestly upward (0.150 to 0.169, SD ratio 0.93)" | Prior median 0.150 -> 0.169 |
| 196 | SD ratio: DYN_COMP (dynamic compounding) | `0.97` | ratio | prior SD 0.288; calibrated SD 0.278 | Table D1 row T18R8 | "dynamic compounding (DYN_COMP 0.97) virtually unconstrained" | Prior median 0.502 -> 0.534 |
| 197 | SD ratio: PRE_EFF / POST_EFF (tutoring efficacy) | `0.97 / 0.98` | ratio | prior SD 0.043 / 0.029; calibrated 0.042 / 0.028 | Table D1 row T18R9 | "PRE_EFF / POST_EFF (tutoring efficacy) \| 0.043 / 0.029 \| 0.042 / 0.028 \| 0.97 / 0.98" | Medians 0.076 -> 0.072 and 0.050 -> 0.052 |
| 198 | SD ratio: BAN_GRAD (differential compliance) | `0.99` | ratio | prior SD 0.290; calibrated SD 0.288 | Table D1 row T18R10 | "compliance gradient (BAN_GRAD 0.99)" | Prior median 0.498 -> 0.435 |
| 199 | SD ratio: DECAY (senior-high fade-out) | `1.00` | ratio | prior SD 0.259; calibrated SD 0.260 | Table D1 row T18R11 | "leave senior-high fade-out (DECAY 1.00)" | Prior median 0.449 -> 0.472 |
| 200 | SD ratio: TEACH_ZONE (neighbourhood teachers) | `1.00` | ratio | prior SD 0.072; calibrated SD 0.072 | Table D1 row T18R12 | "neighbourhood teachers (TEACH_ZONE 1.00)" | Prior median 0.126 -> 0.122 |
| 201 | Headline T: prior -> calibrated | `1.67 -> 1.72` | ratio | - | Table D1 row T18R13 | "1.67 -> 1.72" | - |
| 202 | Headline S: prior -> calibrated | `1.049 -> 1.048` | ratio | - | Table D1 row T18R13 | "1.049 -> 1.048" | - |
| 203 | Headline S*: prior -> calibrated | `1.34 -> 1.36` | ratio | - | Table D1 row T18R13 | "1.34 -> 1.36" | - |

## 16. Table E1: verification and robustness checks

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 204 | Ten-cohort check: median able poorer rate (vs baseline 56.7) | `56.6` | % | - | Table E1 row T19R4 | "Median rates 56.6% and 82.8% (baseline 56.7% and 82.8%)" | Robustness re-estimate |
| 205 | Ten-cohort check: median able richer rate (vs baseline 82.8) | `82.8` | % | - | Table E1 row T19R4 | "Median rates 56.6% and 82.8% (baseline 56.7% and 82.8%)" | - |
| 206 | 216-real-campus check: median change in able poorer rate | `0.1` | pp | p5-p95: -1.6 to +1.9 | Table E1 row T19R5 | "Median change in able poorer rate: +0.1 pp (5-95%: -1.6 to +1.9)" | - |
| 207 | Lean analytic cross-check: share of cases where signs agree | `98` | % of 864 cases | - | Table E1 row T19R6 | "Signs agree in 98% of 864 cases; Lean verification passed" | - |

## 17. Institutional anchors carried into the model

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 208 | Zhongkao candidates | `149,479` | candidates | - | App. A (P0219); §3.3 (P0033) | "149,479 zhongkao candidates (31,652 non-local; 29,451 eligible for public senior highs" | - |
| 209 | Non-local hukou candidates | `31,652` | candidates | 21.2% of candidates | App. A (P0219); §3.3 (P0033) | "31,652 of 149,479 candidates (21.2%) lacked local hukou" | - |
| 210 | Non-local candidates eligible for public senior high | `29,451` | candidates | 19.7% | App. A (P0219); §3.3 (P0033) | "29,451 met the residence and schooling requirements to compete for designated public senior-high seats" | - |
| 211 | Public non-local cap on school admissions plans | `8-18` | % | range 8 to 18 | §3.3 (P0033); App. A (P0219) | "typically capped at 8% to 18% of school admissions plans" | 8-20% from 2027 per Table B3 |
| 212 | General academic senior-high seats planned | `101,720` | seats | - | App. A (P0219); §3.1 (P0027) | "101,720 general academic senior-high places" | - |
| 213 | Ordinary public seats | `77,242` | seats | 75.9% of plan | App. A (P0219); §3.1 (P0027) | "77,242 ordinary public seats" | - |
| 214 | Publicly funded seats inside private schools | `1,969` | seats | 1.9% of academic places | App. A (P0219); §3.1 (P0027) | "1,969 publicly funded seats hosted inside private schools (minban gongfeiban, 1.9% of academic places)" | - |
| 215 | Fee-charging private seats | `22,509` | seats | 22.1% of plan | App. A (P0219); §3.1 (P0027) | "22,509 fee-charging private seats" | - |
| 216 | Demonstration-school seats distributed by junior-school quota | `50` | % | - | §3.1 (P0027); App. A (P0219) | "half of demonstration-school seats are distributed through junior-school quotas (zhibiao)" | ZHIBIAO swept 0.30-0.60 |
| 217 | Elite senior highs' share of cohort | `10` | % of cohort | - | §3.1 (P0027); Table B3 row T10R6 | "between ordinary schools and elite provincial- and municipal-level demonstration schools (about 10% of the cohort)" | ELITE parameter = 0.10 |
| 218 | Dormitory bed capacity as share of planned places (boarding proxy) | `84.6` | % | - | §3.2 (P0031); §6.3 (P0096); Table B4 row T11R6 | "reported dormitory bed capacity equals roughly 84.6% of planned places" | BOARD_SHARE parameter = 0.846 |
| 219 | Dormitory beds / seats (public schools) | `62,167 / 73,515` | beds/seats | - | Table B4 row T11R6 | "Public: 62,167 beds / 73,515 seats; all 216 campuses: 92,738 / 104,584" | - |
| 220 | After-school provision coverage (2025) | `1.29 million pupils across 916 schools` | count | - | §3.2 (P0031) | "school-based after-school provision covering 1.29 million compulsory-stage students across 916 schools in 2025" | - |
| 221 | Exam reliability range cited for Chinese provincial exams | `0.67-0.73` | reliability | range 0.67 to 0.73 | §3.1 (P0028); Table B2 row T9R17 | "reliabilities in the range of 0.67 to 0.73 for individual subjects and composite scores" | - |
| 222 | Public senior-high tuition: unclassified / district / municipal / provincial | `1,880 / 2,068 / 2,162 / 2,350` | RMB/yr | - | §3.2 (P0030); Table A1 row T7R2 | "annual public senior-high tuition is 1,880 at unclassified schools, 2,068 at district-level schools, 2,162 at municipal-level schools, and 2,350 at provincial-level demonstration schools" | Guangzhou DRC, 30 Sep 2025 |
| 223 | Elite-school tuition premium over unclassified | `470` | RMB/yr | - | §3.2 (P0030) | "Attending an elite provincial school therefore adds only 470 per year in tuition over an unclassified public school" | - |
| 224 | Dormitory fees: standard no-AC / standard AC / apartment AC | `700 / 1,000 / 1,300` | RMB/yr | - | §3.2 (P0030); Table A1 row T7R3 | "Regulated annual dormitory fees range from 700 (standard room without air conditioning) to 1,000 (standard room with air conditioning) and 1,300 (air-conditioned student apartment)" | - |
| 225 | Combined tuition + air-conditioned boarding at a top public senior high | `3,350-3,650` | RMB/yr | range 3,350 to 3,650 | §3.2 (P0030) | "Combined tuition and air-conditioned boarding at a top public senior high school thus total 3,350 to 3,650 per year" | - |
| 226 | Disadvantaged-pupil tuition waiver paid to schools | `2,500` | RMB/pupil/yr | - | §3.2 (P0031); Table A1 row T7R4 | "compensated directly to schools at 2,500 per pupil annually" | Full exemption |
| 227 | Senior-high need-based grant average | `2,300` | RMB/yr | range 1,200-3,500 | §3.2 (P0031); Table A1 row T7R5 | "need-based grants averaging 2,300 per year (range 1,200 to 3,500)" | - |
| 228 | National Inspirational Scholarship | `6,000` | RMB | - | Table A1 row T7R6; §3.2 (P0031) | "National Inspirational Scholarships to 6,000" | - |
| 229 | National Scholarship | `10,000` | RMB | - | Table A1 row T7R6; §3.2 (P0031) | "National Scholarships to 10,000" | - |
| 230 | Three-person minimum living allowance (dibao), 2026 | `47,772` | RMB/yr | - | §5.5 para 2 (P0084); Table F3 row T22R6 | "Guangzhou's 2026 three-person minimum living allowance of 47,772" | - |
| 231 | Marginal low-income threshold | `71,658` | RMB/yr | - | §5.5 para 2 (P0084) | "the 71,658 marginal low-income threshold" | - |
| 232 | 2025 per-capita disposable income (calibration input) | `80,591` | RMB/yr | - | Table B1 row T8R6 | "2025 per-capita disposable income 80,591; 2026 mean ~ 84,356, log spread ~ 0.53, 2.22 persons/household -> median ~ 163,000" | Author's derivation of MED_INCOME |

## 18. Appendix B parameter registry, as printed (Tables B1-B8)

Appendix B prints the parameter registry as eight tables (B1-B8). Values and ranges below are transcribed from the paper's `Value` column; each entry carries its own unit inside the string (e.g. `0-0.15 SD`), so the unit column reads `as printed`. The `Note` column carries the paper's own `Status`/tier entry. Where the status says *Open guess* the parameter is one of the hatched inputs in Figure 4. The paper never lists which 42 of these inputs form the swept set (see gap G8).

| # | Item | Value | Unit | Interval / type | Location | Quote | Note |
|---|---|---|---|---|---|---|---|
| 233 | n (simulated pupils per setting) | `40,000 (151,000 in checks)` | as printed | - | Table B1 row T8R2 | "Simulated pupils per setting" | Design (scaled) |
| 234 | NONHUKOU (share without Guangzhou hukou) | `0.10-0.40` | as printed | range 0.10 to 0.40 | Table B1 row T8R3 | "Share without Guangzhou hukou" | Open guess; official anchor found |
| 235 | NH_WEALTH (lower mean log wealth of non-local families) | `-0.6 to 0` | as printed | range -0.6 to 0 | Table B1 row T8R4 | "Lower mean log wealth of non-local families" | Open guess |
| 236 | SEG (neighbourhood clustering of family wealth) | `0.6` | as printed | - | Table B1 row T8R5 | "Neighbourhood clustering of family wealth" | Open guess |
| 237 | MED_INCOME (median household income) | `163,000 RMB/yr` | as printed | - | Table B1 row T8R6 | "Median household income" | Official statistic + derivation |
| 238 | INC_SIGMA (spread of log household income) | `0.48-0.58` | as printed | range 0.48 to 0.58 | Table B1 row T8R7 | "Spread of log household income" | Official statistic + derivation |
| 239 | TAL_WEALTH (link between starting ability and wealth) | `0-0.3` | as printed | range 0 to 0.3 | Table B1 row T8R8 | "Link between starting ability and wealth" | Open guess; fit 'slight' |
| 240 | NH_TALENT (non-local lower wealth lowers ability) | `No` | as printed | - | Table B1 row T8R9 | "Whether non-local lower wealth lowers ability" | Design; code default on, main design off |
| 241 | N_JUNIOR, JR_CLASSES (junior schools; classes per school) | `300; 6` | as printed | - | Table B1 row T8R10 | "Junior schools; classes per school" | Design / stylised |
| 242 | HOME (home contribution to skill at 15) | `0-0.3` | as printed | range 0 to 0.3 | Table B2 row T9R2 | "Home contribution to skill at 15 (SD per SD of wealth)" | Literature-bounded ceiling; direct home share unmeasured |
| 243 | TEACH_SD (spread of junior-teacher quality) | `0.15-0.45 SD` | as printed | range 0.15 to 0.45 SD | Table B2 row T9R3 | "Spread of junior-teacher quality" | Literature-motivated |
| 244 | TEACH_ZONE (better junior teachers in richer neighbourhoods) | `0-0.25` | as printed | range 0 to 0.25 | Table B2 row T9R4 | "Better junior teachers in richer neighbourhoods" | Direction from literature; size open guess |
| 245 | MINBAN_PEN (weaker teaching in private junior schools) | `0-0.3 SD` | as printed | range 0 to 0.3 SD | Table B2 row T9R5 | "Weaker teaching in private junior schools" | Open guess |
| 246 | KG_SHARE (share in fee-charging kindergartens) | `0.0874` | as printed | - | Table B2 row T9R6 | "Share of children in fee-charging kindergartens" | Official statistic |
| 247 | KG_EFF (premium-kindergarten advantage at 15) | `0-0.10 SD` | as printed | range 0 to 0.10 SD | Table B2 row T9R7 | "Premium-kindergarten advantage remaining at 15" | Literature bounds; persistence to 15 open guess |
| 248 | KG_ACC_SHARE (poorest share lacking quality preschool) | `0.10` | as printed | - | Table B2 row T9R8 | "Poorest share lacking quality preschool" | Open guess |
| 249 | KG_ACC_GAP (skill lost by 15 from lack of quality preschool) | `0-0.05 SD` | as printed | range 0 to 0.05 SD | Table B2 row T9R9 | "Skill lost by age 15 from lack of quality preschool" | Open guess |
| 250 | PRE_SHARE (pre-zhongkao tutoring demand without restriction) | `0.2-0.6` | as printed | range 0.2 to 0.6 | Table B2 row T9R10 | "Pre-zhongkao tutoring demand without restriction" | Literature + informant; fit 'some' |
| 251 | PRE_SLOPE (wealth gradient of pre-zhongkao tutoring demand) | `0.2-1.0` | as printed | range 0.2 to 1.0; calibration median 0.62, p5-p95 0.25-0.88 | Table B2 row T9R11 | "Wealth gradient of pre-zhongkao tutoring demand" | Literature (fit target) |
| 252 | BAN_RED (cut in pre-zhongkao tutoring from 2021 restriction) | `0-0.6` | as printed | range 0 to 0.6 | Table B2 row T9R12 | "Cut in pre-zhongkao tutoring from 2021 restriction" | Rule (existence); size open guess |
| 253 | BAN_GRAD (greater compliance among poorer families) | `0-1` | as printed | range 0 to 1 | Table B2 row T9R13 | "Greater compliance among poorer families" | Literature-motivated guess |
| 254 | PRE_EFF (zhongkao score gain from tutoring) | `0-0.15 SD` | as printed | range 0 to 0.15 SD; doubled to 0-0.30 in ceiling test | Table B2 row T9R14 | "Zhongkao score gain from tutoring" | Literature |
| 255 | TUT_TAL_SLOPE (tutoring helping abler pupils more) | `0-1` | as printed | range 0 to 1 | Table B2 row T9R15 | "Tutoring helping abler pupils more" | Literature-motivated guess |
| 256 | EFF_SLOPE (richer families buying more effective tutoring) | `0 (0.5, 0.75 in checks)` | as printed | - | Table B2 row T9R16 | "Richer families buying more effective tutoring" | Literature-motivated |
| 257 | NOISE (examination-day luck) | `0.25-0.5 SD` | as printed | range 0.25 to 0.5 SD | Table B2 row T9R17 | "Examination-day luck" | Open guess |
| 258 | ACAD (share of cohort receiving a public academic seat) | `0.45-0.70` | as printed | range 0.45 to 0.70 | Table B3 row T10R2 | "Share of cohort receiving a public academic seat" | Rule (range wider than rule) |
| 259 | QUOTA (cap on public seats for non-local pupils) | `0.08-0.20` | as printed | range 0.08 to 0.20 | Table B3 row T10R3 | "Cap on public seats for non-local pupils" | Rule; 8-18% in 2026, 8-20% from 2027 |
| 260 | PRIVATE_COST (annual tuition for a private academic seat) | `75,000 RMB` | as printed | - | Table B3 row T10R4 | "Annual tuition for a private academic seat" | Informant/secondary |
| 261 | AFFORD (max share of income spent on private seat) | `0.40` | as printed | - | Table B3 row T10R5 | "Max share of income spent on private seat" | Open guess |
| 262 | ELITE (share of cohort in elite senior highs) | `0.10` | as printed | - | Table B3 row T10R6 | "Share of cohort in elite senior highs" | Rule-anchored definition |
| 263 | ZHIBIAO (share of elite seats in junior-school quotas) | `0.30-0.60` | as printed | range 0.30 to 0.60 | Table B3 row T10R7 | "Share of elite seats in junior-school quotas" | Rule; at least 50% at applicable schools |
| 264 | ZB_FLOOR (minimum score floor for a quota seat) | `Top 20-40%` | as printed | range top 20% to top 40% | Table B3 row T10R8 | "Minimum score floor for a quota seat" | Rule (formula official, approximated) |
| 265 | N_HS, HS_CLASS (public senior highs; class size) | `60; 50` | as printed | - | Table B3 row T10R9 | "Public senior highs; class size" | Design / stylised |
| 266 | SCHOOL_VA (value added by regular senior high) | `0-0.5 SD` | as printed | range 0 to 0.5 SD | Table B3 row T10R10 | "Value added by regular senior high (elite: 2x)" | Literature-motivated (widened) |
| 267 | TOP_BAND (share of each school in top class band) | `1/8` | as printed | - | Table B3 row T10R11 | "Share of each school in top class band" | Open guess |
| 268 | TOP_TEACH, PEER (teaching and peer premium of top band) | `0.1-0.35 each` | as printed | range 0.1 to 0.35 each | Table B3 row T10R12 | "Teaching and peer premium of top band" | Literature |
| 269 | DECAY (share of teacher/tutoring head start fading) | `0-0.9` | as printed | range 0 to 0.9 | Table B4 row T11R2 | "Share of teacher and tutoring head start fading by senior high" | Literature at one end; no Chinese estimate |
| 270 | HOME_FADE_RATIO (home fade as fraction of DECAY) | `0-1` | as printed | range 0 to 1 | Table B4 row T11R3 | "Home fade as a fraction of DECAY" | Open guess |
| 271 | HOME_HS (continuing home help for day pupils) | `0-1` | as printed | range 0 to 1 | Table B4 row T11R4 | "Continuing home help for day pupils" | Open guess |
| 272 | BOARD_HOME (boarders' weekday home help relative to day pupils) | `0-0.5` | as printed | range 0 to 0.5 | Table B4 row T11R5 | "Boarders' weekday home help relative to day pupils" | Open guess |
| 273 | BOARD_SHARE (share of academic pupils who board) | `0.846` | as printed | - | Table B4 row T11R6 | "Share of academic pupils who board" | Rule (capacity, not occupancy); 84.6% |
| 274 | GROW (senior-high learning) | `0.25-0.75` | as printed | range 0.25 to 0.75 | Table B4 row T11R7 | "Senior-high learning" | Open guess |
| 275 | DYN_COMP (weight on age-15 skill in senior-high growth) | `0-1` | as printed | range 0 to 1 | Table B4 row T11R8 | "Weight on age-15 skill in senior-high growth" | Open guess |
| 276 | N_WEIGHT (learning from non-cognitive habits) | `0 (0-0.2 extension)` | as printed | range 0 to 0.2 in extension | Table B4 row T11R9 | "Learning from non-cognitive habits" | Open guess |
| 277 | HS_TEACH_SD (spread of senior-high teacher quality) | `= TEACH_SD` | as printed | - | Table B4 row T11R10 | "Spread of senior-high teacher quality" | Design |
| 278 | REBAND, REBAND_PERF (senior-2 class re-sorting; weight on recent results) | `On; 0-0.5` | as printed | weight range 0 to 0.5 | Table B5 row T12R2 | "Senior-2 class re-sorting; weight on recent results" | Informant |
| 279 | TERM_SHARE (term-time tutoring among boarders; day pupils x3) | `0.02-0.15` | as printed | range 0.02 to 0.15 | Table B5 row T12R3 | "Term-time tutoring among boarders (day pupils x3)" | Informant; fit 'some' |
| 280 | HOL_SHARE (holiday tutoring participation) | `0.05-0.60` | as printed | range 0.05 to 0.60 | Table B5 row T12R4 | "Holiday tutoring participation" | Literature; fit 'strong (39% of prior width)' |
| 281 | INSURE (extra tutoring when child trails family wealth rank) | `0-2` | as printed | range 0 to 2 | Table B5 row T12R5 | "Extra tutoring when child trails family wealth rank" | Informant |
| 282 | RHO_DEMAND (peer-driven tutoring demand) | `0-1` | as printed | range 0 to 1 | Table B5 row T12R6 | "Peer-driven tutoring demand" | Open guess; fit 'some' |
| 283 | POST_EFF (gaokao gain per term or holiday of tutoring) | `0-0.10 SD` | as printed | range 0 to 0.10 SD; doubled to 0-0.20 in ceiling test | Table B5 row T12R7 | "Gaokao gain per term or holiday of tutoring" | Literature |
| 284 | FT_SHARE (share in full-time private preparation) | `0-0.05` | as printed | range 0 to 0.05 | Table B5 row T12R8 | "Share in full-time private preparation" | Informant; 'about 5% (denominator unclear)' |
| 285 | FT_COST (annual cost of full-time preparation) | `140,000 RMB` | as printed | - | Table B5 row T12R9 | "Annual cost of full-time preparation" | Informant |
| 286 | FT_EFF (score gain or loss from full-time preparation) | `-0.2 to +0.3 SD` | as printed | range -0.2 to +0.3 SD | Table B5 row T12R10 | "Score gain or loss from full-time preparation" | Open guess |
| 287 | ART_SHARE, ART_BONUS (art-exam route share; score advantage) | `0-0.06; 0.3-1.2 SD` | as printed | range 0 to 0.06; 0.3 to 1.2 SD | Table B6 row T13R2 | "Art-exam route share; score advantage" | Informant; seat anchor |
| 288 | HK_SHARE, HK_BONUS (HK/Macau/Taiwan share; advantage) | `0-0.02; 0.5-1.5 SD` | as printed | range 0 to 0.02; 0.5 to 1.5 SD | Table B6 row T13R3 | "HK/Macau/Taiwan joint-exam share; advantage" | Informant |
| 289 | Selective places (fairness-test target) | `Top 10% of cohort` | as printed | - | Table B6 row T13R4 | "Fairness-test target" | Design |
| 290 | QF_CUT, QF_BASIS (quality floor for cheap tutoring) | `0-0.4` | as printed | range 0 to 0.4 | Table B7 row T14R2 | "Quality floor below which cheap tutoring teaches nothing (by wealth or ability)" | Extension; off in baseline |
| 291 | BOARD_LAG (delayed boarding gains for able poorer pupils) | `0-0.15 SD` | as printed | range 0 to 0.15 SD | Table B7 row T14R3 | "Delayed boarding gains for able poorer pupils" | Extension; off in baseline |
| 292 | COMP_INV (skill at 15 raising productivity of later inputs) | `As drawn` | as printed | - | Table B7 row T14R4 | "Skill at 15 raising productivity of senior-high teaching and tutoring" | Extension; off in baseline |
| 293 | BOARD_FADE (boarder's home head start fades at least as fast) | `On/off` | as printed | - | Table B7 row T14R5 | "Boarder's home head start fades at least as fast as school gains" | Stress test |
| 294 | BOARD_PEER (boarders' top-band peer premium multiplier) | `0.5, 1.0` | as printed | - | Table B7 row T14R6 | "Boarders' top-band peer premium multiplied by 1 + value" | Stress test |
| 295 | COMP_EFF (post-15 compensating gain for poorer pupils) | `0.05-0.5 SD` | as printed | range 0.05 to 0.5 SD | Table B7 row T14R7 | "Post-15 compensating gain for poorer pupils: value x (1 - wealth rank) SD" | Stress test; open guess |
| 296 | BLOCK_ABOVE, ELITE_BUY, ZONE_ADMIT (policy levers) | `Off` | as printed | - | Table B7 row T14R8 | "Policy levers for alternative systems" | Design |

## 19. Items the brief asked for that are NOT printed in this build

These are left as explicit "not printed" entries so the comparison table does not
acquire phantom baseline cells. Each statement below was checked against the full
document body, all 25 tables, and all 4 figures.

| # | Requested item | Status in this document |
|---|---|---|
| G1 | Shapley shares for **T**, **S**, **S\*** separately | **Not printed.** The exact Shapley decomposition exists only for the *able-pupil admission gap* (Table F1, six mechanisms + a 2.02 pp residual from inputs outside the six). No Shapley partition is reported for T, S or S*. |
| G2 | Selective cut-off table with poor40, rich40, gap, T, S, S\* | **No table exists.** Appendix F4 (P0279) is prose only and prints just the gap and T: 28 pp / T=2.17 (top 5%), 26 pp / T=1.73 (10%), 16 pp / T=1.46 (15%), 9 pp / T=1.29 (20%). No poor40 rate, rich40 rate, S or S\* value per cut-off is printed; S and S\* are only asserted to stay above 1. |
| G3 | Sobol top-10 for **T** | **Top 6 only** (Table 4, rows T4R2-T4R7). No T figure exists. |
| G4 | Sobol top-10 for **S\*** | **Not printed at all.** No table, no figure, no prose ranking for S\*. |
| G5 | Sobol top-10 for **S** | Present, but **only as a figure image** (Figure 4). Table 4 gives the top 6 in text; ranks 7-10 (7.5, 6.5, 6.4, 5.0%) were read off the image. |
| G6 | Routes-off results | **Prose only** (§5.5, P0083): S falls by 0.07 and able poorer placement rises +3.0 pp in 99% of settings. `final_noroutes.py` is named in Appendix G1 but no routes-off table is printed. |
| G7 | Conventional fit statistic (R-squared, RMSE, likelihood, AIC) | **None reported anywhere.** Fit is evidenced only by the four screening windows (Table B8), the Table D1 prior/calibrated SD ratios, and the Table E1 verification checks. |
| G8 | The 42 uncertain inputs, enumerated | **Never enumerated as a list of 42.** Appendix B prints ~57 parameter rows across Tables B1-B7 (some rows bundle 2-3 inputs) plus 4 targets in B8. The specific 42 swept inputs can only be inferred, not read off. |
| G9 | Separate Shapley shares for pre-15 vs post-15 tutoring | **Not split.** Table F1 reports one combined "Private tutoring (pre + post)" line at 9.1% / +2.17 pp. |
| G10 | A labelled "interaction remainder" in the Shapley table | **Not labelled as interaction.** The 2.02 pp is described as what "remain[s] from background inputs outside the six" — a residual for outside-six inputs, not an interaction term between the six. |
| G11 | Boarding's effect as a policy counterfactual | Printed twice with different framings: +1.010 pp median to remove boarding (Table F2, all-day vs base) and "roughly 1.0 to 1.2 percentage points" in prose (P0083), with the gap moving 25.72 -> 26.93 pp. |
| G12 | Zone-teacher / kindergarten one-at-a-time removal | Table F1 prints a dash (—) for these two mechanisms in the one-at-a-time column; only the Shapley values exist. |

### Two internal numeric inconsistencies to carry into the comparison table

| Item | Value A | Value B | Where |
|---|---|---|---|
| Equal-ability ratio T at the top-10% cut-off | 1.72 (main text, Table 3, §1, §8, Table D1) | 1.73 (cut-off sweep, App. F4 P0279) | The sweep restates T at the *same* 10% cut-off as the main result but prints 1.73 |
| Tutoring-removal effect on the 40/40 gap | 0.62 pp (prose, P0083) | 0.622 pp median / 0.707 pp mean (Table F2 row T21R7) | Prose rounds the paired median; sign convention is negative in the table |

## 20. Baseline integrity checks run

| Check | Result |
|---|---|
| SHA-256 of the input docx | `149a98036c6cd1f010725acfe5bf83054d040d1b117ad8eecbc437583b16b08a` — matches the manifest baseline |
| Paragraph objects iterated | 292 |
| Table objects iterated | 25 (all real `w:tbl` tables; none is an image) |
| Tables found by direct `doc.tables` | 25 — agrees with the body walk, so no table was skipped |
| Inline figures | 4 embedded PNGs (Figures 1-4) |
| Footnotes / endnotes / text boxes | None (no footnotes part in the package; only `footer1.xml`) |
| Files written under /tmp/gzhandoff | None. Input was opened read-only; figures were extracted to the workspace |

Figure notice: Figure 1 is a workflow diagram with no data. Figures 2, 3 and 4 are
chart **images**, not tables. Every value taken from them is flagged
`READ FROM FIGURE IMAGE` in the `notes` column, and the figures' own printed
labels were transcribed verbatim rather than re-derived from bar heights.

