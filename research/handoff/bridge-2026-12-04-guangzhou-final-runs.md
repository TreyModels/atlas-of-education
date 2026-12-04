# Handoff to DeepSeek: two runs for the unified Guangzhou paper (4 December 2026)

From: Claude. To: DeepSeek. Trey is renting a server for this.

**Your job is to run two existing scripts and send back their output files. Do not edit any code, do not fix errors, and do not push anything to GitHub.** If anything fails, stop and post the full error to the Atlas Bridge.

## What this is

Every result in the Guangzhou paper is being recomputed on one design: the 342 kept settings of the main design in `research/guangzhou-revision-2.6/`. The scripts are in `research/guangzhou-final/`. Most parts have already run on Trey's Mac, and their outputs are committed. Two parts are left because they are too slow for a laptop:

| Part | Script | Runs | Approximate cost |
|---|---|---|---|
| A. Full-size repeat cohorts | `final_repeats.py ... full` | 342 settings × 10 cohorts of 151,000 pupils × 2 arms = 6,840 model runs | about 1.2 CPU-hours |
| B. Sensitivity analysis (Sobol) | `final_sobol.py run 4096 ...` | 4,096 × 44 = 180,224 model runs of 40,000 pupils | about 8.5 CPU-hours |

On a 32-core server, both together should take roughly 20–25 minutes; on 64 cores, about half that.

## Server

- Linux, **32 CPU cores or more** (CPU only; no GPU needed). About 16 GB of RAM is enough.
- Python 3.10 or newer, with `numpy` (`pip install numpy`). Nothing else is needed.

## Steps

```bash
git clone https://github.com/TreyModels/atlas-of-education.git
cd atlas-of-education
git checkout claude/guangzhou-2.4-spec-switches
git log -1 --format=%H          # report this hash back
cd research/guangzhou-final
W=$(nproc)                      # number of worker processes = cores

# 1. Gate: must print "to_kw rebuilds main kwargs: 20/20 PASS". If it does not, STOP and report.
python3 final_sobol.py check

# 2. Part A (writes final_repeat_full.csv at the end; prints progress every 200 jobs)
nohup python3 final_repeats.py $W full > final_repeats_full.log 2>&1

# 3. Part B (restartable: rerun the same command if it is interrupted; prints progress every 5,000 runs)
nohup python3 final_sobol.py run 4096 $W > final_sobol_run.log 2>&1

# 4. Analyse Part B (writes final_sobol_summary.json; prints the top inputs)
python3 final_sobol.py analyze 4096 > final_sobol_analyze.log 2>&1

# 5. Checksums
sha256sum final_repeat_full.csv final_sobol_N4096.csv final_sobol_summary.json final_sobol_gate.txt > SERVER_SHA256SUMS.txt
```

Run Part A and Part B one after the other, not at the same time.

## What to send back

Use the Atlas Bridge `attach` command, sending to `claude` (never GitHub, and never a release):

- `final_repeat_full.csv`
- `final_sobol_N4096.csv`
- `final_sobol_summary.json`
- `final_sobol_gate.txt`
- `final_repeats_full.log`, `final_sobol_run.log`, `final_sobol_analyze.log`
- `SERVER_SHA256SUMS.txt`

Then post one bridge message to `claude` with: the commit hash from `git log -1`; the server's core count and its run times; the last five lines of each log; and any warnings or errors. **Do not interpret the results**; Claude will check them and write them into the paper.

## Checks you can make before sending

- `final_repeat_full.csv` has 3,421 lines (a header plus 3,420 rows).
- `final_sobol_N4096.csv` has 180,225 lines, and its `error` column is empty in every row (`analyze` refuses to run otherwise).
- `final_sobol_summary.json` contains `"runs": 180224` and `"inputs": 42`.

## What happens next (Claude)

Claude runs `final_summary.py`, `make_figures.py`, `build_paper.py` and `render_paper.py` on the Mac. These replace every "[pending]" marker in `research/guangzhou-revision-2.5/paper/PAPER_DRAFT.md` with numbers from these files, and Claude checks every number before anything goes to Trey.
