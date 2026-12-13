# Handoff: Guangzhou model v2 / v2.1 (13 Dec 2026)

For a fresh agent taking over. Read this whole file first. Branch `claude/guangzhou-v2` (pushed). Never push to main.

## Standing rules from Trey (all violated at least once this session; do not repeat)
- Data lives on GitHub, Atlas Bridge (SQL first) and Google Drive only. Do not search the Mac (Downloads, iCloud, Dropbox). If not found there, ask Trey.
- **CFPS microdata: no AI access, ever.** Do not open, list or analyse it. Trey runs scripts himself and posts aggregates. Trey's Silver access: **2020 and 2022 only.**
- Run model work on the AutoDL server with current packages (NumPy 2.5.5, pandas 3.1.2). Never pin old versions; never run model work on the Mac.
- When Trey asks a question, answer it first, briefly, before any tool call. When he says stop, stop.
- Double-check before acting. Use a blind reviewer agent (fresh Opus, files not conclusions) on any plan before it runs.
- Pass/fail bands are descriptive. No em dashes (spaced en dash, sparingly).
- Keep China-politics work unattributable (not relevant to this paper, but standing).

## Where things stand

### Frozen v1 (tag `guangzhou-wp-2026-12-04`, 342 settings)
Reproduces exactly on NumPy 2.5.5 (342/342; max diff 0 except R2zk 5e-16). v1 was calibrated to four LOCAL/literature screens (paper Table B8): pre-zhongkao tutoring 15-30 % (19.75 % one Guangzhou school; 20.1 % national, 2025), senior-high tutoring 20-40 % (39.6 %, first-tier city, 2018-19), wealth share of zhongkao variance 8-17 % (PISA B-S-J-Z), top/bottom quartile tutoring ratio 2.5-6.0 (CIEFR). Inventory of every v1 headline number: Trey's upload `PAPER_BASELINE_NUMBERS.md` / `paper_baseline_numbers.csv` (also `atlas-discovery/reports/gz-cfps/`).

