# Guangzhou v1.4 plan, revision 3 (13 Dec 2026)

Status: DRAFT r3. Not locked. Nothing has been run under this plan.

Reviews so far:

- `REVIEW_v13_opus_2026-12-13.md`: why v1.3 is not used.
- `REVIEW_v14_A_design.md` (Opus, research design): build with changes.
- `REVIEW_v14_B_implementation.md` (Opus, implementation): build with changes.
- `REVIEW_v14_Astra.md` (Astra, external): approve the scenario × effect table as sensitivity analysis; revise before
  locking.

Revision 3 adopts Astra's structure. Where the reviews conflict, the choice is noted.

## 1. What the paper gets (pre-declared)

**Primary outcome.** The rich40 minus poor40 selective-admission gap, in percentage points, among local pupils in the
top tenth of starting ability.

- Also reported: the same gap reweighted over the ten finer ability bands of §5.1, using common weights. Counts and
  successes are saved for each band × wealth group, empty cells are flagged, and the unadjusted gap is shown alongside.
- The population that sets each cutoff is stated:
  - ability decile: the whole cohort;
  - wealth groups: local pupils;
  - selective tier: top 10% of the whole cohort's gaokao.

**No pooled headline.** Each scenario × effect cell reports its own median and 5-95% range with counts. Equal-weight
pooling across cells is not used. The 342-setting v1 ensemble stays in the paper as a frozen historical comparison
until replacement outputs exist.

**Two comparisons, on the same 5,120 world IDs:**

- **Refitted:** at each effect, demand is solved again. The comparison reports fit per statistic, the median gap and
  5-95% among compatible worlds, and counts. Differences between columns mix changed demand with changed membership.
  Retained fractions reflect the parameter ranges and sampling; they cannot rank which paper is right.
- **Paired:** each scenario is fitted once at the reference point (pre 0.10 SD, post 0.05 SD; design choices). Efficacy
  then varies with demand parameters and random draws held fixed. Every reference world is kept even if it later misses
  a benchmark, and per-world changes are computed before taking quantiles. Downstream assignments and purchases are
  recomputed. Refits are also compared on the intersection of accepted IDs, with the size printed.

## 2. Scenarios

Each scenario's targets and measurement draws are fixed per ID across effects. One common CFPS income measurement is
used for every CFPS comparison, in all scenarios.

| Scenario | Later regime (with ban) | Earlier regime | Status |
|---|---|---|---|
| **CFPS-academic** (primary) | 2022 national: 0.224, Q4/Q1 2.162 (Q1 0.142, Q4 0.307) | 2020 national: 0.251, 2.404 | Guangdong 2022 0.180 as a geographic sensitivity |
| **CIEFR / literature** | 0.201 | 0.381, 3.97 | **Provisional composite stress test** until each number's table, year, ages, window and grouping are documented. Liu kept separate |
| **Yang (2026)** | 0.375 | 0.678 | **Broad-participation stress test**: ages 12-18, spending OR classes, so it reuses CFPS. An assumed fraction receiving effective academic tutoring (0.25 / 0.5 / 1.0) is shown |

**Policy vs calendar.** CFPS falls by 2.7 points from 2020 to 2022, but that period also includes pandemic disruption.
For each source, 0%, 50% and 100% of the fall is attributed to the ban, keeping the later regime fixed. For CFPS, the
implied no-ban rates are 0.224, 0.2375 and 0.251.

- The fit targets are the later level and gradient plus the stipulated no-ban level.
- The earlier gradient is reserved as a check under 100% attribution.
- The ban's income gradient is set by stated assumption (three variants), not solved, because three free parameters
  cannot fit four targets.

