# Independent review of v1.3 (Opus subagent, 13 Dec 2026)

This is the reviewer's report, condensed by Claude. The reviewer read the paper, the CFPS aggregates and the v1.3 code, and ran read-only checks on v1.3's first 3,000 worlds and on 6 kept worlds.

## Verdict: stop and change

The core design is sound: calibrate tutoring as an input, then filter on socioeconomic outcomes. The problems are in how the filters were constructed, and they are not to be used in the paper as they stand.

## Must fix

1. **The decomposition is computed only inside the R2 band 0.08-0.17.**
   - The band comes from PISA's socioeconomic index (ESCS), which is a noisy measure. The model's R2 is computed on true wealth.
   - A band corrected for measurement error, of about 0.125-0.27, moves the median gap from 24.2 to 29.1 points.
   - Fix: save the decomposition over a wide R2 range, and compute R2 on noisy SES.
2. **Push-ahead selection is solved on class rank before tutoring, but CFPS rank is self-reported after tutoring.**
   - On realised rank, the model's ratio rises with the effect size: 2.1-2.9 at the world's own effect, and 7-247 at 1.5 SD. CFPS reports 1.84-2.24.
   - This is the one CFPS fact that can discipline the tutoring effect size.
   - Fix: target realised rank plus self-report noise, and re-solve the selection at each effect size.
3. **The track filter uses CIEFR's income reliability in half the worlds,** although the target is a CFPS figure. The filter therefore partly chooses which tutoring dataset wins.
4. **The track filter compares raw rate gaps at different base rates.**
   - Academic share: CFPS 0.52-0.61; model local pupils 0.63-0.79.
   - Among R2-passing worlds, the gap correlates -0.63 with the academic share, so the filter selects worlds by seat share.
   - Fix: use the probit-scale gap (CFPS 0.177 in 2020, 0.199 in 2022), and save the top and bottom rates.
5. **Outputs the paper needs are not saved:** poor10/rich10, top 5%, R2 on gaokao, non-local exclusion, and the per-effect metrics.
6. **The paper's Section 5.4 claim is contradicted for pre-exam tutoring.**
   - Naive regression overestimates in all kept worlds: median 0.28 against a true 0.087.
   - The paper's Table 7 post-gate regression is not computed at all.
7. **Governance.** The track filter population was switched to local-hukou pupils after a smoke test kept 0 worlds, and before the targets were posted as locked. This must be disclosed.

## Should fix

- **No prevalence axis.** Take-up is pinned near 20%, so there is no executable literature review across CFPS, CIEFR and Yang. Fix: cross prevalence scenarios with the effect grid. Also sweep POST_EFF.
- **Definition mismatch.** The model's pre-exam flag covers tutoring at any time before the zhongkao, while CFPS measures take-up in a term month, which is a lower bound.
- **Ban size is incoherent.** No-ban and post-ban take-up are drawn independently. Fix: draw them as pairs from the same source.
- **The senior-high band mixes academic tutoring (0.34) with any class (0.49).**
- **Unused CFPS anchors:** senior-high tutoring by income (roughly flat), within-class rank by income (0.04-0.09), and the 2016 test gap (0.30-0.39 SD, R2 0.01-0.03).
- **BOARD_SEL exists in the model,** contrary to TARGETS.md.

## Fine

- The solver converges: 25 of 2,889 worlds missed calibration, and all are reported.
- Shapley values sum exactly to the total.
- Seeding is deterministic, and the same pupils are tutored across arms.
- The effect grid holds take-up fixed.
- Survival is ample.
