# Corrected PRE_SLOPE run (resumed from the Codex checkpoint)

Experiment only. The frozen release (`guangzhou-wp-2026-12-04` / `609b4c60`) is untouched; nothing here is
promoted to baseline. This corrected run supersedes the earlier experimental A/B numerical results
(old A n=206 / B n=660) pending audit; the frozen baseline and all prior published outputs are unchanged.

- Input: codex checkpoint `guangzhou_slope_recheck_checkpoint.zip` (sha256 `e74db0dd…`, attachment
  `20261205140110-5f090598`), 17,055 draws + 80 decomposition rows, base commit `d0b1cb0`.
- Correction: `PRE_SLOPE` range (0.10, 1.00); `PRE_SHARE`/`BAN_RED` and all screens unchanged.
- Executed on the server with full re-sweep (no Mac/server row mixing) after proving decision equivalence.
- Ensembles: A n=97, B n=317.
- Report: `reports/RESULTS_CORRECTED.md`. Scripts: `scripts/` (checkpoint verbatim + three audit tools).
  Results: `results/`. Checkpoint provenance: `checkpoint/`.
- Platform note: checkpoint made with NumPy 1.24.3 (Apple arm64); server used NumPy 1.24.3 (x86). Only
  `R2zk`/`R2gk` differ (<= 1.4e-15); all acceptance decisions identical.
