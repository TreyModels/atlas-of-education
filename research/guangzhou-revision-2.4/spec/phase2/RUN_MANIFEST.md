# Revision 2.4 spec sweep — run manifest (outputs only; no code changes)

Run 4 December 2026 on the AutoDL server `region-42.seetacloud.com` (container quota 12 CPUs,
`nproc` reports 96), Python 3.10.8, NumPy 2.2.6, pandas 2.3.3, `W=12`.

Code is the branch `claude/guangzhou-2.4-spec-switches` at commit `d9e5ec2`, exactly as delivered
(reviewed by Claude; DeepSeek ran it and edited no .py file). The current branch tip `cfed86f` only
adds Phase 3 files; the spec code is unchanged between the two.

## Gates (all PASS)
- `python3 test_spec_switches.py 400` → ends `PASS` ("pupil-level checks: done (7 cases, incl. negative POST_EFF)").
- `(cd ../full && python3 test_defaults_reproduce.py 400)` → `checked 400 settings; PASS`.
- After summarize: `summary_spec.json` → `by_screen["0.9"].accepted.baseline` = **708** (matches the 2.4
  exploratory run), `nonfinite` total = **0**.

## Commands and wall times
| Step | Command | Result / wall time |
|---|---|---|
| Spec gate | `test_spec_switches.py 400` | PASS |
| Defaults gate | `../full/test_defaults_reproduce.py 400` | PASS |
| Sweep shard 0 | `spec_sweep.py 0 5120 12` | 298 s |
| Sweep shard 1 | `spec_sweep.py 5120 10240 12` | 308 s |
| Sweep shard 2 | `spec_sweep.py 10240 15360 12` | 301 s |
| Sweep shard 3 | `spec_sweep.py 15360 20480 12` | 302 s |
| Merge | `merge_spec.py` | `merged 20480 draws, no errors` |
| Repeats, 5 cohorts | `repeat_spec.py 12 5 40000` | 218 s (711 settings) |
| Repeats, 50 cohorts | `repeat_spec.py 12 50 40000` | 2,147 s |
| Summarise | `summarize_spec.py` | wrote `summary_spec.json`; nonfinite total 0 |

The sweep runs seven paired arms on the original 20,480 settings and cohort seeds:
`baseline`, `v24`, `qf_wealth`, `qf_talent`, `boardlag`, `compinv`, `spec_full`.

## Files in this folder
- `summary_spec.json` — every reported number; screen thresholds, paired changes, repeat summaries.
- `logs/` — the gates, sweep shards, merge, repeats and summary logs.
- `repeat_spec_K5_N40000.csv` — 5-cohort repeats (6.4 MB, committed).
- `SHA256SUMS.txt` — checksums for the files here.

Two outputs exceed the 50 MB release threshold, so they are **not committed**: `spec_results.csv`
(54.7 MB) and `repeat_spec_K50_N40000.csv` (64.0 MB). They are gzipped and attached to the GitHub
prerelease and to the Atlas Bridge (see SHA-256 in `SHA256SUMS.txt`).

No interpretation or plain-English results are written here: Claude writes RESULTS from
`summary_spec.json`.

## Battery (final robustness round, after the Phase 2 publication)
- `repeat_spec.py 12 10 151000` — the real cohort size: 10 fresh groups of 151,000 pupils for each of the 711
  accepted settings, all seven arms; finished 711 settings in 1,566 s. Output
  `repeat_spec_K10_N151000.csv` (13 MB, committed).
- `summarize_spec.py` was re-run afterwards; `summary_spec.json` now also contains the
  `repeat_spec_K10_N151000` block (nonfinite total 0). No new interpretation is added here: Claude writes
  RESULTS from `summary_spec.json`.
