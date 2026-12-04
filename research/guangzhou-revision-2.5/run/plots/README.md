# Revision 2.5 result figures

Generated on the run server from the saved Revision 2.5 outputs (no GPU; CPU only, 22 bootstrap workers,
matplotlib Agg). `r25_plot.py` is the plotting script (outside-repo provenance copy; it does not touch the
model code). `manifest.json` records the input files and SHA-256s, versions and figure list.

Figures:
1. `fig01_accepted_counts_090.png` — accepted settings per arm at the 0.90 screen.
2. `fig02_paired_changes_S_Sstar.png` — distribution of paired changes in S and S* among baseline-accepted settings.
3. `fig03_income_recalibration.png` — baseline vs income-recalibration arm levels.
4. `fig04_kindergarten_arms.png` — kg / kg_poor / rev25 arms compared.
5. `fig05_screen_threshold_sensitivity.png` — paired changes across screen thresholds 0.85/0.90/0.95.
6. `fig06_sorting_losses_bars.png` — sorting-loss summary bars (able poorer vs richer reaching a selective university; luck shares).

These visualize model sensitivities only; they are not facts about Guangzhou.

## Provenance note (fig06)
`fig06_sorting_losses_bars.png` on the box had a readability problem (a bar at 1.000 squashed the 6.0%/4.6%
luck bars). It was re-rendered from the same `manifest.json` numbers only — no values changed — and this
folder carries the readable version. `fig01`–`fig05` are byte-identical to the box output. `fig01`–`fig06` and
`manifest.json` remain derived only from the saved Revision 2.5 outputs.
