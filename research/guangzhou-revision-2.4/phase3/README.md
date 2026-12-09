# Phase 3: legacy figures rerun on the current model

Spec item (bridge d77ea0c6, must-fix 4): "rerun the 216-campus, class-reassignment and household-choice modules under the current
switches, or move legacy Figures 5 and 6 to an archive appendix, so every main-text figure comes from the same codebase."

| Legacy item in Revision 2.3 | Old source | Here |
|---|---|---|
| Figure 6: class reassignment, bundled vs controlled | principal 1.4 design (150 settings) | **Rerun** on all 735 accepted fitted settings: `legacy_rerun.py` |
| 216-campus check (Section 7.5) | principal 1.4 design (1,024 settings) | **Rerun** on the 735, at 151,000 pupils, plus a seat-matched stylized arm: `legacy_rerun.py`, `legacy_matched.py` |
| Figure 5: household choice (Section 7.3) | separate household-choice follow-up model (`choice.py`, `model.py`, `run_choice.py`, about 660 lines on an older engine) | **Not rerun.** Porting it is a separate job; recommendation is to move it to an archive appendix unless Trey wants the port |

`schools_2026.csv` is the compiled 2026 plan/beds/ownership/cutoff table used by the legacy check, recovered from the Codex
working folder (all seven local copies identical). `calibrated_legacy_reference.py` is the old script, kept for reference only.

## Checks
- The controlled arm (`ra_on`/`ra_off`) reproduces `contrasts_v4.csv` (Table 13) exactly (max abs diff 0 on the settings compared).
- `base` equals `bundled_on` for every setting (checked in `summary_legacy.json`).
- Independent review: arms match the Revision 1.5 switch definitions; the SCHOOLS table is built as in the legacy script.

## Caveats (state these in the paper)
1. With real campuses, seat supply comes from the compiled plans, not the fitted ACAD. The plain campus-minus-stylized
   change bundles school structure with seat count; `campus_vs_matched_seats` isolates structure at equal academic seat supply.
2. Campus and stylized arms share cohort, talent and zhongkao draws but not post-gate take-up draws: noise, not bias.
3. Under real campuses, term tutoring follows each school's beds, while continuing home input still uses the pupil-level
   boarding flag (BOARD_SHARE), as in gz_v5.py.
4. The 13 Sino-foreign cooperative campuses (中外合作) count as public, as in the legacy script.
5. The stylized structure keeps 60 senior-high schools at every cohort size (about 1,600 pupils each at 151,000, against
   about 480 for real campuses). That difference is part of what "stylized" means here.

## Run
```bash
python3 legacy_rerun.py $W      # about 5 min on 5 workers
python3 legacy_matched.py $W    # about 5 min
python3 summarize_legacy.py     # writes summary_legacy.json
```
These are sensitivities of a stylized model with guessed ranges, not facts about Guangzhou.
