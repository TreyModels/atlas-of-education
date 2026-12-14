# Boarding channel checks — frozen Guangzhou baseline

The script imports the unchanged frozen model and performs additional paired scenarios across the 342 baseline settings, 40,000 pupils per setting, using original seeds. Output results.csv contains per-setting values. The original baseline, source files and manuscript were not changed.

All 342 baseline settings reproduced the archived T, S, S*, poorer-40 and richer-40 results within 1e-12. The script also verified that the tutoring-only scenario leaves the per-pupil home-support array unchanged, that the home-only scenario leaves boarding status unchanged, and that tutoring-only leaves holiday participation probabilities unchanged. These are not independent empirical validations.

- Tutoring access only: set BOARD_LINK=False and BOARD=False so all get the day-pupil term-tutoring demand formula; preserve original boarding assignments and home-support structure.
- Home support only: set BOARD_HOME=1, retaining boarding status and its term-tutoring access rule. Higher home support can alter skill ranking and thus downstream tutoring demand; this is not a fixed-demand intervention.
- All day: set BOARD_SHARE=0, the existing all-day arm; both channels change.

Outcome is the rich-minus-poor admission gap (percentage points) among local pupils in the top tenth of starting ability. Each reported change is paired within a setting relative to its baseline. Median changes: tutoring-only +0.3715 pp; home-only +0.4277 pp; all-day +1.0101 pp. Mean changes: +0.4701, +0.8638, +1.3404 pp. 5th–95th percentile ranges (linear interpolation): tutoring-only −0.2702 to +1.6817 pp; home-only −0.0440 to +3.1469 pp; all-day −0.0945 to +3.8198 pp. Positive counts: 255/342, 275/342, 315/342. Mean per-setting interaction (combined minus both one-channel effects) +0.0066 pp, median 0.0 pp, 5th–95th −0.4994 to +0.4736 pp. Medians of paired effects do not need to add.

The paper's approx. 1.21-point change subtracts separate arm medians, 26.93 minus 25.72, rather than the median of each setting's paired changes. They are different summary statistics, not necessarily contradictory. This check says nothing about the share of the observed boarding effect, real-world causality, session counts, holiday substitution, all possible boarding pathways or historical expansion. Both mechanisms remain assumptions in the model. Equal tutoring-price/quality and other baseline assumptions apply. Home and tutoring demand interact via modelled skill and rank, so these scenarios are not a unique causal decomposition.
