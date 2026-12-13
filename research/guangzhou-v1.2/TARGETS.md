# Real-world filters for the Guangzhou model (draft, 13 Dec 2026)

Design (Trey, 13 Dec 2026): draw many worlds, sweep the disputed inputs, keep the worlds that look like the real world
on many independent things, and report how much each filter narrows the answer and where filters disagree.
Bands are descriptive, not tests. This table is fixed and posted to the Bridge BEFORE the run it grades.

Roles: **filter** = a world outside the band is dropped. **bound** = one-sided limit. **holdout** = not used to
filter; checked afterwards to see whether the kept worlds predict it. **sweep** = an input we vary and report over,
not a filter.

## 1. What each source measures, and what in the model it maps to

| Source | What it actually counts | Years | Maps to in the model |
|---|---|---|---|
| CFPS child proxy `wt1` (Yang 2026 uses it) | Any out-of-school class, academic OR skill (art, music, sport), most recent term-time month; Yang also counts any tutoring spending in the past 12 months | 2020 mostly pre-ban; 2022 post-ban | Academic tutoring + non-academic classes. The model has no non-academic classes, so CFPS LEVELS are an upper bound on model tutoring; CFPS SHAPES (rich vs poor) are a filter |
| CIEFR, Wei (2026) | Academic-subject tutoring | 2017 (pre-ban), 2025 (post-ban), national | Model pre-exam tutoring, before and after the ban |
| Liu et al. (2024) | Academic tutoring, one Guangzhou school | post-ban | Model pre-exam tutoring after the ban (local anchor) |
| Guangzhou official enrolment plans | Seats (academic, elite, boarding beds) | 2026 | Fixed inputs, not filters |
| Tutoring-effect literature | Causal effect of tutoring on scores | various | Sweep (true effect), not a filter |
| Yang (2026) calibration | Implied effect about 1.5 SD at typical spend | CFPS national | Top of the effect sweep, labelled "Yang's world" |

CFPS geography rule, fixed in advance: Guangdong urban if the cell has at least 100 children, else Guangdong, else
national; always labelled ("borrowed national" when national).

## 2. Filters, bounds and holdouts

| # | What | Real-world value | Band | Role | Model quantity |
|---|---|---|---|---|---|
| T1 | Academic tutoring after the ban, ages 12-15 | 0.20 (Liu 2024: 0.1975; CIEFR 2025: 0.201) | 0.15-0.25 | filter (main world) | pre-exam tutoring share, ban on |
| T2 | Academic tutoring before the ban | 0.381 (CIEFR 2017) | 0.30-0.45 | filter (main world) | pre-exam tutoring share, ban off |
| T3 | Rich-to-poor ratio of academic tutoring, top vs bottom quartile | 3.97 (CIEFR 2025) | 2.5-6.0 | filter (v1's window) | pre-exam quartile ratio, ban on |
| T4 | Any-class participation, CFPS 2020, ages 12-15 | 0.695 national, 0.698 Guangdong | model academic no-ban <= CFPS | bound | pre-exam tutoring share, ban off |
| T5 | Rich-minus-poor participation, top 40% vs bottom 40% income, CFPS 2020 | 0.243 national 12-15 | CFPS +/- 2 SE (SE from the new script) | filter (shape) | same statistic on model pre-exam tutoring, ban off |
| T6 | Senior-high tutoring share | v1 window | 0.20-0.40 | filter (v1's) | term + holiday share among academic pupils |
| H1 | Share of zhongkao variance explained by home background | v1 window | 0.08-0.17 | filter (v1's) | R2 of zhongkao on wealth |
| H2 | Test-score gap, top 40% vs bottom 40% income, ages 12-15 (CFPS cognitive tests) | from new script | +/- 2 SE | filter | skill at 15 by wealth, in SD units |
| S1 | Academic senior high vs vocational/out of school, top 40% vs bottom 40% income, ages 16-18 (CFPS) | from new script | +/- 2 SE | filter | academic-track share by wealth |
| S2 | Boarding at senior high, by income (CFPS, if the item exists) | from new script | +/- 2 SE | holdout | boarder share by wealth |
| U1 | Bachelor's entry by income, ages 19-22 (CFPS) | from new script | shape only: ratio top/bottom | holdout | uni (top 10% of cohort) by wealth. Level not comparable: the model's uni is the top 10% |
| C1 | Tutoring by the child's class rank (CFPS): do pupils who are behind tutor more? | from new script | sign and rough size | holdout | pre-exam tutoring by skill rank, within wealth group |

## 3. Swept, not filtered

| What | Range | Why |
|---|---|---|
| True tutoring effect (pre-exam) | 0 to 1.5 (v1 units; 1.5 = Yang's implied level) | The literature disagrees; filters barely identify it, so report over it |
| Which participation world | academic (T1-T3) vs CFPS any-class (Yang's world) | They measure different things; report both |
| Taste spread (families choosing) | log sd 0-4 | Needed to match the rich-poor shape |
| Small-class ghost-seat share | 0-5% (informant) | One-to-one ghost seats (about ¥1m a year) affect about 0.1% of families: footnote only |

## 4. Reporting

For each filter: how many worlds it removes alone, how many after all others, and which inputs it pins down.
Disagreements (no world passes two filters together) are reported as findings, not tuned away.
Holdouts are checked once, after the kept set is fixed.
