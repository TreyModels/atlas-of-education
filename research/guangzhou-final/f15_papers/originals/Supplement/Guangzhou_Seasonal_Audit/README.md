# Guangzhou • Seasonal tutoring sensitivity audit
13 December 2026 | Exploratory post-freeze analysis

Start with guangzhou-final/full_summary.csv. Each row covers the same 342 retained settings from the tagged release, each with the original 40,000 pupils. There is no new screening or refitting. The draw IDs and archived checks come from selected columns of final_arms.csv and final_shapley.csv from [the frozen source](https://github.com/TreyModels/atlas-of-education/tree/guangzhou-wp-2026-12-04/research). All required model modules are included.

## Reading the files

* full.csv gives the paired draw-level data. gap is the percentage-point difference in selective placement between the richest and poorest 40% of local households among pupils in the top tenth of starting ability. delta subtracts that draw's baseline gap. p05 and p95 describe variation in those paired changes.
* gain is the mean direct gain among recipients of ordinary term or holiday tutoring. beta is the participation coefficient for academic pupils adjusting for log wealth and zhongkao score. shortfall equals gain minus beta. All three use the frozen tutoring-free score SD. residual is the coefficient after removing direct gains. The negative column counts zero or negative coefficients. below counts coefficients below the recipient mean. Summary values are medians except for counts, percentiles and the attribution measures below.
* phi is the mean six-mechanism Shapley contribution of ordinary pre- and post-gate tutoring together, in percentage points. share divides it by the mean explained gap, as a percentage. The separate full-time channel stays fixed. Changes in this contribution arise entirely from reweighting ordinary senior-high gains.
* demand.csv and demand_summary.csv repeat the regressions after removing the wealth-relative demand rule (no_rank), flattening the U-shaped rule (no_tail), or both. Demand changes are applied to the original settings without rescreening.

## Scenarios

The original model draws term and holiday participation once over senior high. It adds POST_EFF times an ability multiplier for each participating period. The weights below modify those increments. These are hypothetical sensitivities. No observed hours were converted to SD. The simulation cannot distinguish weekdays from weekends.

| Key | Term | Holiday |
|---|---:|---:|
| base | 1 | 1 |
| h75 | 1 | .75 |
| h50 | 1 | .5 |
| t50 | .5 | 1 |
| t25 | .25 | 1 |
| t0 | 0 | 1 |
| half | .5 | .5 |
| double | 2 | 2 |
| zero | 0 | 0 |

cap gives one increment for any participation, including both periods. same_ scenarios rescale weighted gains within each draw to preserve mean recipient gain, using the unmodified school system for the scaling factor within each demand specification. That factor is held constant across the Shapley combinations. This isolates timing at fixed average benefit. It can substantially increase holiday gains when term gains are suppressed. The zero scenario is a diagnostic with purchases fixed.

## Computation

Run in a Linux Python environment with numpy and pandas, using fork multiprocessing.

    cd guangzhou-final
    export OPENBLAS_NUM_THREADS=1
    python seasonal.py full
    python summary.py full
    python demand.py
    python validate.py

The score adjustment uses the additive final gain in gz_v5.py and ranks the adjusted effective scores again for 4,000 places. Participation and route assignments precede the score change. The regression uses residualised participation. Each draw checks the baseline gap, participation, recipient mean and coefficient against the archive within 1e-11. validation.csv compares selected alternatives against direct edits to the model equation and ordinary least squares. For the Shapley update only the 32 combinations with tutoring active can change. The program adds their factorial-weighted gap changes to the archived contribution. The all-off gap is unchanged. The original scripts and source remain unchanged in the upstream repository.

## Evidence on units

[Ryu and Kang (2013)](https://doi.org/10.1111/asej.12002) estimate effects of expenditure changes. [Kang and Park (2014), p. 18](https://www.kdi.re.kr/upload/10152/Paper_9.pdf) report subject-specific participation comparisons. Neither establishes a common annual effect for Guangzhou. The model parameter is a scenario assumption per participation period. A smaller increment can represent a smaller net advantage over supervised study, but the simulation does not directly measure the displaced activity.
