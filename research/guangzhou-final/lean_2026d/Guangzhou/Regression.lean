import Mathlib
/-!
UNCHECKED DRAFT (worker B, 14 Dec 2026): Mathlib was not available on the MacBook, so this file has not been compiled.

Tutoring coefficient decomposition (2026c).  Y i = Y0 i + D i * tau i.  `Dt` is the residual of `D` on the controls
(Frisch-Waugh-Lovell): beta_hat = sum(Dt*Y) / sum(Dt^2).  We take `Dt` as given with the residual properties
(a linear fit on the controls, orthogonal to each control) instead of formalising projection matrices.
-/
open Finset

namespace Guangzhou.Regression

variable {n k : ℕ}

noncomputable def betaHat (Dt Y : Fin n → ℝ) : ℝ := (∑ i, Dt i * Y i) / ∑ i, Dt i ^ 2
/-- Selection (baseline) term: how Y0 co-moves with the residualised tutoring indicator. -/
noncomputable def selectionTerm (Dt Y0 : Fin n → ℝ) : ℝ := (∑ i, Dt i * Y0 i) / ∑ i, Dt i ^ 2
/-- Gain term: residual-weighted treatment effects. -/
noncomputable def gainTerm (Dt D tau : Fin n → ℝ) : ℝ := (∑ i, Dt i * (D i * tau i)) / ∑ i, Dt i ^ 2

/-- `Dt` is the residual of `D` from a linear fit on controls `Z` and is orthogonal to every control column. -/
structure IsResidual (Z : Fin n → Fin k → ℝ) (D Dt : Fin n → ℝ) : Prop where
  fit : ∃ c : Fin k → ℝ, ∀ i, Dt i = D i - ∑ j, c j * Z i j
  orth : ∀ j, ∑ i, Dt i * Z i j = 0

/-- The split.  Needs no sign condition. -/
theorem beta_split (Dt D Y0 tau Y : Fin n → ℝ) (hY : ∀ i, Y i = Y0 i + D i * tau i) :
    betaHat Dt Y = selectionTerm Dt Y0 + gainTerm Dt D tau := by
  unfold betaHat selectionTerm gainTerm
  rw [← add_div, ← Finset.sum_add_distrib]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [hY i]; ring

/-- Orthogonality to the controls gives sum(Dt*D) = sum(Dt^2). -/
theorem sum_Dt_mul_D {Z : Fin n → Fin k → ℝ} {D Dt : Fin n → ℝ} (h : IsResidual Z D Dt) :
    ∑ i, Dt i * D i = ∑ i, Dt i ^ 2 := by
  obtain ⟨c, hc⟩ := h.fit
  have h1 : ∑ i, Dt i * (∑ j, c j * Z i j) = 0 := by
    calc ∑ i, Dt i * (∑ j, c j * Z i j)
        = ∑ i, ∑ j, c j * (Dt i * Z i j) := by
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [Finset.mul_sum]
          exact Finset.sum_congr rfl fun j _ => by ring
      _ = ∑ j, ∑ i, c j * (Dt i * Z i j) := Finset.sum_comm
      _ = ∑ j, c j * ∑ i, Dt i * Z i j := by
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [Finset.mul_sum]
      _ = 0 := by simp [h.orth]
  have h2 : ∀ i, Dt i * D i = Dt i ^ 2 + Dt i * (∑ j, c j * Z i j) := by
    intro i
    have : D i = Dt i + ∑ j, c j * Z i j := by linarith [hc i]
    rw [this]; ring
  rw [Finset.sum_congr rfl fun i _ => h2 i, Finset.sum_add_distrib, h1, add_zero]

/-- Gain term is a weighted average of tau with weights w_i = Dt_i D_i / sum(Dt^2), which sum to one. -/
theorem weights_sum_one {Z : Fin n → Fin k → ℝ} {D Dt : Fin n → ℝ} (h : IsResidual Z D Dt)
    (hpos : 0 < ∑ i, Dt i ^ 2) : ∑ i, (Dt i * D i) / (∑ j, Dt j ^ 2) = 1 := by
  rw [← Finset.sum_div, sum_Dt_mul_D h]; exact div_self hpos.ne'

theorem gainTerm_eq_weighted (Dt D tau : Fin n → ℝ) :
    gainTerm Dt D tau = ∑ i, ((Dt i * D i) / (∑ j, Dt j ^ 2)) * tau i := by
  unfold gainTerm
  rw [Finset.sum_div]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

/-- If the weights are nonnegative (for binary D: fitted values at most 1) and 0 <= tau <= M, the gain term is in [0, M]. -/
theorem gainTerm_bounds {Z : Fin n → Fin k → ℝ} {D Dt tau : Fin n → ℝ} (h : IsResidual Z D Dt)
    (hpos : 0 < ∑ i, Dt i ^ 2) (hw : ∀ i, 0 ≤ Dt i * D i) (M : ℝ)
    (hlo : ∀ i, 0 ≤ tau i) (hhi : ∀ i, tau i ≤ M) :
    0 ≤ gainTerm Dt D tau ∧ gainTerm Dt D tau ≤ M := by
  have hsum := sum_Dt_mul_D h
  unfold gainTerm
  constructor
  · apply div_nonneg _ hpos.le
    exact Finset.sum_nonneg fun i _ => by
      have := mul_nonneg (hw i) (hlo i); linarith [mul_assoc (Dt i) (D i) (tau i)]
  · rw [div_le_iff₀ hpos]
    calc ∑ i, Dt i * (D i * tau i) ≤ ∑ i, (Dt i * D i) * M :=
          Finset.sum_le_sum fun i _ => by
            rw [← mul_assoc]; exact mul_le_mul_of_nonneg_left (hhi i) (hw i)
      _ = (∑ i, Dt i * D i) * M := (Finset.sum_mul ..).symm
      _ = M * ∑ i, Dt i ^ 2 := by rw [hsum]; ring

