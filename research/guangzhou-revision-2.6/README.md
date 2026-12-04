# Revision 2.6: who buys tutoring

Built and run 4 Dec 2026 on Trey's MacBook (8 cores, 865 s for 20,480 settings x 2 arms).

**Why.** Revision 2.5 matched overall tutoring rates but put pre-zhongkao tutoring far too much in rich families:
top/bottom wealth-quartile take-up 9.5 to 1 (no setting below 6.4). CIEFR-HS 2025 (Wei Yi 2026, figure 3, p. 8; see
`../guangzhou-revision-2.5/part_d/PART_D_TUTORING_BY_INCOME.md`): academic tutoring 36.9% in the top consumption quartile,
9.3% in the bottom, ratio 4.0. The cause was structural: no-ban demand was PRE_SHARE * 2 * wealth rank (7 to 1 before any ban).

**Change.** `PRE_SLOPE` in `gz_v5.py` (line 130): demand = PRE_SHARE * (1 + PRE_SLOPE * (2*wealth rank - 1)). 1.0 reproduces 2.5
exactly (`test_rev26_switch.py 100` PASS; `../guangzhou-revision-2.5/test_rev25_switches.py 100` PASS; the rev25 arm matches the
saved 2.5 results to 1e-15). Drawn U(0.2, 1.0) on stream 28. Fourth fit target: quartile ratio 2.5-6.0.

**Result.** 342 of 20,480 settings pass all four targets (rev25 arm: 0). Quartile take-up 9.3% / 37.4% (ratio 3.9). Headline:
able poorer 56.7%, richer 82.8%, S 1.048, S* 1.364 (above 1 in all 342). See `summary_rev26.json`, `sorting_losses_rev26_summary.json`.

Rerun: `python3 test_rev26_switch.py 100; python3 rev26_sweep.py 0 20480 8; python3 summarize_rev26.py; python3 sorting_losses_rev26.py`
