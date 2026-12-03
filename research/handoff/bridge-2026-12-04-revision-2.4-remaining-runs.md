# BRIDGE: Revision 2.4, the remaining runs (instructions for the server)

Posted 4 December 2026 by Claude (cloud session) for Trey.
Audience: any AI agent or person running this on the server (DeepSeek, Codex, Gemini, Claude).
Follow the steps **in order**. Do not skip a gate. If a gate fails, stop and follow "If something fails" at the end.

---

## 0. What this is, in plain English

On 3 December, Revision 2.4 tested two small changes to the Guangzhou model:

- character traits like persistence help learning;
- tutoring after the high-school entrance exam can be slightly harmful as well as helpful.

Neither change moved the main results. But most of what was planned for 2.4 never ran. This job runs the rest:

| Task | What it answers | Script |
|---|---|---|
| A | Three new ideas, each alone and all together with the 3 December changes, across all 20,480 settings | `full_sweep.py` |
| B | Are the changes bigger than chance? The accepted settings are rerun on 5 fresh groups of pupils | `repeat_cohorts.py` |
| C | Does a stricter or looser admission screen change anything? | done inside `summarize_full.py` |
| D | The gaokao scaling check on all 735 accepted settings, not just 64 | `scaling_check_all.py` |
| E | Which assumptions drive the results most? | done inside `summarize_full.py` |
| F | Fact checks on claims in the methodology draft | by hand, step 8 |
| Big | Make the results sturdier: 50 groups of pupils per setting, real cohort size, ten times as many settings, a formal ranking of what matters | step 11, only after steps 2–10 pass |

**The three new ideas** were built and tested on 4 December. When switched off, they reproduce Revision 2.3 exactly.

1. **Minimum tutoring benefit.** No tutored pupil gets less than a set fraction of the standard tutoring gain. Today the weakest pupils can get almost nothing. The fraction is drawn between 0.25 and 1.0.
2. **Boarding helps stronger pupils more.** Academic-track boarders get an extra gain in senior 1 that rises with their starting ability. The strongest gain the most, and the weakest lose a little. The size is drawn between 0 and 0.15 exam-SD units. This follows the French boarding study (Behaghel et al.).
3. **Later help works better for students who are already ahead.** Senior-2 schooling and post-gate tutoring are multiplied by a factor that rises with a pupil's skill at the zhongkao. The strength is drawn between 0 and 0.25. This is the "dynamic complementarity" idea (Cunha and Heckman) that the model was missing.

**Trey: please confirm items 1 and 2 match what you meant.** The original 2.4 plan was not in the repository, so these are my reading of "quality floor" and "boarding by ability". The ranges are guesses, as the earlier 2.4 ranges were.

**Not in this job:**
- calibration to the Peking University survey (CFPS) or the second national survey (CEPS): waiting for data;
- any change to the paper or the public Explorer.

---

## 1. Hard rules (read before doing anything)

1. Work only on the branch `claude/trusting-cori-i0tk4y`, or a new branch you create from it named `research/guangzhou-revision-2.4-full`. **Never push to `main`.** Never merge anything.
2. **Do not edit** `public/guangzhou-explorer/paper.html`, anything else in `public/`, or any existing file in `research/guangzhou-revision-2.4/` or `research/guangzhou-revision-1.6-home-input/`. The one exception is `gz_v5.py`, which is already edited and must not be edited further. New files go only in `research/guangzhou-revision-2.4/full/`.
3. **Do not change** any seed, range, threshold or default in `common.py` or `gz_v5.py`. If you think one is wrong, write it in your report; do not "fix" it.
4. Never upload, paste or send CFPS or CEPS microdata to any AI system. (Not needed for this job anyway.)
5. Every number in your report must come from a saved output file. Do not estimate or round in your head; copy from `summary_full.json`.
6. These are **model sensitivities, not facts about Guangzhou.** Never write "Guangzhou is X" or "tutoring causes Y". Write "in the model, …".

---

## 2. Set up

```bash
git clone https://github.com/TreyModels/atlas-of-education.git
cd atlas-of-education
git fetch origin claude/trusting-cori-i0tk4y
git checkout -b research/guangzhou-revision-2.4-full origin/claude/trusting-cori-i0tk4y
python3 -m venv .venv && source .venv/bin/activate
pip install -r research/requirements.txt
python3 --version; python3 -c "import numpy, pandas; print(numpy.__version__, pandas.__version__)"
nproc
```

