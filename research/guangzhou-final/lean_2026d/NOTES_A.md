# NOTES_A: admissions (worker A), 14 Dec 2026

## What builds
Nothing was built. The MacBook has about 16 GB free and Mathlib needs 5-7 GB, so on the coordinator's instruction no
Mathlib was downloaded (the failed partial clone in `.lake/packages` was deleted; `.lake/` is now empty). No BUILD_READY file.
`Guangzhou/Admissions.lean` is a DRAFT, UNCHECKED, never compiled. It has no `sorry`, but it may need small repairs
on first build (likely spots: `Finset.card_insert_of_notMem` vs `_not_mem`, `Finset.notMem_erase`, `Prod.Lex.le_iff`,
`Finset.card_union_of_disjoint`, simp normal forms). `Guangzhou.lean` is unchanged (worker B's modules not added).

## Model in the draft
Pupils are ids in N, scores rational. Ranking key is (score, -id): higher score first, smaller id wins ties.
`admit s K E` takes the best pupil, removes them, repeats K times. `admitFrom` first filters the cohort by eligibility.

## Theorem list (all UNCHECKED; `#print axioms` lines are at the bottom of the file, output not yet recorded)
- (b) `admitted_eligible`: every admitted pupil is in the cohort and eligible.
- (a) `exactly_K_admitted`: if K <= number eligible, exactly K admitted. `at_most_K_admitted`: never more than K.
  Underlying `admit_card`: size = min K |E|.
- (c) `displacement`, `displacement_rule`: with both admitted sets of size K, one more from group G means one fewer outside G.
- (d) `admitted_set_invariant`: composing every score with a strictly increasing f leaves the admitted set unchanged.
- (e) `thrSet` is the ">= cutoff" rule. `threshold_superset`, `threshold_eq_admit_union_ties` (>= admits the exact set
  plus every non-admitted pupil tied with the cutoff score), `threshold_card` (count = K + number of tied extras),
  `threshold_exact_if_no_tie`, `threshold_can_overadmit` (K = 1, two pupils tied at the top: at least 2 admitted).
Expected axioms once built: propext, Classical.choice, Quot.sound only (the definition of `best` uses Classical.choose).
The tie-break itself is a modelling choice; the simulator does not use "smallest id" (see below).

## Tie measurement (evidence/tie_measure.py, evidence/tie_measure.csv; 342 kept settings, N_PUPILS = 40,000, pool of 6)
All 342 settings run with SCHOOLS = None (the simple seats rule).
| step | nominal | admitted | settings differing |
|---|---|---|---|
| public academic places (`public`) | int(ACAD n) | equal | 0 |
| elite seats (`elite`) | int(ELITE n) | equal | 0 |
| university (`uni`) | int(0.10 n) | equal | 0 |
Ties: duplicate zk values 0 in all settings; duplicate gk_eff values among academic pupils 0; extra pupils tied with the
public line 0; extra pupils tied with the university cutoff 0 (the CSV columns `*_ties_at_cutoff`, `public_line_ties` read 1
because they count the cutoff pupil themself). `uni` pupils outside the academic track: 0. The private-places branch is
untested here because it only runs when SCHOOLS is set, which no kept setting does.
So on the 342 settings the >= rule coincides with the exact top-K rule. That is an empirical fact about continuous
floats, not something the code guarantees.

## Admission steps in gz_v5.py (all in `run`)
1. Lines 172-175: public places. `order = argsort(-zk)`, non-hukou capped by cumulative count, `public[order[allowed][:seats]]`.
   Exactly `seats` admitted if at least `seats` pupils are allowed. Not a threshold rule. Ties would be broken by
   `np.argsort` default (quicksort, not stable), i.e. arbitrary, not by id.
2. Lines 175-176 (and 188 for real plans): `line = zk[public].min()`, then `shut = ~hukou & ~public & zk >= line`.
   This is a >= comparison, but it only flags non-hukou pupils who scored at or above the public line yet were refused
   (the quota excluded them). It is not an admission. A non-hukou pupil tied with the line would be flagged.
3. Lines 194-210: elite seats. Per-junior-school `argsort(-zk)[:k]`, then wealth-ranked buy, then open ranking
   `rest[ok][:n_el - elite.sum()]`. Count-based, not threshold-based. Per-school k is rounded, so the total from zhibiao
   can differ slightly from q_seats; measured elite total still equals int(ELITE n) in all settings.
4. Line 375: `uni = gk_acad >= np.sort(gk_acad)[::-1][int(.10 n) - 1]`. This is the only true threshold admission, and the
   only place where ties can over-admit. Edge case: non-academic pupils get -inf, so if fewer than int(.10 n) pupils were
   academic the cutoff would be -inf and everyone would be admitted. Never happens in the 342 settings (n_acad is far above).

## Imprecision for the papers (check wording against these)
- "Top 10 percent admitted to university" is exact in the simulator only because ties have probability zero. The
  code states it as >= the K-th score, which in general admits at least K, not exactly K.
- Public/elite admission is by count with unspecified tie handling (unstable argsort), while university admission is by
  threshold. The two steps use different rules; a paper describing both as "a cutoff score" blurs this.
- The `shut` group (line 176) is defined with >= the public line and is a flag for refused non-hukou pupils, not a rule step.
- "Exactly K" holds only when enough pupils are allowed (quota can leave public seats unfilled in principle); measured: never.
