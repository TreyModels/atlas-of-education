## Appendix C. Data and code availability

- **Repository:** github.com/TreyModels/atlas-of-education, branch `claude/guangzhou-2.4-spec-switches` (to be tagged as a fixed release before circulation).
- **Model:** `research/guangzhou-revision-1.6-home-input/gz_v5.py` (one function, `run()`).
- **Main design** (20,480 settings, four fit targets, screen; 342 kept): `research/guangzhou-revision-2.6/` — `rev26_common.py`, `rev26_sweep.py` (ran in 865 seconds on an 8-core laptop), `rev26_results_0_20480.csv`, `summarize_rev26.py` → `summary_rev26.json`, `sorting_losses_rev26.py` → `sorting_losses_rev26_summary.json` (Sections 6.1–6.3, 6.7), `baked_in_check.py` → `baked_in_check.json` (which directions are fixed by assumption).
- **Every comparison on the main design:** `research/guangzhou-final/` —
  - `final_common.py` (rebuilds each kept setting exactly; extension values reuse their original random streams);
  - `final_arms.py` → `final_arms.csv`, with `final_gate.txt` (the base arm reproduces the saved main results in 342 of 342 settings): sources switched off, tutoring, boarding, the second gate, kindergarten, the 2021 restriction, the extensions and the observational regressions (Sections 6.2, 6.5–6.9);
  - `final_appendix_b.py` → `final_appendix_b.json` (Appendix B1, items 2 and 8);
  - `final_repeats.py` → `final_repeat_ban.csv`, `final_repeat_full.csv` (fresh cohorts; cohorts of 151,000);
  - `final_campus.py` → `final_campus.csv` (216 real campuses at equal seat supply);
  - `final_sobol.py` → `final_sobol_N4096.csv`, `final_sobol_summary.json`, with `final_sobol_gate.txt` (the sensitivity design rebuilds the main inputs exactly);
  - `final_summary.py` → `final_numbers.json`;
  - `make_figures.py` → `figures/`;
  - `render_paper.py`, which writes every number new to this draft into the text from these files and logs each one in `PAPER_DRAFT.md.tokens.tsv`.
- **Stress tests of the assumed direction** (Section 6.5): `research/guangzhou-revision-2.7/` — `rev27_test.py`, `rev27_results.csv`, `rev27_summary.json`; switches off reproduce the main results (`rev27_gate.txt`).
- **Income evidence:** `research/guangzhou-income/`. **Source verification:** `research/guangzhou-revision-2.5/part_c/PART_C_SEARCH.md`.
- **Number and citation audits** (December 2026): `research/guangzhou-final/audit/PAPER_AUDIT_2026-12-04.md`; corrections are in the branch history.
- **Earlier designs:** `research/guangzhou-revision-1.6-home-input/`, `research/guangzhou-revision-2.4/` and `research/guangzhou-revision-2.5/` hold the project's earlier designs and runs. They are kept as a record and are not used for any result in this article.
- **To rerun:** in `research/guangzhou-revision-2.6/`, `python3 rev26_sweep.py 0 20480 8`, `python3 summarize_rev26.py`, `python3 sorting_losses_rev26.py`; then in `research/guangzhou-final/`, `python3 final_arms.py 8`, `python3 final_appendix_b.py 8`, `python3 final_repeats.py 8`, `python3 final_campus.py 8`, `python3 final_sobol.py check`, `python3 final_sobol.py run 4096 8`, `python3 final_sobol.py analyze 4096`, `python3 final_summary.py`, `python3 make_figures.py`, `python3 build_paper.py` and `python3 render_paper.py paper_full.tmpl.md ../guangzhou-revision-2.5/paper/PAPER_DRAFT.md`.