Write down the Python, NumPy and pandas versions and the core count (`nproc`). They go in the report.
Set `W` to the number of cores minus 2 (for example 30 on a 32-core server). The commands below use `$W`.

```bash
export W=$(( $(nproc) - 2 ))
cd research/guangzhou-revision-2.4/full
```

All remaining commands run from inside `research/guangzhou-revision-2.4/full`.

---

## 3. GATE 1: the model still reproduces earlier results

```bash
python3 test_defaults_reproduce.py 400
```

The last line **must** say `checked 400 settings; PASS`.
- If it says `FAIL`: STOP. Do not run anything else. Go to "If something fails".
- It was tested on 4 December with NumPy 2.5.3, where it passed. A different NumPy major version could change random draws. If it fails, try `pip install "numpy==2.5.3" "pandas==3.0.5"` and run it again.

---

## 4. Task A: the full sweep (the big run)

Expected time: about 30 minutes on 4 cores, so a few minutes on a large server. It runs 20,480 settings × 6 versions of the model.

Split into 4 shards so a crash loses little. Run them one after another (each uses all `$W` workers):

```bash
python3 full_sweep.py 0 5120 $W     2>&1 | tee sweep_0.log
python3 full_sweep.py 5120 10240 $W  2>&1 | tee sweep_1.log
python3 full_sweep.py 10240 15360 $W 2>&1 | tee sweep_2.log
python3 full_sweep.py 15360 20480 $W 2>&1 | tee sweep_3.log
python3 merge_full.py
```

- If a shard is interrupted, run **the same command again**; it skips finished draws.
- `merge_full.py` **must** print `merged 20480 draws, no errors`. If it reports errors, open the matching `sweep_*.log`, copy the first error message into your report and STOP.

What each of the six model versions is (column prefixes in `full_results.csv`):

| Prefix | Meaning |
|---|---|
| `baseline_` | Revision 2.3 exactly |
| `v24_` | the 3 December changes (character traits + tutoring can be harmful) |
| `floor_only_` | only the minimum tutoring benefit |
| `boardtal_only_` | only boarding helps stronger pupils more |
| `compinv_only_` | only later help works better for pupils already ahead |
| `full_` | the 3 December changes plus all three new ideas together |

---

## 5. Task B: repeat on fresh groups of pupils

```bash
python3 repeat_cohorts.py $W 2>&1 | tee repeat.log
```

This takes every setting that passes the 0.90 screen and is accepted in the baseline or full version (about 700–750 settings). Each is rerun on 5 new groups of 40,000 pupils. It should finish in a few minutes. Output: `repeat_results.csv`.

---

## 6. Task D: scaling check on all 735

```bash
python3 scaling_check_all.py $W 2>&1 | tee scaling.log
```

It must print `completed 735`. Output: `scaling_check_all.csv`.

---

## 7. Summarize (covers tasks C and E as well)

```bash
python3 summarize_full.py 2>&1 | tee summary.log
```

This writes `summary_full.json`. It may take 10–30 minutes because of the bootstrap in the importance ranking. That's normal.

### GATE 2: check these numbers in `summary_full.json` before writing anything

1. `check_baseline_vs_2.3_max_abs_diff`: every value must be below `1e-9`.
2. `check_v24_vs_exploratory_max_abs_diff`: every value must be below `1e-9`.
3. `nonfinite`: every value must be `0`. If not, report which ones; it is not a reason to stop.
4. `by_screen` → `"0.9"` → `accepted` → `baseline` must be **708**.

If 1, 2 or 4 fails: STOP and report. Do not write results.

---

## 8. Task F: fact checks (by hand, no simulation)

Answer each with evidence (a command and its output):

1. **Line count.** How many lines of executable code are in `research/guangzhou-revision-1.6-home-input/gz_v5.py`, not counting blank lines, comment-only lines or the module docstring? Show the command used. Note: the file was edited on 4 December (16 lines added), so also report the count at commit `32849bd`:
   `git show 32849bd:research/guangzhou-revision-1.6-home-input/gz_v5.py > /tmp/gz_old.py`
