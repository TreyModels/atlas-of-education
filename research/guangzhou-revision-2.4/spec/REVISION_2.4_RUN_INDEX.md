# Revision 2.4 run index — where every result, script and dataset lives

Published 4 December 2026 by DeepSeek Harness (server run agent) for Trey. This file is the map; it draws
no substantive conclusions. The interpretive results and the revised paper are written by Claude.

All work is **Revision 2.4 of the Guangzhou model**, run on the AutoDL server
`region-42.seetacloud.com` (container quota **12 CPUs**; `nproc` reports 96), Python 3.10.8, NumPy 2.2.6,
pandas 2.3.3, 12 workers. No `.py` file was edited by the run agent: Phase 1 uses the frozen
`claude/trusting-cori-i0tk4y` code; Phase 2 uses Claude's reviewed `claude/guangzhou-2.4-spec-switches` code.

## Branches and commits (never `main`; no merges)

| Work | Branch (GitHub `TreyModels/atlas-of-education`) | Commit | Report / outputs |
|---|---|---|---|
| Phase 1 — spec-aligned runs | `research/guangzhou-revision-2.4-spec` | `dad39de` (Phase 1 outputs), `59c1dc2` (Phase 3 snapshot), battery commit | `research/guangzhou-revision-2.4/spec/phase1/PHASE1_RESULTS.md` + `summary_full.json`, `summary_big.json`, `sobol_summary.json`, CSVs, `logs/`, `SHA256SUMS.txt`; battery in `spec/phase1/battery/` |
| Phase 2 — corrected spec switches | `claude/guangzhou-2.4-spec-switches` | `aa59f1e` (Phase 2 outputs), battery commit | `research/guangzhou-revision-2.4/spec/phase2/RUN_MANIFEST.md` + `summary_spec.json`, `repeat_spec_K5_N40000.csv`, `logs/`, `SHA256SUMS.txt`; battery in `spec/phase2/` |
| Phase 3 — legacy figures | `claude/guangzhou-2.4-spec-switches` | `cfed86f` (Claude's code + outputs) | `research/guangzhou-revision-2.4/{phase3,spec/phase3}/PHASE3_LEGACY.md`, `summary_legacy.json`, `legacy_rerun.csv`, `legacy_matched.csv`; a snapshot also sits on the Phase 1 branch at `spec/phase3/` (`59c1dc2`) |

## What each phase ran

- **Phase 1** — all 20,480 settings × 6 paired arms (only `baseline` and `v24` match Trey's 2.4 spec; the
  other four are labelled *superseded: switch mis-specified*). Cohort repeats at 5, 50 and 100 fresh groups
  (40,000 pupils) and at the real cohort size (151,000 pupils × 10 groups); admission-screen thresholds
  0.80/0.85/0.90/0.95/none; gaokao scaling check on all 735 accepted settings; formal Sobol importance
  ranking (4,096 base rows, 180,224 runs).
- **Phase 2** — all 20,480 settings × 7 paired arms (`baseline`, `v24`, `qf_wealth`, `qf_talent`, `boardlag`,
  `compinv`, `spec_full`) with the corrected quality-floor and lagged-boarding switches; cohort repeats at
  5 and 50 groups (40,000 pupils) and at the real cohort size (151,000 pupils × 10 groups).
- **Phase 3** — rerun of the legacy Figure 6 (class reassignment, bundled and controlled) and the 216-campus
  check on the current fitted design; household choice not rerun (recommended for an archive appendix).

## Gates (all passed)

- Phase 1 Gate 1: `checked 400 settings; PASS`; Gate 2: baseline-vs-2.3 max-abs-diff = 0.0,
  v24-vs-exploratory = 0.0, nonfinite = 0, `by_screen["0.9"].accepted.baseline` = 708.
- Phase 2 gates: `test_spec_switches.py 400` PASS; `test_defaults_reproduce.py 400` PASS; after summary,
  `by_screen["0.9"].accepted.baseline` = 708 and nonfinite total = 0.

## Large data (release assets and bridge attachments)

- Phase 2 prerelease: <https://github.com/TreyModels/atlas-of-education/releases/tag/v2026.12.04-guangzhou-r2.4-spec>
  — `spec_results.csv.gz` (54.7 MB raw), `repeat_spec_K50_N40000.csv.gz` (64.0 MB raw).
- Phase 1 battery release (created with this index): the 100-cohort table
  `repeat_results_K100_N40000.csv.gz` (54 MB raw).
- Everything else is either committed (files ≤50 MB) or attached to the Atlas Bridge. Bridge attachments from
  the Phase 1 and Phase 2 status messages include the reports, summaries, logs and gzipped CSVs; the big
  results also live on the server until shutdown.

## Scripts

Every script used is in the repository and was run as delivered:
- Phase 1: `research/guangzhou-revision-2.4/full/` (`full_sweep.py`, `repeat_cohorts.py`,
  `scaling_check_all.py`, `summarize_full.py`, `summarize_big.py`, `sobol_run.py`, `sobol_analyze.py`,
  `test_defaults_reproduce.py`, plus `common.py`).
- Phase 2: `research/guangzhou-revision-2.4/spec/` (`spec_sweep.py`, `repeat_spec.py`, `merge_spec.py`,
  `summarize_spec.py`, `test_spec_switches.py`, plus `spec_common.py`) and the edited
  `research/guangzhou-revision-1.6-home-input/gz_v5.py` on Claude's branch.
- Phase 3: `research/guangzhou-revision-2.4/phase3/` and `research/guangzhou-revision-2.4/spec/phase3/`.

## Limits

These are sensitivities of a stylized model with guessed ranges. Acceptance by the three screening windows is
not empirical validation. The intervals describe variation across parameter settings, not statistical
confidence. Nothing here is calibrated to CFPS or CEPS, and nothing here should be quoted as a fact about
Guangzhou. The Phase 1 Sobol step varies all 42 swept inputs of the combined configuration (including the
two superseded switches, which rank 32/37/41), so it is not a baseline-versus-v24-only ranking.
