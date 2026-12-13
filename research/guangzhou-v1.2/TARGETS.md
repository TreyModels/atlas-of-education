# Real-world targets for the Guangzhou model, v1.3 (locked 13 Dec 2026, before the full run)

Design (Trey, 13 Dec 2026): many worlds, each made to look as much like the real world as possible.
Things the data pin down directly are CALIBRATED in every world (solved, so no world is lost on them).
Things the model has to produce are FILTERS (a world outside the band is dropped).
HOLDOUTS are reported after the kept set is fixed. Bands are descriptive. Code: `research/guangzhou-v1.3/run_v13.py`.

## 1. What each source measures and what it maps to

| Source | What it counts | Maps to |
|---|---|---|
| CFPS child proxy `wt1` "attends a tutoring class" | any class, last term-time month | not used directly |
| CFPS `wt2`/`wt3`/`wt8` (school-course tutoring, competition, home tutor), asked of everyone 2020/2022 | ACADEMIC tutoring, term-time month | model pre-exam tutoring (calibrated) |
| CFPS `wt4`-`wt6` (arts, mind development, parent-child) | non-academic classes | not in the model |
| Yang (2026) 0.678 / 0.375 | any tutoring spending in 12 months OR wt1 (holidays and non-academic included) | not a target; reported as "Yang's world" (lit_grid) |
| CIEFR, Wei (2026) | academic tutoring, 2017 (pre-ban) and 2025 | calibration range |
| Liu et al. (2024) | academic tutoring, one Guangzhou school, post-ban | calibration range |
| Tutoring-effect literature, Yang's implied effect | causal effect | swept (effect grid), not filtered |

Model incomes are an exact function of wealth; survey incomes are noisy. Every model statistic compared with a
survey gradient is computed on a SURVEY INCOME = reliability x z(log wealth) + noise, reliability tied to the ratio source (below).

## 2. Calibrated in every world (target drawn uniformly from the data range, stream 43)

| Target | Range | Sources |
|---|---|---|
| Academic pre-exam take-up, no ban | 0.25-0.40 | CFPS 2020 academic 0.251; CIEFR 2017 0.381 |
| Same, with the ban (model base year) | 0.18-0.23 | CFPS Guangdong 2022 0.180; Liu 0.1975; CIEFR 2025 0.201; CFPS national 2022 0.224 |
| Top/bottom survey-income quartile ratio, with ban, tied to its source | CFPS: 2.0-2.4 with reliability 0.60-0.85; CIEFR: 3.5-4.5 with reliability 0.80-0.95 (each half of worlds) | CFPS 2022 2.16; CIEFR 2025 3.97 |
| Class-rank ratio, top 55% / bottom 7.5% (CFPS answer shares) | 1.8-2.3 | CFPS 2022 1.84; 2020 2.24 |
| Senior-high tutoring among academic pupils (term or holiday) | 0.33-0.50 | CFPS 2020/22 academic 0.34-0.35, any 0.44-0.49; Wei 2024 0.396 |

Solved per world: pre-exam level, wealth slope, skill-rank selection, ban size; senior-high term and holiday shares
scaled together. Worlds whose calibration cannot be met are counted and reported, not hidden.

## 3. Filters

| Filter | Band | Source |
|---|---|---|
| Local demand for academic places | < 0.9 | v1 |
| Share of zhongkao variance explained by wealth (R2) | 0.08-0.17 | v1 |
| Academic-senior-high gap, top 40% vs bottom 40% survey income, LOCAL-HUKOU pupils | -0.008 to 0.156 | CFPS ordinary senior high (or college) among 16-18s who have left junior high, national: 2020 0.068 (SE 0.057), 2022 0.079 (SE 0.059); pooled 0.074 +/- 2 SE. Borrowed national. All-pupil gap (incl. migrant barrier) reported, not filtered |

Skill gap at 15 by survey income is reported, not filtered (blind review: it is implied by the R2 filter).
Decomposition and effect grid are computed for every world passing R2, so the track band can be varied afterwards.

## 4. Holdouts (not used to keep worlds)

- Boarding: the model has no income selection into boarding, so CFPS's -0.19 (poorer board more) is a known gap, not a test.
- Rich/poor tutoring gap on true wealth vs survey income (attenuation size).
- Paper C: survey-style regression vs true effect, now with push-ahead selection.
- v1's 342 worlds: how many are also kept here.

## 5. Swept and reported over

Tutoring effect 0.05-1.5 (v1 units; 1.5 = Yang's implied level) on every kept world. One-to-one ghost seats
(about ¥1m a year, about 0.1% of families) are a footnote; small-class ghost seats stay as v1 (0-5%).