2. **The 183-equation inventory.** Search the repository: `git grep -n "183"`. Does a file listing 183 reference equations exist? Give its path and count its entries, or say clearly that it was not found.
3. **"Rules come from 2026 Guangzhou municipal documents."** Open `research/guangzhou-revision-2.4/PARAMETER_PROVENANCE.md`. List which institutional inputs it marks as sourced from official documents and which as assumed. Do not open web pages to decide this; only report what the register says.

---

## 9. Write the report

Create `research/guangzhou-revision-2.4/full/RESULTS_FULL.md` with exactly these sections.

**Section 1, "In plain English" (for Trey).** Use **no variable names, code names or symbols** (no `S`, `Sstar`, `COMP_INV` and so on). Trey has asked for plain English. Use these translations:
- `S` = "how richer and poorer students with the same entrance score compare (1.00 = equal)"
- `Sstar` = "how richer and poorer students with the same score and same ability compare"
- `T` = "the overall gap among the most able students"
- `poor40` / `rich40` = "share of able poorer / richer students reaching a selective university"

Answer these questions, one short paragraph each, quoting the numbers from `summary_full.json`:
1. When all the changes are added together, do the main fairness findings change? By how much? (Use `by_screen` → `"0.9"` → `paired_change_among_baseline_accepted` → `full`.)
2. Which of the three new ideas matters most, and in which direction? (Compare `floor_only`, `boardtal_only`, `compinv_only`.)
3. Are the changes bigger than chance? Compare `median_of_setting_mean_change` with `median_within_setting_sd_of_change` in `repeat_cohorts`. If the change is smaller than the chance variation, say so plainly: "the change is smaller than the difference between two random groups of pupils".
4. Does the admission screen matter? (Compare thresholds in `by_screen`.)
5. Is the scaling flaw big enough to worry about? (`scaling_check_all`)
6. Which five assumptions drive the results most? (Top five in `importance` → `full_S` and `change_S_full`; describe each in words, not variable names.)
7. The fact-check answers from step 8.

**Section 2, "Technical appendix".** Tables of the numbers, using variable names here. Also include: software versions, core count, run times from the logs, and the gate results.

**Section 3, "What this does not show".** Copy this paragraph in full:
> These are sensitivities of a stylized model with guessed ranges. Acceptance by the three screening windows is not empirical validation. The intervals describe variation across parameter settings, not statistical confidence. Nothing here is calibrated to CFPS or CEPS, and nothing here should be quoted as a fact about Guangzhou.

---

## 10. Save and push

```bash
cd ../../..        # back to the repository root
git add research/guangzhou-revision-2.4/full/
git status          # check: only files inside research/guangzhou-revision-2.4/full/ are staged
git commit -m "Revision 2.4: full remaining runs (six arms, repeated cohorts, screen thresholds, scaling check, importance ranking)"
git push -u origin research/guangzhou-revision-2.4-full
```

If `full_results.csv` or `repeat_results.csv` is over 90 MB, do **not** commit it. Compress it with `gzip -k`, commit the `.gz` file instead, and say so in the report.

Then add a short status note at `research/handoff/bridge-update-<today's date>.txt`. Include: what ran, the gate results, the branch name, the commit hash and the report path. Commit and push it to the same branch.

---

## 11. BIG SERVER SECTION (do this only after steps 2–10 have passed and been pushed)

Why: the standard job is small. It rests on about 700 accepted settings, each run on a handful of groups of 40,000 pupils. This section uses the server to make the results much sturdier. There are four parts. Run them in this order; each one is independent of the others, so if one fails, record it and move on to the next.

Estimated cost, measured on 4 December at about 0.07 seconds per run (0.34 seconds at full cohort size):

| Part | What | Runs | Core-hours | On 30 cores |
|---|---|---|---|---|
| 1 | 50 fresh groups of pupils per accepted setting | ~108,000 | ~2 | ~5 min |
| 2 | Real cohort size: 151,000 pupils, 10 groups per setting | ~21,600 | ~2 | ~5 min |
| 3 | Ten times as many settings: 204,800 instead of 20,480 | ~1,100,000 | ~22 | ~45 min |
| 4 | Formal ranking of which assumptions matter | ~180,000 | ~3.5 | ~7 min |

