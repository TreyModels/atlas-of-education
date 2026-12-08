# Guangzhou CFPS/Yang experimental recalibration

Experimental branch only. Frozen release `guangzhou-wp-2026-12-04` (609b4c60) is preserved; nothing here
overwrites or supersedes the published baseline. Authority: codex Atlas Bridge handoff 2026-12-05 12:04Z
(Trey: GO). Full write-up: `reports/RESULTS_CFPS.md`; exact parameter diffs: `reports/params_cfps.json`.

| path | contents |
|---|---|
| `scripts/` | new scripts only; frozen model modules imported unmodified, three ranges patched in memory |
| `outputs/` | kept ensembles (A = 206 literal, B = 660 sensitivity), arms / cut-off / Shapley CSVs, gzipped 20,480-row sweep |
| `reports/` | RESULTS_CFPS.md, params_cfps.json, Yang moments crosswalk + verification report, manuscript baseline-number inventory |
| `logs/` | server-side logs |

Status: Phase 0 gate PASS 342/342 (max |diff| 0.0); Phase 1 crosswalk verified; Phase 2 external validation
done on the frozen 342; Phase 3 filter-A ensemble (206 settings) complete (arms, cut-off, Shapley); the
filter-B ensemble and the 42-input Sobol ranking were launched but did not finish before the server was
shut down at Trey's request. Scripts are restartable.