/-- Main result (2026c): every tau_i >= 0, yet beta_hat < 0, when the selection term is below -M,
where M bounds the effects.  Gains are nonnegative and at most M, so they cannot offset the selection term. -/
theorem beta_neg_with_nonneg_effects {Z : Fin n → Fin k → ℝ} {D Dt Y0 tau Y : Fin n → ℝ}
    (h : IsResidual Z D Dt) (hpos : 0 < ∑ i, Dt i ^ 2) (hw : ∀ i, 0 ≤ Dt i * D i)
    (hY : ∀ i, Y i = Y0 i + D i * tau i) (M : ℝ)
    (hlo : ∀ i, 0 ≤ tau i) (hhi : ∀ i, tau i ≤ M)
    (hsel : selectionTerm Dt Y0 < -M) :
    (∀ i, 0 ≤ tau i) ∧ 0 ≤ gainTerm Dt D tau ∧ betaHat Dt Y < 0 := by
  have hb := gainTerm_bounds h hpos hw M hlo hhi
  have hs := beta_split Dt D Y0 tau Y hY
  refine ⟨hlo, hb.1, ?_⟩
  rw [hs]; linarith [hb.2]

/-! ### Numeric example (four pupils, two classes, intercept + class dummy as controls).
Pupils 0,1 in class A, 2,3 in class B; pupils 0 and 2 are tutored.  Fitted D is 1/2 for everyone,
so Dt = (1/2, -1/2, 1/2, -1/2).  Y0 = (0, 10, 2, 4), tau = (1, 1, 2, 2). -/

def exZ : Fin 4 → Fin 2 → ℝ := fun i j => if j = 0 then 1 else (if i.val < 2 then 1 else 0)
def exD : Fin 4 → ℝ := ![1, 0, 1, 0]
def exDt : Fin 4 → ℝ := ![1/2, -1/2, 1/2, -1/2]
def exY0 : Fin 4 → ℝ := ![0, 10, 2, 4]
def exTau : Fin 4 → ℝ := ![1, 1, 2, 2]
def exY : Fin 4 → ℝ := fun i => exY0 i + exD i * exTau i

theorem ex_residual : IsResidual exZ exD exDt := by
  refine ⟨⟨![1/2, 0], ?_⟩, ?_⟩
  · intro i
    fin_cases i <;> simp [exZ, exD, exDt, Fin.sum_univ_two] <;> norm_num
  · intro j
    fin_cases j <;> simp [exZ, exDt, Fin.sum_univ_four] <;> norm_num

theorem ex_sum_sq : ∑ i, exDt i ^ 2 = 1 := by
  simp [exDt, Fin.sum_univ_four]; norm_num

theorem ex_selection : selectionTerm exDt exY0 = -6 := by
  simp [selectionTerm, exDt, exY0, Fin.sum_univ_four]; norm_num

theorem ex_gain : gainTerm exDt exD exTau = 3 / 2 := by
  simp [gainTerm, exDt, exD, exTau, Fin.sum_univ_four]; norm_num

theorem ex_beta : betaHat exDt exY = -9 / 2 := by
  simp [betaHat, exDt, exY, exY0, exD, exTau, Fin.sum_univ_four]; norm_num

/-- All four effects are positive, every tutored pupil gains, yet the coefficient is -9/2. -/
theorem ex_puzzle : (∀ i, 0 ≤ exTau i) ∧ betaHat exDt exY < 0 := by
  refine ⟨fun i => ?_, by rw [ex_beta]; norm_num⟩
  fin_cases i <;> simp [exTau] <;> norm_num

/-- The general theorem applies to the example with M = 2. -/
theorem ex_via_main : (∀ i, 0 ≤ exTau i) ∧ 0 ≤ gainTerm exDt exD exTau ∧ betaHat exDt exY < 0 := by
  refine beta_neg_with_nonneg_effects (Z := exZ) ex_residual (by rw [ex_sum_sq]; norm_num) ?_
    (fun i => rfl) 2 ?_ ?_ (by rw [ex_selection]; norm_num)
  · intro i; fin_cases i <;> simp [exDt, exD] <;> norm_num
  · intro i; fin_cases i <;> simp [exTau] <;> norm_num
  · intro i; fin_cases i <;> simp [exTau] <;> norm_num

#print axioms beta_split
#print axioms sum_Dt_mul_D
#print axioms gainTerm_bounds
#print axioms beta_neg_with_nonneg_effects
#print axioms ex_puzzle
#print axioms ex_via_main

end Guangzhou.Regression
