# Phase 3 results: legacy checks rerun on the current model

Run 4 Dec 2026 on Trey's Mac (8 cores; Python 3, NumPy 1.24.3). Code by Claude, independently reviewed. All 735 accepted
fitted settings, 0 errors. `legacy_rerun.py` took 333 s and `legacy_matched.py` 291 s, both on 5–6 workers. Every number
below is from `summary_legacy.json`; old numbers are from the Revision 2.3 paper and the Revision 1.5 figure caption.

## In plain English

**Class reassignment, controlled comparison (Table 13).** Here new teachers are drawn in both arms. Reassigning senior-2
classes raises the share of able poorer pupils reaching a selective university by 0.78 points (5th–95th percentile
−1.44 to +2.92) and narrows the rich–poor gap by 0.43 points (−3.00 to +1.94). This is exactly the paper's existing
Table 13 result, which was already on the current model.

**Class reassignment, bundled comparison (old Figure 6).** This one changes class reassignment and the teacher rule
together. On the current model it now helps richer able pupils slightly more than poorer ones:
- poorer: +3.29 points (+0.59 to +6.72);
- richer: +4.10 points (+1.46 to +7.83);
- the gap widens by a median 0.68 points (−2.43 to +4.44).

The old Figure 6, from the 150-setting 1.4 design, showed poorer +4.03 and richer +3.69, a slight narrowing. **The
direction of the bundled gap effect has flipped.** The spread across settings straddles zero in both versions, so neither
is a clear effect. Either way the paper's caption and text need updating. The lesson the paper draws, that most of the
bundled effect is the teacher-table rule and not class reassignment itself, still holds: the controlled effect is much
smaller than the bundled one.

**216 real campuses vs the stylized 60-school structure.** The settings, pupils and cohort size (151,000) are the same in
both arms.

| Structure | Able poorer pupils reaching a selective university | Able richer pupils |
|---|---|---|
| Real 2026 campuses | 56.7% | 82.6% |
| Stylized 60 schools | 56.4% | 82.6% |

The median paired change is +0.2 points for poorer pupils (−1.4 to +1.8) and +0.1 points for richer pupils (−1.2 to +1.2).
With academic seat supply matched, it is still +0.2 points for poorer pupils (−1.5 to +1.8) and 0.0 for richer pupils.
The paper's conclusion holds: the stylized school structure does not drive the results. The old check reported 66.0%/80.0%
vs 65.8%/81.8%. Levels differ because the old check used the uncalibrated 1.4 design.

**Household choice (old Figure 5).** Not rerun. It is a separate model on an older engine. Recommendation: move it to an
archive appendix, labelled as a legacy design, unless Trey wants it ported.

## Technical appendix

| Contrast (all 735) | poor40, pts | rich40, pts | gap, pts |
|---|---|---|---|
| bundled: REBAND on − off | +3.293 (+0.589, +6.718) | +4.104 (+1.455, +7.830) | +0.679 (−2.427, +4.444) |
| controlled: REASSIGN_CLASS on − off, TEACHER_PERSIST=False | +0.777 (−1.439, +2.920) | +0.283 (−1.146, +1.756) | −0.426 (−2.995, +1.944) |
| Revision 1.5 Fig. 6, bundled (150 settings, 1.4 design) | +4.03 (+1.52, +7.56) | +3.69 (+1.37, +7.59) | — |
| Revision 1.5 Fig. 6, controlled | +1.30 (−1.28, +3.84) | +0.14 (−1.19, +1.72) | — |

| 216-campus (all 735, n = 151,000) | poor40 | rich40 | S | S* |
|---|---|---|---|---|
| campus − stylized | +0.002 (−0.014, +0.018) | +0.001 (−0.012, +0.012) | −0.005 (−0.044, +0.024) | −0.006 (−0.065, +0.044) |
| campus − stylized, matched seats | +0.002 (−0.015, +0.018) | +0.000 (−0.012, +0.012) | −0.004 (−0.035, +0.028) | −0.006 (−0.059, +0.044) |

Results on the 0.90-screen subset (708 settings) are within 0.02 points of the above; they are in `summary_legacy.json`.
The seat match is within 0.002 for 734 of 735 settings; the remaining one is off by 0.00205.

Checks:
- `ra_on`/`ra_off` equal `contrasts_v4.csv` exactly.
- `base` equals `bundled_on` for every setting.
- No missing or infinite values; 0 errors.

## What this does not show
These are sensitivities of a stylized model with guessed ranges. Acceptance by the three screening windows is not empirical
validation. The intervals describe variation across parameter settings, not statistical confidence. Nothing here is
calibrated to CFPS or CEPS, and nothing here should be quoted as a fact about Guangzhou. See README.md for the campus-arm
caveats.