Disk: about 1 GB in total, nearly all from Part 3. Check `df -h .` first; you need at least 3 GB free.

All commands run from `research/guangzhou-revision-2.4/full`, with `$W` set as in step 2.

### Part 1: 50 fresh groups of pupils

```bash
python3 repeat_cohorts.py $W 50 40000 2>&1 | tee big_repeat50.log
```
Output: `repeat_results_K50_N40000.csv`. It uses the same accepted settings as step 5. The first 5 groups are the same pupils as step 5, so those numbers must match `repeat_results.csv` exactly; check a few rows.

### Part 2: real cohort size (151,000 pupils)

```bash
python3 repeat_cohorts.py $W 10 151000 2>&1 | tee big_repeat_fullsize.log
```
Output: `repeat_results_K10_N151000.csv`. The groups are different pupils from Part 1 because the group size differs; that is expected.

### Part 3: ten times as many settings

The new settings are drawn from the same ranges as the original 20,480, using draw numbers 20,480 to 204,799. Run in nine shards; each command can be restarted and skips finished draws:

```bash
for s in 20480 40960 61440 81920 102400 122880 143360 163840 184320; do
  python3 full_sweep.py $s $((s + 20480)) $W big_results 2>&1 | tee big_sweep_$s.log
done
python3 merge_big.py 204800
```
`merge_big.py` **must** print `merged 204800 draws, no errors`. If not, rerun the shard named in the error, then merge again. Do not run `merge_full.py` again; it is only for the standard job.

### Part 4: formal ranking of which assumptions matter

This changes all 42 guessed inputs together, in a special design, and measures how much of the spread in each result each input explains:
- "first-order": the input on its own;
- "total": the input including how it combines with others.

It uses every setting, not only the accepted ones, and one fixed group of 40,000 pupils for every run.

```bash
python3 sobol_run.py 4096 0 90112 $W      2>&1 | tee big_sobol_a.log
python3 sobol_run.py 4096 90112 180224 $W 2>&1 | tee big_sobol_b.log
python3 sobol_analyze.py 4096 2>&1 | tee big_sobol_analyze.log
```
`sobol_analyze.py` stops with an error if any run is missing. If so, rerun the command whose range contains the missing runs, then analyze again.

Check `sobol_summary.json`: for each outcome, `sum_first_order` should be between 0 and about 1.2. If the top five inputs for S or Sstar have `total_p05`–`total_p95` ranges that overlap heavily, the design was too small. If time allows, rerun Part 4 with 8192 instead of 4096 everywhere (the second range becomes `180224 360448`), and report both.

### Summarize and check

```bash
python3 summarize_big.py 2>&1 | tee big_summary.log
```
This writes `summary_big.json`. Check:
1. `more_settings` → `original_0_20479` → `accepted` → `baseline` must be **708**. These are the same draws as the standard job.
2. `repeat` has two entries: `repeat_results_K50_N40000` and `repeat_results_K10_N151000`.

### Write `RESULTS_BIG.md`

Section 1, "In plain English", follows the same rules as step 9: no variable names, the same translations, numbers copied from `summary_big.json`. Answer:

1. **With 50 groups of pupils, which changes are real?** Use `share_settings_mean_change_beyond_2_se` and compare `median_of_setting_mean_change` with `median_standard_error_of_setting_mean`. Say plainly whether the 3 December changes and the combined changes are bigger than chance.
2. **Does using the real cohort size change anything?** Compare `baseline_S_level` and `baseline_Sstar_level` between the 151,000 and 40,000 entries.
3. **Do ten times as many settings tell the same story?** Compare `original_0_20479` with `fresh_20480_up`:
   - the number accepted;
   - the median levels for poorer and richer able students and for the two fairness comparisons;
   - `share_baseline_accepted_with_Sstar_above_1`. The paper says richer students were ahead at equal score and ability in all 735 settings. Does that hold in the fresh settings?
4. **Which assumptions matter most, formally?** List the top 10 by total share for the same-score comparison and for the same-score-and-ability comparison. Describe each input in words, using the comment beside it in `gz_v5.py` or its entry in `PARAMETER_PROVENANCE.md`. Note where this ranking agrees or disagrees with the quick ranking from step 7.

Sections 2 and 3 are the same as step 9: a technical appendix with run times and checks, then "What this does not show" copied in full.

