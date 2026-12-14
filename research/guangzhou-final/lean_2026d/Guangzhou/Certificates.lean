import Guangzhou.CertificatesData
/-!
F14r identification certificates (worker B pilot, 14 Dec 2026).

Finite certificate over ARCHIVED losses (`CertificatesData.lean`, generated from f14r.csv and the CFPS
aggregate export by evidence_b/export_losses.py). It does NOT prove that the Python loss is computed correctly.
Only core Lean (`Rat`, `List`) is used, so the file compiles without Mathlib.
-/
namespace Guangzhou.Certificates
open Guangzhou.CertData

/-- chi-squared 2-df 95% cutoff as used in the paper. -/
def cutoff : Rat := 5991 / 1000

/-- Loss of setting row `r` at effect index `j` (0,1,2,3,4,5 = 0, .15, .3, .6, 1, 1.5 SD). -/
def lossAt (r : Nat × List (Nat × Nat)) (j : Nat) : Rat :=
  let p := r.2.getD j (0, 1)
  (p.1 : Rat) / (p.2 : Rat)

def countBelow (data : List (Nat × List (Nat × Nat))) (j : Nat) : Nat :=
  (data.filter fun r => decide (lossAt r j < cutoff)).length

/-- Settings at least as good at effect index `j` as at zero effect. -/
def countNoWorse (data : List (Nat × List (Nat × Nat))) (j : Nat) : Nat :=
  (data.filter fun r => decide (lossAt r j ≤ lossAt r 0)).length

theorem class_settings : classLoss.length = 342 := by decide +kernel
theorem grade_settings : gradeLoss.length = 342 := by decide +kernel
theorem rows_wellformed : (classLoss.all fun r => r.2.length == 6) = true ∧
    (gradeLoss.all fun r => r.2.length == 6) = true := by decide +kernel

/-- Class rank: 342/342/342/290/210/1 settings below the cutoff. -/
theorem class_counts :
    (List.range 6).map (countBelow classLoss) = [342, 342, 342, 290, 210, 1] := by decide +kernel

/-- Grade rank: 342/342/302/237/22/0. -/
theorem grade_counts :
    (List.range 6).map (countBelow gradeLoss) = [342, 342, 302, 237, 22, 0] := by decide +kernel

/-- At 0.6 SD, 30 of 342 settings (class rank) fit at least as well as their best zero-effect rule. -/
theorem class_paired_06 : countNoWorse classLoss 3 = 30 := by decide +kernel

/-- Extra, not in the papers: the same pairing for grade rank. -/
theorem grade_paired_06 : countNoWorse gradeLoss 3 = 137 := by decide +kernel

/-- Existential claim at 0.6 SD: some setting is retained (loss below the cutoff). True; witness draw 13404. -/
theorem exists_retained_06 : ∃ r ∈ classLoss, r.1 = 13404 ∧ lossAt r 3 < cutoff := by decide +kernel

/-- Universal claim at 0.6 SD: every setting is retained. False. -/
theorem not_forall_retained_06 : ¬ ∀ r ∈ classLoss, lossAt r 3 < cutoff := by decide +kernel

/-- Counterexamples: exactly these 52 draw ids have loss at or above the cutoff at 0.6 SD. -/
theorem fail_ids_06 :
    (classLoss.filter fun r => decide (¬ lossAt r 3 < cutoff)).map (·.1) = classFailIds06 := by
  decide +kernel

theorem fail_ids_06_length : classFailIds06.length = 52 := by decide +kernel

/-- A named counterexample: draw 647. -/
theorem draw_647_not_retained : ∃ r ∈ classLoss, r.1 = 647 ∧ ¬ lossAt r 3 < cutoff := by decide +kernel

/-- The universal claim does hold at 0.3 SD and below. -/
theorem forall_retained_030 : ∀ r ∈ classLoss, lossAt r 2 < cutoff := by decide +kernel

#print axioms class_counts
#print axioms grade_counts
#print axioms class_paired_06
#print axioms exists_retained_06
#print axioms not_forall_retained_06
#print axioms fail_ids_06

end Guangzhou.Certificates
