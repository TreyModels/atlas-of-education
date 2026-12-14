# 2026d (provisional): formal verification of the Guangzhou system

Status: on the to-do list, archived 14 Dec 2026. Two Sonnet workers started a pilot the same day (below).
Proposal: Astra, 14 Dec 2026. Working title: "Formal Verification of a Computational Education System: Institutional
Rules, Counterfactuals and the Limits of Socioeconomic Inference."

## Question

Given an explicitly documented representation of Guangzhou's education system, which conclusions in 2026a-c are
logically necessary, which are computationally established within the investigated parameter space, and which depend
on empirical judgement? Where exactly does derivation end and human judgement enter?

## Layers and expected feasibility (Astra's grading)

| Layer | Guangzhou application | Feasibility |
|---|---|---|
| Data integrity | checksums, frozen inputs, archived results | S |
| Institutional specification | eligibility, quotas, boarding, admission rules | S |
| Accounting identities | seat conservation, expenditure, decomposition | S |
| Logical consistency | contradictory rules, impossible transitions, undefined cases | S |
| Numerical verification | published statistics across 342 settings | A |
| Counterfactual verification | identical populations, isolated interventions | A |
| Argument verification | theorems linking mechanisms to conclusions | A |
| Python-Lean equivalence | correspondence of implementations | B |
| Universal robustness | results over continuous parameter regions | B-C |
| Empirical completeness | every consequential real-world mechanism represented | open by nature |

Lean checks consequences of premises. It cannot show an empirical premise describes Guangzhou. Axioms must be listed.

## Pilot (started 14 Dec 2026)

1. Admissions (worker A). Fixed selective places: exactly K admitted given enough eligible candidates and a
   deterministic tie-break; every admit eligible; displacement; invariance to strictly increasing score transforms.
   Open question to settle first: gz_v5.py admits by a >= threshold at the K-th score, so ties at the boundary can
   admit more than K. Measure how often this happens in the 342 settings (on the MacBook) and state the rule exactly.
2. Regression and identification (worker B). FWL-style decomposition of the tutoring coefficient
   beta_hat = sum(Dtilde Y0)/sum(Dtilde^2) + sum(Dtilde D tau)/sum(Dtilde^2); sufficient conditions for tau_i >= 0 for all
   i with beta_hat < 0 (2026c). F14 certificates: exist vs forall at 0.6 SD; exact counts 290/342 (class rank, 5.991
   cutoff), 30/342 paired with zero, grade rank 237/22/0, from f14r.csv as a finite certificate.
3. Later: Shapley axioms for the six-mechanism decomposition (efficiency, null player, symmetry, declared
   denominator); claim/dependency register built on audit_2026-12-14/gz_audit.sqlite; omitted-mechanism bounds
   (how large an omitted effect must be to reverse a conclusion).

## Proposed layout

Guangzhou/{Foundations, Population, Households, Institutions, SchoolAllocation, Examinations, Tutoring, Admissions,
Calibration, Counterfactuals, Decomposition, Regression, Identification, Certificates, Claims, Coverage}

Rules: Lean 4 v4.36.0 with Mathlib; zero `sorry` in anything called certified; `#print axioms` for every certified
theorem; floating-point results enter as rational certificates, never as Lean axioms. Existing Lean to reuse:
research/guangzhou-revision-1.6-home-input/GuangzhouSorting.lean, research/guangzhou-final/audit/ParamSpec.lean,
research/guangzhou-working-paper/Admission.lean.

## Coverage register (target fields per claim)

claim id, manuscript location, proposition, population, quantifier, empirical / behavioural / computational
dependencies, verification method, Lean theorem, excluded uncertainty, status. Targets (not yet measured): every rule
specified, every input with provenance, every published number certified, every identity proved, every counterfactual
defined, every unproved assumption registered, zero unclassified claims.

## Excluded-mechanism register (start)

residential relocation, endogenous school choice, enforcement variation, strategic tutoring providers, migration,
longer-run equilibrium effects.
