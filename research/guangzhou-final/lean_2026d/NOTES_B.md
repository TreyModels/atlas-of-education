# Worker B notes (Lean pilot, 14 Dec 2026)

Mathlib was not installed (low disk), so there was no Lake build. Status by file:

| File | Status |
|---|---|
| Guangzhou/CertificatesData.lean, Guangzhou/Certificates.lean | CHECKED with plain Lean 4.36.0 (core only, no Mathlib), compiled in a scratch dir with `lean --root`. They do not import Mathlib. Zero `sorry`. |
| Guangzhou/Regression.lean | UNCHECKED draft (needs Mathlib). Tactic details (`simp`/`fin_cases` closers in the example) may need small fixes. |
| Guangzhou/Identification*.lean | Not written. Task 1's identification content is in Regression.lean; nothing separate was needed. |

## Task 1: regression (Regression.lean, unchecked)
Statements: `beta_split` (beta = selection + gain, no sign conditions); `IsResidual` (Dt = D minus a linear fit on controls Z, orthogonal to each control column, taken as given instead of formalising projections); `sum_Dt_mul_D` (sum Dt*D = sum Dt^2); `weights_sum_one` and `gainTerm_eq_weighted` (gain term is a weighted mean of tau with weights Dt_i D_i / sum Dt^2 summing to one); `gainTerm_bounds` (if Dt_i D_i >= 0 and 0 <= tau <= M then 0 <= gain <= M); `beta_neg_with_nonneg_effects` (all tau_i >= 0, selection term < -M, so beta_hat < 0). Example (4 pupils, 2 classes): Dt = (1/2,-1/2,1/2,-1/2), Y0 = (0,10,2,4), tau = (1,1,2,2): selection = -6, gain = 3/2, beta = -9/2. The example numbers were confirmed by numpy OLS (long regression coefficient on D = -4.5).
Condition worth flagging: the nonnegative-weight hypothesis Dt_i D_i >= 0 holds for a binary tutoring indicator only when fitted values are at most 1. With negative weights the gain term can itself be negative, a second route to a negative coefficient that this theorem excludes.

### Mapping to the archive (checked numerically, evidence_b/check_identity.py)
f9_replay.csv (k=0, 342 settings) and full.csv base: avg - est = short = residual + weight, to about 1e-15 in all 1368 replay rows (all k). full.csv: gain - beta = shortfall exact to 2e-16 over 5130 rows; its `residual` column has the opposite sign of the replay `residual` (shortfall = -residual_f + weight), which is a convention difference, not a discrepancy. Base beta = replay est and gain = replay avg to 1e-14.
Mapping (an interpretation: the archive has only these aggregates, not Dt, so S and G are not separately recomputed):
- est = beta_hat; avg = mean tau among tutored (the paper's "gain").
- selection term S = -residual (replay sign). Positive residual in 341/342 settings, so S < 0 almost everywhere.
- gain term G = avg - weight. The paper's `weight` is the gap between the unweighted tutored mean of tau and the Dt-weighted mean; weight < 0 in 54 settings means G > avg there.
- Hence est = S + G is exactly avg - est = residual + weight. At k=0, est < 0 in 180/342 settings while avg > 0 in all 342 (the "gain yet negative coefficient" pattern in the data). Lean proves the algebra; whether tau_i >= 0 for every pupil in the model is a simulation property, not shown here.

## Task 2: F14 certificates (Certificates.lean, checked)
Data: per-setting minimal loss over the 12 rules (families lin 9 + bot 3; lin_indep excluded, as in f14r_chi2_bounds.py) at 0, .15, .3, .6, 1, 1.5 SD, for class rank (CFPS 2022 R_class_rank_kr425_12_15) and grade rank (R_grade_rank_kr426_12_15), computed in Python (evidence_b/export_losses.py, same formula as Astra's script) and exported as exact fractions of the double's shortest decimal string. Cutoff 5991/1000.
Proved by `decide +kernel` (kernel evaluation; NOT native_decide, no Lean.ofReduceBool): class counts [342,342,342,290,210,1]; grade counts [342,342,302,237,22,0]; 30/342 settings at 0.6 SD with loss <= their zero-effect best (class rank); both tables have 342 rows of 6.
Quantifiers at 0.6 SD (class rank): `exists_retained_06` true (witness draw 13404, loss 0.2175); `not_forall_retained_06` proves that "all 342 below 5.991" is false; `fail_ids_06` lists all 52 counterexample draws (first: 647, 1003, 1244, 1293, 2051; smallest failing loss 6.0026); `draw_647_not_retained`. At 0.3 SD and below the universal claim is true (`forall_retained_030`). Largest retained loss at 0.6 SD is 5.9646 (draw 2279), so the cutoff matters.
Extra: grade-rank pairing at 0.6 SD is 137/342 (not in the papers).
Axioms (`#print axioms`): propext, Classical.choice, Quot.sound only (from library Rat lemmas); no sorryAx, no native_decide axiom.
Caveat: this is a finite certificate over the ARCHIVED losses, not a proof that the Python loss (covariance, contrast matrix, rule selection) is computed correctly. No Mathlib is needed.

## Discrepancies with papers
None found: all F14 counts and the 30/342 match. The CFPS file used is the allowed aggregate export only; no microdata was opened.

## To do in cloud
Build Regression.lean with Mathlib and fix tactic errors; add `import Guangzhou.Certificates` to Guangzhou.lean (worker A's file). Compile cost of Certificates is about 10 s.
