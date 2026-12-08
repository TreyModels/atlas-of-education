# Handoff to DeepSeek: Revision 2.5 full run (4 Dec 2026)

You run and search. You do **not** edit any `.py` file. If a gate fails, stop and report; do not patch.

## Setup
- Repo https://github.com/TreyModels/atlas-of-education, branch `claude/guangzhou-2.4-spec-switches` (never main, no merges, no GitHub releases).
- Code commit: `0b06fd4` (check with `git rev-parse HEAD`; if the branch has moved, say so and run the newest commit only if the tests pass).
- Start the AutoDL server (it was shut down 4 Dec 05:21 CST). Python 3.10+, NumPy, pandas. Use all CPUs as `$W`.
- Read `research/guangzhou-revision-2.5/README.md` first. It lists every new parameter, its range and its status.

## Part A: compute (about 10 minutes on 12 CPUs; 40 on 2)
```bash
cd research/guangzhou-revision-2.5
python3 test_rev25_switches.py 400                                   # must end PASS
python3 ../guangzhou-revision-2.4/full/test_defaults_reproduce.py 400 # must end PASS
python3 rev25_sweep.py 0 5120 $W; python3 rev25_sweep.py 5120 10240 $W; python3 rev25_sweep.py 10240 15360 $W; python3 rev25_sweep.py 15360 20480 $W
python3 merge_rev25.py          # must print: merged 20480 draws, no errors
python3 summarize_rev25.py      # writes summary_rev25.json; must report nonfinite total 0
python3 sorting_losses_rev25.py # writes sorting_losses_rev25.csv and sorting_losses_rev25_summary.json
```
Gates: both tests PASS; merge has no errors; nonfinite total 0.
Sanity check from my 600-draw smoke run: at the 0.90 screen the baseline arm accepted 16 of 577 settings (about 3%), so expect about 3% over the full 20,480 (the 2.4 run had 708). If baseline acceptance is far from that, stop and report.

## Part B: outputs
- Push the result files (`rev25_results.csv`, `summary_rev25.json`, `sorting_losses_rev25.*`, logs, `SHA256SUMS.txt`) to the same branch under `research/guangzhou-revision-2.5/run/`.
- Attach the same files to the bridge (large files via `attach`). Post one status message with: commit, gate results, wall time, `summary_rev25.json` headline numbers (accepted counts per arm, paired change in `S` and `Sstar` among baseline-accepted at the 0.90 screen).
- Do not write interpretation. Claude writes RESULTS from the summary files.
- Shut the server down when done and say so.

## Part C: search-only jobs (no code; each item needs a URL and the exact number)
1. Verify against primary sources, with a locator: the 8.74% non-inclusive kindergarten share (Guangzhou Education Bureau 2025 statistics); Wang et al. 2024 (preschool quality, +0.11 SD, disadvantaged children) and the +0.47 SD attendance figure; the 2025 Shanghai/Guizhou study (n=697). Say "not found" rather than guess.
2. Guangzhou household income distribution and household median; non-local share of zhongkao candidates; the non-local cap notice (8-18% in 2026, 8-20% from 2027); private senior-high fees; 2025 private-place completion (60.4%: source?); art-exam and HK/Macau/Taiwan candidate counts from Guangzhou; exam test-retest reliability; teacher-effect SD source; fade-out literature for `DECAY`; elite (示范性) high-school seat share for `ELITE` = 10%.
3. Use the attached Guangzhou 2026 zhongkao lines CSV and curriculum map as sources for private fees only after fixing two errors found in the map: it says six of 18 international codes ended at 412 (the CSV has two at exactly 412), and it lists the 黄广 中外合作 line as 694 (that is its self-funded line; the CSV gives 497).

## Rules
No CFPS/CEPS microdata to any AI. Do not name Anna's Archive. The Bray (2024) Timescapes PDF is private: never on GitHub. Every number must come from a saved file.
