# F14r: performance-based pre-exam demand (spec, 13 Dec 2026; frozen before running)

**Question.** In F14-B, under the frozen wealth-only demand, large pre-exam effects (0.6 SD and above) drive bottom-of-class
take-up far below CFPS's 12%. Can a demand rule in which families respond to prior grades reconcile those effects with the
CFPS class-rank pattern? This covers remedial demand (weaker pupils buy more), push-ahead demand (stronger pupils buy
more), and bottom suppression (the weakest buy less, everyone else is flat). Trey chose this test on 13 Dec 2026. It is
Astra's suggested alternative demand function.

**Model.** `gz_v5r.py`, built by `build_gz_v5r.py`: one asserted insertion before the pre-exam draw in gz_v5.

- **Prior performance.** The within-class percentile of the no-tutoring score:
  `tal + jteach + HOME·logw + kindergarten term + NOISE·eps_zk`. These are the same draws the model uses for zk, so the
  measure is what the zhongkao would be without tutoring.
- **Linear rule.** Demand multiplier `1 + PRE_PERF·(2·pct − 1)`, with PRE_PERF ∈ {−1, −0.75, −0.5, −0.25, 0, 0.25, 0.5,
  0.75, 1}. Negative values are remedial.
- **Bottom-suppression rule.** Multiplier `(1 − PRE_BOTTOM)` below the 9.69th class percentile (the CFPS bottom share),
  with PRE_BOTTOM ∈ {0.25, 0.5, 0.75}.
- **Constants.** Overall expected take-up is held at the frozen value by rescaling, so only who buys changes, not how
  many. The wealth gradient, the ban and every other input stay at the frozen values. The pre-exam uniform draw is
  unchanged (common random numbers).

**Grid.** 342 settings × PRE_EFF {0, 0.15, 0.30, 0.60, 1.00, 1.50} × 12 demand variants = 24,624 runs, plus one gate run
per setting. Every run is the with-ban arm, compared with CFPS 2022.

**Saved.** The full F14 `outcomes()` vector for every run:

- gap; T, S, S*;
- rank take-up by class and grade category;
- the take-up level and Q4/Q1 ratio;
- senior-high and track statistics;
- the regressions (pre-exam bias est_iii − true_pre, and post).

**Reported (descriptive; no significance thresholds):**

1. **Profile.** For each setting and PRE_EFF, the minimum class-rank loss across the 9 linear values. Also reported:
   - the minimising PRE_PERF;
   - the minimum restricted to PRE_PERF ≥ 0;
   - the minimum over the bottom-suppression variants;
   - the gap and the pre-exam regression bias at each minimum.
2. **By PRE_EFF:**
   - the median profiled loss;
   - the share of settings whose profiled loss is at or below their own loss under frozen demand at PRE_EFF = 0;
   - the median gap at the profiled minimum.
3. **Grade rank**, as a sensitivity.
4. **Whether take-up is held:** the spread of `pre_all` across variants within a setting and PRE_EFF.

**Gates.**

- `gz_v5r` with no selection reproduces each setting's archived metrics to 1e-12 (342/342).
- With PRE_PERF = 0 and no bottom rule, the PRE_EFF arms equal F14-B's rows exactly. This is checked on gap and rank
  rates against `f14_ab.csv`.
- Overall take-up across variants is within 0.005 of the PRE_PERF = 0 run.

**Interpretation limits.**

- Selection is on true prior performance. Rank reports in CFPS are noisy and coarse.
- A good fit at a large effect shows only that the CFPS rank data cannot rule that effect out. It does not show the
  effect is true.
- The track and senior-high discrepancies from F14-A are not addressed here.

## Amendment 1 (after blind Opus review, before the full run; only a one-setting timing run had happened)

1. **Primary comparison.** At each PRE_EFF the profiled loss (the minimum over demand rules) is compared with the
   profiled loss at PRE_EFF = 0. The comparison with frozen demand at 0 is secondary. Profiling adds freedom, so a
   comparison against a single frozen loss would favour large effects.
2. **The wealth gradient is not frozen.** Prior performance carries home and talent-wealth links, so selection changes
   the Q4/Q1 ratio. At each minimum we report `pre_ratio_q4_q1`, whether it lies in the Revision 2.6 band 2.5-6.0, and
   a profile restricted to variants inside that band.
3. **Prior noise.**
   - The main variants use the zhongkao noise in the prior (families in effect foresee exam-day luck). This is an
     **optimistic bound** for fitting the rank data.
   - Added: `lin_indep`, the linear rule with independent prior noise (`SeedSequence(seed).spawn(9)[8]`), at PRE_EFF
     ∈ {0, 0.6, 1.0}. That gives 99 rows per setting.
4. **Gates.**
   - Take-up holding: `pre_p_mean` must equal the lin-0 row to 1e-9 (expected take-up). Realised `pre_all` spread is
     descriptive only.
   - Gate 2: lin-0 rows equal F14 `pre{e}` rows on every shared outcome column, compared as strings.
5. **Saved:** `pre_p_mean`, the rescaling factor `resc_k`, and `clipped_share`. The number of minima at the grid
   boundary (±1) is reported.
6. **Loss.** The class-rank loss is SPEC_F14 §A: the two-contrast loss with the CFPS 2022 replicate covariance
   (`f14_summary.rank_loss`).
7. **Limit.** There is no combined linear + bottom variant.