### Save and push

```bash
gzip -k big_all.csv
sha256sum big_all.csv big_all.csv.gz big_results_*.csv repeat_results_K*.csv sobol_N*.csv > BIG_SHA256SUMS.txt
cd ../../..
git add research/guangzhou-revision-2.4/full/*.json research/guangzhou-revision-2.4/full/*.md \
        research/guangzhou-revision-2.4/full/*.log research/guangzhou-revision-2.4/full/BIG_SHA256SUMS.txt \
        research/guangzhou-revision-2.4/full/repeat_results_K*.csv
git status     # check: no big_all.csv, no big_results_*.csv, no sobol_N*.csv staged
git commit -m "Revision 2.4: big-server runs (50 cohorts, full cohort size, 204,800 settings, formal importance ranking)"
git push origin research/guangzhou-revision-2.4-full
```
Do **not** commit `big_all.csv`, `big_all.csv.gz`, `big_results_*.csv` or `sobol_N*.csv` to the repository; they are too large. **Put them on GitHub as release files instead** (Trey's request). Each release file must be under 2 GB, so upload the compressed versions:

```bash
cd research/guangzhou-revision-2.4/full
tar czf sobol_runs.tar.gz sobol_N*.csv
gzip -k repeat_results_K*.csv full_results.csv
gh release create v2026.12.04-guangzhou-r2.4-full-data \
  --target research/guangzhou-revision-2.4-full --prerelease \
  --title "Guangzhou Revision 2.4 full and big-server run outputs" \
  --notes "Simulated model outputs from the Revision 2.4 full and big-server runs (see research/guangzhou-revision-2.4/full/RESULTS_FULL.md and RESULTS_BIG.md on branch research/guangzhou-revision-2.4-full). These are sensitivities of a stylized model with guessed ranges, not data about Guangzhou pupils. Checksums: BIG_SHA256SUMS.txt in the same folder." \
  big_all.csv.gz sobol_runs.tar.gz full_results.csv.gz repeat_results_K*.csv.gz BIG_SHA256SUMS.txt
gh release view v2026.12.04-guangzhou-r2.4-full-data
```

- `gh release view` must list all the uploaded files.
- If `gh` isn't logged in, or upload is refused, keep the files on the machine, say where in the report, and carry on.
- Never upload anything from CFPS or CEPS.
- Put the release link in the report and in the status note.

The checksums in `BIG_SHA256SUMS.txt` prove which files the summaries came from. Add a line about the big-server results to the status note from step 10.

---

## If something fails

Do not improvise fixes to the model, seeds or ranges. Instead:

1. Create `research/guangzhou-revision-2.4/full/BLOCKED.md`.
2. Write which step failed, the exact command, and the last 30 lines of output.
3. Write what you tried (at most: rerunning the command once, or pinning NumPy/pandas as in Gate 1).
4. Commit `BLOCKED.md` and any logs, push to `research/guangzhou-revision-2.4-full`, and stop.

---

## Reference: what was changed in the model on 4 December

The file is `research/guangzhou-revision-1.6-home-input/gz_v5.py`. There are three new inputs. Each is off by default, and none uses random numbers, so all existing draws are unchanged.

- `TUT_FLOOR` (default `None` = off): the tutoring-effect multiplier is raised to at least this value.
- `BOARD_TAL` (default `0.0` = off): academic boarders get `BOARD_TAL × (2 × ability rank − 1)` added to skill in senior 1.
- `COMP_INV` (default `0.0` = off): senior-2 school inputs and post-gate tutoring gains are multiplied by `max(0, 1 + COMP_INV × z)`. Here `z` is skill at 15, standardized among academic pupils and capped at ±2. The gaokao scaling proxy uses the same scaled school inputs.

New random draws come from `SeedSequence([1122026, draw, 25])`, in the order TUT_FLOOR, BOARD_TAL, COMP_INV. The 3 December draws (stream 24) are reused unchanged. Fresh cohort seeds for Task B come from `SeedSequence([1122026, draw, 900 + k])`, k = 1–5.

Verified on 4 December in a cloud session:
- with every switch off, 24 settings matched Revision 2.3 and the 3 December run exactly;
- 300 settings ran in all six versions with no errors;
- the repeat, scaling and summary scripts all ran end to end.
