# Revision 1.6: family input during senior high and the role of boarding

Revision 1.4 lets family wealth add to learning only before the zhongkao; that home advantage then fades at DECAY.
This folder adds continuing family input in senior high, cut back for boarders.

- `gz_v5.py`: Revision 1.4 model plus `HOME_HS` (share of the faded home advantage restored by continuing family input, day pupils), `BOARD_HOME` (boarders' share of that input) and `BOARD_SHARE` (0.846, beds / plan in the 2026 public inventory). `HOME_HS=0` reproduces Revision 1.4 exactly; boarding is drawn from its own random stream.
- `sweep_home.py`: the published 1,024 settings and seeds, plus HOME_HS ~ U(0,1) and BOARD_HOME ~ U(0,0.5). Asserts the Revision 1.4 arm matches `draws_published_1.4.csv` for every draw. Output `draws_home.csv`; `summarize_home.py` writes `summary_home.json`.
- `boarding_contrast.py`: full continuing home input with boarders cut off, versus everyone as day pupils. Output `boarding_contrast.json`.

Requires Python 3 and NumPy (`sweep.py` and `ranges.json` are the published Revision 1.4 files). Each script runs in under a minute on four cores.
- `export_dials.py`: writes `public/guangzhou-explorer/dials.json` from `draws_fit4.csv` (the 20,480 fitted-design runs of Revision 2.3, with tutoring effects in exam-score SD units and the boarding and route-bonus corrections, 735 accepted): fourteen dial inputs (including DYN_COMP and GROW), the accepted flag and the outcomes, as integers in units of 0.0001. The explorer's "Set the dials yourself" section weights these saved runs by closeness to the dials a reader sets; it runs no simulation. Run `export_explorer.py` afterwards to refresh the served hashes.

Revision 2.3 analyses (Python 3, NumPy, pandas, matplotlib; each reads `draws_fit4.csv` and runs in a few minutes):
- `analytic_benchmark.py` with `ANALYTIC.md`: the linear-Gaussian condition for when richer pupils are ahead at equal scores, checked against a minimal linear simulator (`analytic_grid.csv`) and against the 735 accepted settings of the full model (`analytic_settings.csv`, `analytic_summary.json`).
- `phase_map.py`: the DECAY by DYN_COMP phase diagram (`phase_map.csv`, `phase_boundary.json`, `paper-figures/fitted-figure-4-phase.png`).
- `naive_vs_true.py`: naive tutoring regressions on the synthetic pupils against the model's true effect (`naive_vs_true.csv`, `naive_vs_true_summary.json`).
- `paper_numbers.py`: the remaining numbers quoted in the paper (`paper_numbers.json`). `make_paper_figures.py` draws paper Figures 1 to 3.
