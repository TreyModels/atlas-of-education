# Regenerated evidence (14 Dec 2026, MacBook)

Regenerated, not original: no archived output existed for these results. Each script runs the frozen design
(final_common.py / final_shapley.py, unchanged) and refuses to write unless its gate passes.

extreme_decile_and_T.py -> extreme_decile_and_T.csv, gate.txt (342/342, 0 mismatches vs final_arms.csv at 1e-12)
- 2026c Section 5: paired median change in the rich10 - poor10 gap: no tutoring -2.81, no home -23.93 (paper: 2.8, 23.9).
  Arm medians poor10 44.35 / 45.32 / 62.09 and paired changes +1.56 / +17.77 reproduce 2026b Table F3.
- 2026a Table 3 note: median T under the eight Table F9a interventions 1.588 (bonuses off) to 1.784 (SEG 0.9),
  baseline 1.725 (paper: 1.59-1.78, 1.72). The 40/40 gap changes equal f9_f10_reconstructed/F9a.csv to 3e-14, so these
  are the same simulated cohorts.

d2_shapley.py -> d2_shapley_per_setting.csv, d2_summary.json, d2_gate.txt, d2_run.log
- 2026b Table D2: all 64 Shapley coalitions on the no-wealth-R2-filter ensemble (753) and the absolute-gap tutoring
  ensemble (324; pre_q4 - pre_q1 in 0.207-0.345 replaces the quartile ratio). Gate: 844/844 base coalitions reproduce
  rev26 metrics at 1e-12; the 342 frozen settings match final_shapley.csv. Every D2 cell reproduces:
  753: T 1.642, gap 24.13, shares 58.81 / 20.87 / 10.94 / 9.40 / 2.66 / -2.68%;
  324: T 1.724, gap 25.58, shares 58.64 / 21.25 / 10.73 / 9.46 / 2.59 / -2.68%.

Run: OPENBLAS_NUM_THREADS=1 python3 extreme_decile_and_T.py 6 (81 s); python3 d2_shapley.py 6 (1,249 s).