### v2 (spec `research/guangzhou-v2/reports/V2_SPEC.md`, tag `guangzhou-v2-spec-2026-12-13`, run complete)
Adds wealth share of home advantage (HOME_WSHARE) and wealth-selected boarding (BOARD_SEL); built on the CFPS recalibration (DeepSeek's `guangzhou-cfps-recal`), which replaced v1's local tutoring screens with Yang's NATIONAL CFPS moments (0.678 in 2020, 0.375 in 2022, gradient 0.265). That swap of a 2025 local ~20 % for a 2020 national 68 % was never flagged; it should be revisited.
Results: `research/guangzhou-v2/reports/V2_RESULTS_2026-12-13.md` (also on the Bridge). Kept B = 297; gap 22.0 pp (v1 25.72); Shapley home 49 %, teachers 24 %, routes 12 %, tutoring 11 %; tutoring break-even k = 6; Paper C understatement reverses with selection on gains (g between 0 and 0.5); Sobol: with a halved HOME range, the wealth share of home advantage is the largest uncertainty.
**Core limitation:** in v1/v2 tutoring take-up is IMPOSED (a formula tuned to targets), not chosen; the ban removes tutoring mechanically.
Not yet in the results file: Sobol all-halved design (`battery/results/sobol_allhalf_N2048.csv` on server/pulled, not analysed) and Yang's black-market scenario (participation 0.334, part gap 0.72, elite gap 22.75 pp, `docking/results/yang_dock.json`).

### Docking with Yang (2026) — what was done and why it was the wrong question
Yang's code ran unmodified on the server GPU (CuPy 14.2): baseline participation 0.643, income gradient 0.76 (CFPS 0.265), full ban cuts his elite gap 24.7 -> 14.0 pp; ours barely moves. That is output-vs-output; it cannot say whether our findings survive his assumptions. Trey wants an **executable literature review**: port Yang's published mechanisms into our model (v2.1).

### v2.1 (IN PROGRESS, nothing valid has run)
Spec: `research/guangzhou-v2/reports/V2_1_SPEC.md` (tag `guangzhou-v2.1-spec-2026-12-13`; Correction 1; "Plan for amendment 1 (PROPOSED)").
Code: `research/guangzhou-v2/v2_1/` — `yang_choice.py` (Yang's household tutoring decision, NumPy port; reviewer confirms it matches his decision block line by line), `build_gz_v61.py` -> `gz_v61.py` (hook before `head_other`), `run_v21.py`, `yang_steady_baseline.npz` (from his converged baseline CSV).
Only a 2-setting smoke test ran, with the wrong (initial) income distribution: participation 2 %. Discarded; kept as `results/v21_smoke_initial_dist.csv` on the server.

**Blind review of the plan: `research/guangzhou-v2/reports/V2_1_BLIND_REVIEW.md` (29 findings, 6 BLOCKERS). Read it before any code.** Blockers:
1. Omega misread: Yang applies omega to spending inside the CES (skill uses T(es, omega p)); carried share of the exam gain is ~0.50, not 0.308.
2. hp undefined when income = Guangzhou/U: in Yang income and human capital are one object (budget, theta hp, policy-function x-axis).
3. U is not free: his unit is the 2010 national weighted median equivalised household wage income (real 2010). Trey lacks 2010; anchor via es (public-school spending) from 2020/2022 plus CPI, then calibrate p0 to the local participation target, report U/U_def.
4. His Delta_j are college wage premia; applying them at the zhongkao is wrong; zhongkao value must run through our model's P(college tier | HS track).
5. Gaokao choice under-specified (double budget, two inputs in one CES). Recommendation: drop from v2.1.
6. Gaokao thresholds mix rank bases.
Also: none of our "Guangzhou" checks are actually Guangzhou figures; the 297 settings were selected on national CFPS moments; his baseline is not converged by his own criterion (0.048 vs 0.01); his child-consumption policy zig-zags; omega and DECAY double-discount; phi = 3.5 is an assumption, needs a sweep; Guangzhou census parent education and Guangdong college lines exist but are unused.

### Trey's CFPS script (NOT yet run)
`research/guangzhou-v2/v2_1/trey_cfps/cfps_aggregates_v21.py`. Aggregates only, n<30 suppressed. 2020 and 2022, national / Guangdong / Guangdong urban: household income medians (incl. equivalised), tutoring participation ages 12-18 / 12-15 / 16-18, intensity, gradient (Yang's and our top-40 minus bottom-40), parent education tiers, public-school spending (es anchor). Tested only on synthetic data. A blind Opus review was launched (report to `v2_1/trey_cfps/SCRIPT_REVIEW.md`); **check whether it exists before giving Trey the run command.** Run command for Trey:
`python3 ~/code/atlas-of-education/research/guangzhou-v2/v2_1/trey_cfps/cfps_aggregates_v21.py --data ~/Downloads/CFPS --out ~/Desktop/cfps_v21_aggregates.json`

### Yang inventory (what he has that we don't)
`research/guangzhou-cfps-recal/reports/YANG_INVENTORY.md`. His waves 2010-2022 (no 2024). His extra years give: participation series 0.286 (2014), 0.265 (2016), 0.550 (2018), 0.678 (2020), 0.375 (2022) — 2020 is a peak; gradient 0.265 (needs 2018); admission sensitivity 0.588 (panel); omega 0.308; es 0.1826. He has no Guangzhou/Guangdong estimate and no wealth, boarding or school-stage numbers; he says his numbers should not be transferred without local recalibration. Everything in his model except admission thresholds is national.

## Server
AutoDL: `ssh -i ~/.ssh/autodl_claude -o IdentitiesOnly=yes -p 40537 root@connect.westc.seetacloud.com` (128 cores, RTX 4080 SUPER). Repo copy at `/root/autodl-tmp/gzv2`. Python `/root/miniconda3/bin/python` (NumPy 2.5.5, pandas 3.1.2, CuPy 14.2 cuda13x). **Idle; nothing running.** Trey decides whether to keep renting it.

## Next steps (proposed, need Trey's go)
1. Get the script review; fix; Trey runs it; aggregates to the Bridge.
2. Revise the v2.1 plan for blockers 1-4 (+ drop gaokao choice), using Trey's aggregates for income unit, Guangdong participation and parent tiers; label all borrowed national values.
3. Blind review of the revised plan; then smoke test; then full run on the 297 settings (~30 min server).
4. Revisit v2's national-for-local target swap.