**Measurement model (option ii, Astra; differs from review B's simpler multiplier).**

- The model draws an academic exposure flag A. The survey report M (tutored in a term month) is drawn conditional on A
  with coverage c, so P(M) = P(A)·c. Coverage c ∈ {1.0, 0.75, 0.5} is saved.
- The same measurement applies to the income and rank comparisons. A robustness variant lets coverage rise with
  income.
- Exposure horizon: "during junior high (ages 12-15)". The cross-section of 12-15-year-olds is read as the annual
  exposure rate, under a stated age-to-cohort assumption.

**Senior high.** Term participation among academic pupils is fitted to 0.353 (2022, SE 0.031) / 0.336 (2020). Holiday
demand stays at its v1 draw, saved, and is not fitted. The income gaps by wave (0.023, 0.110) are holdouts.

*Conflict noted:* review B wanted term-or-holiday fitted to CFPS any-class, because v1 holiday draws push
any-tutoring to 0.7-0.8. Astra says keep holiday separate. Resolution: holiday stays unfitted, but its implied
any-tutoring rate is reported in every cell, with a sensitivity that scales holiday to CFPS any-class.

## 3. Rank (push-ahead) fit

- **Purchases depend on prior performance:** the pre-tutoring index plus noise. Reported class standing is generated
  after the share of the gain earned by interview time, τ ∈ {0, 0.5, 1}, with reporting noise σ ∈ {0, 0.3, 0.6}.
- **Fit all three CFPS take-up rates** (top / middle / bottom rank category), not one ratio, with a weighted residual
  loss. The weights are inverse sampling variances from the new CFPS export (section 5). Category sizes are the CFPS
  weighted shares in the joint sample (2022 codes 1-2 = 0.533, not 0.55).
- **Profile the loss over selection strength** at every effect.
  - Scan the bounded parameter first, then refine. Save the best residual, flag multiple minima, and validate marginal
    cases on independent seeds.
  - Two variants: selection allowed to be remedial (negative), and a non-negativity restriction.
- **Failure classes, reported separately:**
  - numerical failure;
  - simulated sampling variation;
  - failure to fit within the declared bounds.

  A poor fit limits the joint assumptions about selection, timing and efficacy, not efficacy alone.
- **Within-school rank stands in for within-class rank.** This assumption is stated (streamed classes).
- **Holdout:** rank by income half (2022: lower-income top/bottom 0.204/0.127, higher-income 0.247/0.130). This is an
  internal check, since the data overlap with the fit.

## 4. Socioeconomic checks (reported as separate screens, never tuned)

Outcomes are saved and reported for:

- (a) unscreened worlds;
- (b) each screen alone;
- (c) all screens jointly.

Local and all-pupil results are shown side by side. Every transfer from a national survey to Guangzhou is marked.

1. **Wealth explains zhongkao scores.** Reported as three screens:
   - PISA-proxy 8-17%;
   - the paper's CFPS net-asset 7-19%;
   - CFPS income (like-for-like with the model's income-calibrated wealth).

   No single primary screen: this resolves review A's D1 the way Astra recommends. Reliability is named by convention:
   `r` is a correlation (loading), `rel = r²` a variance fraction. Both are unit-tested. The model applies outcome-side
   test noise when comparing with the short CFPS tests.
2. **Academic-track gap, probit scale.** Reported as a **diagnostic** until a matched denominator exists. The CFPS
   measure counts current ordinary senior high among those past junior high, with income cutoffs set before the
   restriction; that is not first admission among local pupils. Ages 16-17 are shown separately. The probit gap is
   plotted against the local academic share within each quota regime.
3. **Local demand < 0.9** (institutional; v1).

Guangzhou seat accounting is matched to documented admissions (year, cohort, public and private seats, quota,
occupancy). The local academic share is a diagnostic.

**Holdouts:**

- 2016 age-standardised tests by income;
- boarding among academic pupils (BOARD_SEL is drawn, so the holdout can fail; otherwise it is dropped);
- the senior-high income gradient;
- the all-pupil track outcome;
- overlap with v1's 342, appended as a separately labelled panel.

## 5. New CFPS aggregate export (before locking; aggregates only, cells of n ≥ 30, counts rounded)

Needed because exact probit and ratio uncertainty requires group SEs and covariances:

- Group means, SEs and covariances for every target and screen, with income quantiles recomputed within each replicate
  (linearised or replicate-based).
- Rank:
  - weighted category frequencies, and take-up by category in the joint sample (answered both items);
  - the marginal rate in that subsample;
  - kr425 question timing and labels.
- Track: ages 16-17 separately; first-admission proxies if the questionnaire has them.
- Senior-high term items: their reference period.
- Yang's population (ages 12-18, positive income, spending OR classes), for the stress-test row.

## 6. Effect grid and arms

- **Pre:** {0, 0.05, 0.10, 0.15, 0.30, 0.60, 1.00, 1.50}.
- **Post:** 0.05 throughout; post 0 and 0.15 crossed at pre {0, 0.10, 0.60}. That gives 14 combinations per scenario.
  - Post 1.5 is not run: a pupil who takes both term and holiday tutoring would get 3 SD.
  - Pre 1.5 is a stress test pending a written conversion from Yang's model to exam SD per episode.
- **Logged:** TUT_STD, both reference SDs, uptake overlap, realised gains. Reference scales are fixed for the paired
  contrasts.
- **Invariants checked:**
  - changing post alone leaves junior rank and track unchanged (stages before senior high are cached);
  - pre-exam takers under the ban are a subset of no-ban takers.
- **Saved for every successful run:** the full paper metrics vector (as in r2: deciles, top 5%, gates, destinations,
  channel gaps, displacement, income of poor winners, non-local exclusion, R2 true and noisy).
- **Shapley:**
  - all 64 coalitions on a reproducible probability sample across the whole fit range, with inclusion weights;
  - every coalition gap stored; the sum verified against full minus all-off;
  - the tutoring switch labelled "regular tutoring efficacy" (FT_EFF and displaced time remain);
  - an explicit no-purchase arm added.
- **Table 7:** baseline, INSURE off, U-shape off, both off, with the same estimators, plus a pre-exam panel and a
  CFPS-style regression. Paired coefficient minus true gain is saved.
- **Table 8 (Sobol):** stays on the v1 ensemble, or a separate design later.
- **Table 9:** includes unscreened worlds.
- **Table 10:** explicit group cutoffs.
- **§5.6:** boarding × policy arms at the reference point.

## 7. Governance and compute

1. Before the pilot, freeze:
   - the target file and ID list (5,120 from v1.3's fixed permutation);
   - test IDs (a separate 200) for development;
   - bounds and reporting rules;
   - the code hash.

   Post them to the Bridge with a timestamp.
2. Keep a dated change log, including v1.3's population switch.
3. Report counts at each stage, including joint and conditional shares: attempted, institutionally eligible, solved,
   retained.
4. Expansion rule for sparse cells (fewer than 50 compatible worlds): show the cell, its counts and the 50 nearest worlds
   as diagnostics. Never widen bands after looking.
5. The pilot is 100 worlds on test IDs, timed end to end, including decomposition. Wall time for the full run is
   projected from measured throughput.
6. **Engineering:**
   - single-threaded BLAS; workers equal to cores plus one;
   - `as_completed` with append and resume;
   - a fixed schema; committed code only;
   - new random streams [SEED, i, 44] and spawn(16)[14-15].
7. **Rough cost:**
   - refitted: 3 scenarios × 14 cells × 3 attribution variants, at about 3 s per world-cell;
   - paired: cheap.

   Coverage, τ and σ are drawn per world, not crossed. Initial estimate: 150-250 core-hours, about 3-5 h on four
   16-core machines. The pilot will refine this.

## 8. Order of work

1. New CFPS aggregate export (section 5): Claude writes the script and runs it on Trey's files; aggregates only.
2. Source documentation for CIEFR and Yang.
3. Build gz_v14 and run_v14, and gate them (r2 gate list plus the invariants above).
4. Freeze and post.
5. Pilot on test IDs.
6. Full run.
7. Independent review of the results before anything goes into the paper.
