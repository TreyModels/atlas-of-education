# Model income vs official Guangzhou income (4 Dec 2026)

Source pack: `INCOME_EVIDENCE.md` (this folder; Trey, 4 Dec 2026). Official anchors are labelled [OFFICIAL] there; 2026 shapes are [ESTIMATE].

## What the model assumes (gz_v5.py, commit cfed86f)
- Line 101: `income = MED_INCOME * exp(0.7 * logw)`, `MED_INCOME = 200,000` (line 23), household yuan/yr. Status in PARAMETER_PROVENANCE.md: "Guess / design choice".
- Spread 0.7 in log income → lognormal Gini **≈0.38**.
- Income is used only in three affordability rules: private place (75k < 0.40 × income, lines 154/162), full-time route (140k < 0.50 × income, line 299), and the one-to-one check in `sorting/sorting_losses.py` (1.2m < 0.50 × income).

## What the official data say
- All-resident per-capita disposable income 2026 (estimate from 2026 Q1–Q3 official growth): mean 84,356; Gini ≈0.29 (survey, lower bound; true plausibly 0.30–0.33). Lognormal σ ≈ 0.53 (0.58 at Gini 0.32).
- Household size 2.22 (7th census) → household median ≈ **163,000** (vs model 200,000).

## Rough effect (lognormal approximation, cohort families ≈ all households)
| Rule | Share able to pay, model | Share able to pay, official-calibrated |
|---|---|---|
| Private place, 75k < 40% income | ≈54% | ≈40% |
| Full-time route, 140k < 50% income | ≈32% | ≈15% |
| One-to-one, 1.2m < 50% income | ≈0.02% | ≈0 (survey misses the top; Hurun: 298,000 Guangdong households hold ¥10m+) |

So the model is about twice as generous on affordability as the official distribution. The one-to-one conclusion (almost nobody can pay from income) holds either way; at that level it is a wealth question, not an income one.

## Proposed model change (not yet made; needs Trey's go-ahead, Claude writes the code)
Revision 2.5 calibration: `MED_INCOME` ≈ 163,000 and the log spread 0.53 (range 0.48–0.58 for the survey-to-true Gini band), replacing the 0.7 constant with a parameter `INC_SIGMA`. Then refit (20,480 draws) and rerun `sorting_losses.py`. Caveats: families with a 15-year-old are not the average household; non-hukou families (21% of zhongkao candidates) are poorer than the survey suggests (renters, §7.7 of the pack).
