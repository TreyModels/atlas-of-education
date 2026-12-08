# Guangzhou social-capital experiment

This is an experimental copy of `gz_v5.py` from Atlas branch `deepseek/guangzhou-cfps-recal`, commit `fda4165809cc8926ac1871d1cfbaf2bd0fd78bb3`. The original model and results are unchanged. The new parameters are scenario assumptions, not measured effects.

- `SOC_CORR` (default 0.5) is the correlation coefficient used in constructing a latent score from standardized wealth rank and independent normal noise; rank transformation means it is not exactly the resulting Pearson correlation.
- `SOC_ACCESS` (0–1, default 0) reduces the effective restriction for well-connected households and increases it for less-connected ones. No ban means no access effect. Existing `BAN_GRAD` remains active unless the caller sets it to zero: combined scenarios are not separately identified.
- `SOC_QUALITY` (0–1, default 0) multiplies existing pre- and post-gate tutoring effectiveness by `1 + SOC_QUALITY * network_score`. It can overlap with `EFF_SLOPE` and HOME; do not interpret their effects as uniquely identified. Full-time preparation is unchanged.
- `SOC_BOARD_TIME` (0–1, default 0) reduces term-time participation probability for boarders. The baseline already includes boarding-related demand effects, so this is an additional hypothetical constraint, not an estimated boarding effect. Holiday tutoring and parental time are not yet modelled here.

The score uses a new deterministic RNG stream, leaving all original streams intact. At zero effect, all original output arrays are exactly equal for the smoke test. Results are exploratory and not estimates of Guangzhou social capital.

## Running

Requires Python, NumPy and pandas and a checkout of the experimental Atlas branch with its archived ensemble files. The runner defaults to the workspace checkout `../../work/atlas-social`; specify `--repo /path/to/atlas-of-education` elsewhere. For example:

```
python3 run_scenarios.py --repo /path/to/atlas-of-education --ensemble A --count 206 --output scenarios_A.json
```

`--ensemble B --count 660` runs the alternative ensemble. `smoke_results.json` contains three 40,000-pupil paired draws only; it must not be used as a population-level result. These runs have not been recalibrated to the new mechanisms and do not yet include Shapley decomposition, uncertainty summaries, or a network-by-income correlation sweep. Treat as executable research code requiring full audit before using in the paper.
