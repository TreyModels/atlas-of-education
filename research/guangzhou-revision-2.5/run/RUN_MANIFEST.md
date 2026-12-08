# Revision 2.5 full run — run manifest (outputs only; no code changes)

Run 4 December 2026 on the new AutoDL server (`connect.weste.seetacloud.com:19986`; cgroup quota **22 CPUs**,
`nproc` reports 208), Python 3.10.8, NumPy 2.2.6, pandas 2.3.3, `W=22`.

Code: branch `claude/guangzhou-2.4-spec-switches` at `1d7e5f9` (code commit `0b06fd4`), exactly as delivered.
DeepSeek ran it and edited no `.py` file. The server tree was a plain extracted copy, so code identity was
verified by SHA-256 against `1d7e5f9` (all 8 code files matched) instead of `git rev-parse`.

## Gates (all PASS)
- `test_rev25_switches.py 400` → `checked 400 settings + pupil-level cases; PASS`
- `../guangzhou-revision-2.4/full/test_defaults_reproduce.py 400` → `checked 400 settings; PASS`
- `merge_rev25.py` → `merged 20480 draws, no errors`
- `summarize_rev25.py` → `wrote summary_rev25.json; nonfinite total 0` (all arms × outcomes)
- `sorting_losses_rev25.py` → `done 732`
- Sanity: `by_screen["0.9"].accepted.baseline` = **708** (smoke expected ~3%; 2.4 run also 708), nonfinite total 0.

## Wall time
13:35:13 → 13:41:49 CST = **6 min 36 s**. Gate 1 44 s; Gate 2 62 s; sweep shards 72/71/69/70 s
(282 s total at W=22); merge 1 s; summarize 2 s; sorting 5 s.

## Arms and headline numbers (from summary_rev25.json, 0.90 screen)
Accepted per arm: baseline 708 · income 710 · kg 725 · kg_poor 718 · rev25 732; accepted by both
baseline and rev25 = 667. Paired change vs baseline among baseline-accepted (n=708):
- income: ΔS median 0.0000 (p5 −0.0043, p95 +0.0048); ΔS* median 0.0000 (−0.0074, +0.0068)
- kg: ΔS median −0.0065 (−0.0563, +0.0357); ΔS* median +0.0044 (−0.0702, +0.0777)
- kg_poor: ΔS median −0.0016 (−0.0228, +0.0198); ΔS* median −0.0006 (−0.0318, +0.0315)
- rev25: ΔS median −0.0067 (−0.0566, +0.0350); ΔS* median +0.0041 (−0.0676, +0.0805)
Baseline levels among accepted: S median 1.0544, S* median 1.3661.

No interpretation here — Claude writes RESULTS from `summary_rev25.json`.

## Files
- `rev25_results.csv` (43.4 MB), `summary_rev25.json`, `sorting_losses_rev25.csv`,
  `sorting_losses_rev25_summary.json`
- `logs/` — every step log, including both gates
- `SHA256SUMS.txt` — checksums for all of the above

These are sensitivities of a stylized model with guessed ranges; nothing here is a fact about Guangzhou.
