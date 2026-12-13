# Astra review of the F15 v2 papers: triage (14 Dec 2026, Claude)

Astra graded 2026c A (89), 2026a B (84), 2026b B (82); programme A. Notebook: `Guangzhou_review.ipynb` (this folder).
Replication against the committed CSVs: `replicate_astra_checks.py`
(`python3 -I replicate_astra_checks.py research/guangzhou-final`).

## Every number Astra computed reproduces exactly

| Check | Astra | Ours (committed CSVs) |
|---|---|---|
| F14r best loss, linear only, 0 / 0.15 / 0.3 / 0.6 / 1.0 / 1.5 SD | 2.46 / 3.14 / 2.95 / 3.09 / 4.75 / 14.45 | same |
| Settings no worse than zero, linear only | 100 / 21.6 / 29.2 / 41.5 / 9.6 / 0 % | same |
| Same, all 12 rules on both sides (0.6 SD) | 30 / 342 (8.8%) | same |
| Bottom-suppression wins at zero effect | 337 / 342 | same |
| Track gradient corr. with wealth R2 / 10-10 gap | 0.981 / 0.245 | 0.981 / 0.245 |
| Shapley recomputed from 64 coalitions | max error 1.07e-14 pp | same |
| Nonempty git fields in the three CSVs | 0 | (not rechecked; plausible) |

## Points, with verdict

1. **2026c: the 0.6 SD comparison is asymmetric. ACCEPT, text only.**
   Section 5.2 says about 42% of settings fit at 0.6 SD at least as well as their own best *linear* rule at zero.
   That is true but compares 9 rules at 0.6 SD with 9 at zero, while zero's best rule is bottom suppression.
   With all 12 rules on both sides: 30 of 342 (8.8%) at 0.6 SD; 8 (2.3%) at 0.15; 6 (1.8%) at 0.3.
   Proposed edit (5.2, after the 42% sentence): "If zero is also allowed its best rule, 30 of the 342 settings
   (9%) fit as well at 0.6 SD as at zero, and bottom suppression is the best zero rule in 337." Abstract and
   introduction: keep "0.6 SD remains compatible", add that the data favour no effect in most settings.
   No new runs needed.

2. **2026c: move the regression experiment ahead of the Shapley decomposition. DEFER to Trey.**
   Structural; worth doing before journal submission (IJED), not for circulation.

3. **2026a: abstract range 25.3 to 57.6 points is untraceable. PARTLY WRONG.**
   The seven extreme-decile medians are in the F13 supplement, `Guangzhou_Family_Split/guangzhou-final/summary.csv`,
   column `decile`, rows `common, 0.846`: A 57.58, B 52.96, C 48.38, D 42.82, E 37.57, F 30.69, G 25.28
   (264 common settings). The abstract is right. Astra's point holds only in that Table F13b prints the 40/40 gaps,
   not these. Fix: add a "richest vs poorest tenth" row to Table F13b in 2026b.

4. **2026a: first-gate gradient is about 3.5 times national CFPS. ALREADY KNOWN (handoff open item 3).**
   New and useful: the gradient tracks the wealth R2 screen (0.98) far more than the final placement gap (0.25).
   Worth one sentence in 2026a's limitations.

5. **2026a: pure reclassification experiment. ACCEPT as next compute, after circulation.**
   Freeze every pupil's outcome, vary only the ranking that defines "able". Separates relabelling from changed
   persistence of early advantage. Needs AutoDL and an Opus blind review of the spec first.

6. **2026a: restructure around Figure 2a. DEFER to Trey** (journal version, Comparative Education).

7. **2026b: Table C1 omits the academic-track eligibility mask. ACCEPT, text only.**
   Final gate selects the 4,000 highest route-adjusted scores among academic-track pupils from a 40,000 cohort,
   not the 90th percentile of all takers. Also list the 2.0 vs 0.5 tail/middle demand weights in C1.

8. **2026b: replication fragmented; empty git provenance; `final_common.py`, `naive_vs_true.py` missing from the zip.
   ACCEPT for the release, not for circulation.** `final_common.py` is in the Family Split supplement; check the other.
   A single release with a manifest (commit + SHA-256 per result file) and one entry point for F14 tables and Figure 3.

9. **2026b: F12, F14e and parts of G read as a research log. DEFER** (journal version).

10. **Yang note as a separate short paper. Already open item 4.**

## Recommended now (no compute)
Items 1, 3 and 7 are text edits to the tracked docx files. Everything else waits for after circulation.

## Follow-up (14 Dec): bounds on the 0.6 SD claim, revised after Astra's second note

Calculation kept (`f14r_chi2_bounds.py`); interpretation revised as Astra authorised.

- **Benchmark.** For one rule in one setting the loss is approximately chi-squared with 2 df if CFPS sampling error
  is the only error; 95% point 5.99. Taking the best of 12 rules makes it a lenient screen (intersection-union logic).
  Post-hoc diagnostic; the F14r SPEC fixed the loss as descriptive and the papers now say so.
- **Results (best of 12 rules below 5.99).** 342/342 at 0, 0.15, 0.30 SD; 290/342 at 0.60; 210/342 at 1.00; 1/342 at 1.50.
  The survivor at 1.50 is draw 16025, most remedial linear rule (-1.0), loss 5.844. Verified.
- **Dropped.** "1.5 SD is ruled out" (one setting survives) and "the data favour zero by about 3 to 1". The
  within-setting likelihood ratio, zero vs 0.60 SD, is 3.24 median with 12 rules, 1.29 with linear rules only,
  5th-95th percentile 0.90-22.84, and 1.08 comparing best attainable fits. Too dependent on aggregation to report as evidence.
- **Unpropagated error.** Simulation noise; sampling error in the CFPS rank shares the model uses to form its
  comparison groups (e.g. the 9.69th percentile bottom share); national vs Guangzhou.
- **Applied** to 2026c (abstract, §1, §5.2), 2026b (F14r, two paragraphs) and 2026a (F14 summary paragraph).
  Astra: 2026c would rise from 89 to 92 with this revision.
- **Still pending from the first triage:** Table F13b extreme-tenths row and Table C1 academic-track mask (2026b).
