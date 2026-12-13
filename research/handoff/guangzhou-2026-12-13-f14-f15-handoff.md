# Handoff: Guangzhou F14 / F14r / F15 paper edits (13 Dec 2026, Claude)

**State.** The circulation versions of the three Guangzhou papers are updated as Word tracked changes. Astra (ChatGPT)
reviewed them and said: circulate this version, keep v1.4 parked, no further compute. Reviews from others are now
coming in. All files are committed loose on branch `claude/guangzhou-v2`; no zips are needed.

## Where everything is

| What | Path |
|---|---|
| **Current papers** (tracked; reject-all restores the originals exactly) | `research/guangzhou-final/f15_papers/out/2026{a,b,c}_tracked.docx` |
| Changelogs (every number traced to its source) | `research/guangzhou-final/f15_papers/out/2026{a,b,c}_CHANGELOG.md` |
| Number verification, rounds 1 and 2 | `research/guangzhou-final/f15_papers/out/VERIFY_NUMBERS.md` |
| Originals as circulated (the F13 package) | `research/guangzhou-final/f15_papers/originals/` (the Supplement zips are also unpacked) |
| Brief given to the editors | `research/guangzhou-final/f15_papers/BRIEF.md` |
| Yang assessment / independent review / adjudication | `research/guangzhou-final/f15_papers/out/YANG_{ASSESSMENT,REVIEW_independent,ADJUDICATION}.md` |
| CFPS check of Yang's imputation rule (aggregate only) | `research/guangzhou-final/f15_papers/yang_check/` |
| Figure 3 of 2026c (F14r) | `research/guangzhou-final/f15_papers/figure/` (script, PNG, plotted data) |
| F14: spec, results, run-level CSVs | `research/guangzhou-final/f14/` (`f14_ab.csv`, `f14_c.csv`, `RESULTS_F14.md`) |
| F14r: spec, results, CSV, modified model | `research/guangzhou-final/f14r/` (`f14r.csv`, `gz_v5r.py`, `RESULTS_F14R.md`) |
| CFPS aggregate export (2016/2020/2022, bootstrap SEs) | `research/guangzhou-v1.4/cfps/cfps_export_v14.json` |
| Parked v1.4 recalibration plan and reviews | `research/guangzhou-v1.4/` |

Bridge attachments: F14 results `f2456a9f…`, F14r `7422dd27…`, F15 v2 zip `e74b9e28…` (same content as these files).

## Key findings (evidence first; medians over the 342 frozen settings)

- **The headline gap** (able rich vs able poor, top-university entry) is about 25 points.
  - The median paired change is under 1 point for tutoring effects of 0-0.15 SD.
  - At 1.0-1.5 SD it is about 32 points.
  - Under the best-fitting remedial rules it is 25-28 points.
- **Ranking of causes:** home 63%, teachers 19%, tutoring 5%, as shares of the six-mechanism explained gap.
  - Tutoring passes teachers at about 0.3 SD (in half of settings).
  - Tutoring passes home in at most 42% of settings, even at 1.5 SD.
- **Comparison with CFPS (national, not Guangzhou), with nothing retuned:**
  - Tutoring levels match.
  - The Q4/Q1 take-up ratio under the ban is too steep: 3.9 vs 2.2.
  - **The academic-track wealth gradient is about 3.5 times the national figure** (2.8-4.1); no setting is within 2 SE. This is the biggest open vulnerability.
- **F14r.** Remedial purchasing makes effects up to about 0.6 SD compatible with the CFPS class-rank pattern.
  - Regressions then understate the true effect by 0.15 SD at an effect of 0.15 SD, and by 0.4-0.7 SD at larger effects.
  - Bottom suppression at zero effect fits best of all (loss 0.68).
  - No formal rejection threshold exists for the loss.
- **Yang (2026).** His 2020 participation figure of 67.8% very probably comes from his own fill-in rule. The rule sets tutoring spend to total minus school spending where 2020 CFPS skipped the question for non-attenders.
  - Our run of his rule: 70% for 2020, 37% for 2022.
  - Strict definition: 35.5% and 39.7%.
  - The mechanism is confirmed. That it produced his exact figure is "probable, near confirmed", because his Figure 1 script is not in the supplement.
  - Word it collegially.

## Open items

1. Trey must open each docx in Word once. No word processor was available here, so the layout and Figure 3 were never seen rendered.
2. Incoming reviews: triage them against the changelogs. Astra advised no further compute before circulation.
3. Next empirical question, after circulation: Guangzhou academic-track entry by household resources.
4. Possible short methods note on the Yang imputation issue. Keep it out of the Guangzhou papers beyond what is there now.
5. AutoDL: instances 816 and 745 are both shut down. 816's GPU was released, so it may not restart; 745 worked.

## Standing rules (from Trey; do not paraphrase further)

- CFPS: aggregate-only scripts on the Mac. Never print or copy individual rows; minimum cell 30. Subagents never open ~/Downloads or run cfps_* scripts.
- Model runs go on AutoDL only, never on the Mac.
- Plain English, no em dashes, pass/fail bands described only.
- Never push to main. Use the Bridge for handoffs.
- Before running anything substantive, have a fresh Opus blind-review it.
