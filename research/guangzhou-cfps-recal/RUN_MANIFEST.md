# RUN MANIFEST — Guangzhou CFPS/Yang experimental recalibration (2026-12-05)

## Identity
- Frozen base: tag `guangzhou-wp-2026-12-04`, annotated commit `609b4c604b6cc06331dbc5560b4f665d6cf3581a`,
  tree `520fa3ab01e1bb1dffa299b9f68238f886a4a4ec`.
- New branch: `deepseek/guangzhou-cfps-recal`, cut from 609b4c6. New folder only.
- Frozen-tree integrity on the box: sha256 of the sorted `(blob, path)` list over research/ scripts/
  tests/ docs/ = `b0d52ede25244a90902a54b32040e226d0652bd7fa590eecd429ed5db449bf2e` (590 research files),
  identical to upstream.
- Author of the run: DeepSeek (Lead). Not a baseline promotion; no causal claim.

## Environment
- AutoDL region-9 box (`region-9.autodl.pro:46321`): `nproc` 80, 630 GB RAM, A100-PCIE-40GB, Python 3.10.8,
  NumPy 2.2.6, pandas 2.3.3. `/root/autodl-tmp` 50 GB scratch.
- Model: frozen `research/guangzhou-revision-1.6-home-input/gz_v5.py`, `N_PUPILS = 40,000`.

## Gates (all PASS)
- `gate_baseline.txt`: Phase 0 frozen baseline gate — `kept rows: 342`; `PASS 342/342`;
  `max |diff| over finite diffs: 0.000e+00`; `wall seconds: 31.0` (40 workers).
- `cfps_gate.txt`: old ranges reproduce frozen `main_setting` 40/40 PASS; same uniform draw mapped onto the
  new ranges 120/120 PASS.
- `cfps_sobol_gate.txt`: `to_kw` rebuilds experimental kwargs 20/20 PASS; D = 42.
- Cut-off: 10% recompute equals the model's own `uni` 206/206.
- Shapley: max |sum(phi) − (all-on − all-off)| = 1.4e-14.

## Runs
- Phase 2 external validation: 342 settings × 1 run + analytic moments; 10 s.
- Sweep: 20,480 settings × 2 runs (base + no-ban), 4 shards, 145–156 s each.
- Filter A battery: 206 settings × 76 runs (13 scenario arms + 63 Shapley coalitions + base), 259 s.
- Filter B battery: 660 settings × 76 runs, 703 s.
- Sobol: declared reduced design N_BASE = 512 × 44 = 22,528 runs, 42 inputs (the frozen N_BASE = 4,096
  design is reproducible; ranking of the top factors matches the frozen run).

## Sources (hashed)
- Yang (2026) PDF: 4,217,602 B, sha256 `22b3e80e17f6b3a76638051f2484a8ad4bae530f8a9bab713aa058766cb21732`,
  CC BY 4.0 (not committed here; held on the Atlas Bridge).
- Yang supplement zip: 55,187 B, sha256 `3e5f4e1d9fbdcd15ee6c46dacbc076a08b1d066e217f8e89bdf2510330f73299`.
- Moments crosswalk: `reports/moments_crosswalk.csv` (48 rows; 5 usable / 19 proxy / 24 unusable / 11 NOT FOUND).

## Outputs
See `SHA256SUMS`. Large sweep is `outputs/cfps_results_0_20480.csv.gz`; kept sets in
`outputs/cfps_kept_{A,B}.csv`; paired arms / cut-off / Shapley in `outputs/cfps_*_A.csv`.

## Server
- Box kept running at Trey's request ("don't shut down yet") for the follow-on Yang-Bray social-capital /
  time extension, which Codex is to write (Trey: "i told Codex to write the code"). Shutdown will be
  posted on the Atlas Bridge when the follow-on work is closed. Nothing else is using the box.
