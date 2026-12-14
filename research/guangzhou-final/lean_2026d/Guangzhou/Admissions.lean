/-
  Guangzhou/Admissions.lean   -- DRAFT, NOT YET COMPILED (no Mathlib on the MacBook, 14 Dec 2026).
  Worker A. Expect small repairs on first build (lemma names, simp normal forms).

  Model. Pupils are natural-number ids. A score function `s : ℕ → ℚ` (rational, so no floating point).
  A cohort is a Finset of ids and `elig` says who may be admitted. K places go to the eligible pupils with the
  highest score; ties are broken deterministically in favour of the SMALLER id.
  Formally the order is the lexicographic key (score, -id), and `admit s K E` takes the best pupil, removes
  them, and repeats K times (stopping early if nobody is left).
-/
import Mathlib

namespace Guangzhou
namespace Admissions

open Classical

/-- Ranking key: higher score first, then smaller id. -/
def key (s : ℕ → ℚ) (a : ℕ) : ℚ ×ₗ ℤ := toLex (s a, -(a : ℤ))

lemma key_le_iff (s : ℕ → ℚ) (a b : ℕ) :
    key s a ≤ key s b ↔ s a < s b ∨ (s a = s b ∧ b ≤ a) := by
  simp [key, Prod.Lex.le_iff]

lemma key_inj (s : ℕ → ℚ) {a b : ℕ} (h : key s a = key s b) : a = b := by
  have h2 := congrArg (fun x => (ofLex x).2) h
  simp [key] at h2
  exact h2

/-- The best pupil of a nonempty set (unique, see `best_unique`). -/
noncomputable def best (s : ℕ → ℚ) (E : Finset ℕ) (h : E.Nonempty) : ℕ :=
  Classical.choose (E.exists_max_image (key s) h)

lemma best_spec (s : ℕ → ℚ) (E : Finset ℕ) (h : E.Nonempty) :
    best s E h ∈ E ∧ ∀ b ∈ E, key s b ≤ key s (best s E h) :=
  Classical.choose_spec (E.exists_max_image (key s) h)

/-- Admit `K` places from the (already eligible) set `E`. -/
noncomputable def admit (s : ℕ → ℚ) : ℕ → Finset ℕ → Finset ℕ
  | 0, _ => ∅
  | K + 1, E =>
      if h : E.Nonempty then
        insert (best s E h) (admit s K (E.erase (best s E h)))
      else ∅

/-- Eligibility enters first: only eligible members of the cohort compete. -/
noncomputable def admitFrom (s : ℕ → ℚ) (elig : ℕ → Prop) (K : ℕ) (cohort : Finset ℕ) : Finset ℕ :=
  admit s K (cohort.filter elig)

/-! ### (b) every admitted pupil is eligible -/

lemma admit_subset (s : ℕ → ℚ) (K : ℕ) : ∀ E : Finset ℕ, admit s K E ⊆ E := by
  induction K with
  | zero => intro E; simp [admit]
  | succ K ih =>
    intro E
    by_cases h : E.Nonempty
    · rw [admit, dif_pos h]
      intro x hx
      rcases Finset.mem_insert.mp hx with rfl | hx
      · exact (best_spec s E h).1
      · exact Finset.mem_of_mem_erase (ih _ hx)
    · rw [admit, dif_neg h]; simp

theorem admitted_eligible (s : ℕ → ℚ) (elig : ℕ → Prop) (K : ℕ) (cohort : Finset ℕ) :
    ∀ a ∈ admitFrom s elig K cohort, a ∈ cohort ∧ elig a := by
  intro a ha
  have := admit_subset s K _ ha
  simpa using this

/-! ### (a) exactly K admitted when at least K are eligible -/

lemma admit_card (s : ℕ → ℚ) (K : ℕ) :
    ∀ E : Finset ℕ, (admit s K E).card = min K E.card := by
  induction K with
  | zero => intro E; simp [admit]
  | succ K ih =>
    intro E
    by_cases h : E.Nonempty
    · rw [admit, dif_pos h]
      have hm := (best_spec s E h).1
      have hnot : best s E h ∉ admit s K (E.erase (best s E h)) := fun hx =>
        (Finset.notMem_erase _ _) (admit_subset s K _ hx)
      rw [Finset.card_insert_of_notMem hnot, ih, Finset.card_erase_of_mem hm]
      have : 0 < E.card := Finset.card_pos.mpr h
      omega
    · rw [admit, dif_neg h]
      have : E = ∅ := Finset.not_nonempty_iff_eq_empty.mp h
      simp [this]

theorem exactly_K_admitted (s : ℕ → ℚ) (elig : ℕ → Prop) (K : ℕ) (cohort : Finset ℕ)
    (hK : K ≤ (cohort.filter elig).card) : (admitFrom s elig K cohort).card = K := by
  unfold admitFrom
  rw [admit_card]; exact min_eq_left hK

theorem at_most_K_admitted (s : ℕ → ℚ) (elig : ℕ → Prop) (K : ℕ) (cohort : Finset ℕ) :
    (admitFrom s elig K cohort).card ≤ K := by
  unfold admitFrom; rw [admit_card]; exact min_le_left _ _

/-! ### (c) displacement with K fixed -/

/-- Any two admitted sets of the same size K: one more from group `g` means one fewer outside it. -/
theorem displacement (g : ℕ → Prop) (A A' : Finset ℕ) (K : ℕ)
    (hA : A.card = K) (hA' : A'.card = K)
    (hmore : (A'.filter g).card = (A.filter g).card + 1) :
    (A'.filter (fun x => ¬ g x)).card + 1 = (A.filter (fun x => ¬ g x)).card := by
  have h1 := Finset.filter_card_add_filter_neg_card_eq_card (s := A) g
  have h2 := Finset.filter_card_add_filter_neg_card_eq_card (s := A') g
  omega

/-- The same, stated for the rule itself: two scorings (for example with and without a bonus) that both
    fill all K places from an eligible pool of at least K. -/
theorem displacement_rule (s s' : ℕ → ℚ) (elig : ℕ → Prop) (K : ℕ) (cohort : Finset ℕ)
    (hK : K ≤ (cohort.filter elig).card) (g : ℕ → Prop)
    (hmore : ((admitFrom s' elig K cohort).filter g).card =
             ((admitFrom s elig K cohort).filter g).card + 1) :
    ((admitFrom s' elig K cohort).filter (fun x => ¬ g x)).card + 1 =
      ((admitFrom s elig K cohort).filter (fun x => ¬ g x)).card :=
  displacement g _ _ K (exactly_K_admitted s elig K cohort hK) (exactly_K_admitted s' elig K cohort hK) hmore

/-! ### (d) invariance under strictly increasing transformations of the score -/

lemma key_comp_le {f : ℚ → ℚ} (hf : StrictMono f) (s : ℕ → ℚ) (a b : ℕ) :
    key (f ∘ s) a ≤ key (f ∘ s) b ↔ key s a ≤ key s b := by
  simp only [key_le_iff, Function.comp, hf.lt_iff_lt, hf.injective.eq_iff]

lemma best_unique (s : ℕ → ℚ) (E : Finset ℕ) {m1 m2 : ℕ} (h1 : m1 ∈ E) (h2 : m2 ∈ E)
    (b1 : ∀ b ∈ E, key s b ≤ key s m1) (b2 : ∀ b ∈ E, key s b ≤ key s m2) : m1 = m2 :=
  key_inj s (le_antisymm (b2 _ h1) (b1 _ h2))

lemma best_comp {f : ℚ → ℚ} (hf : StrictMono f) (s : ℕ → ℚ) (E : Finset ℕ) (h : E.Nonempty) :
    best (f ∘ s) E h = best s E h := by
  obtain ⟨hm, hb⟩ := best_spec (f ∘ s) E h
  obtain ⟨hm', hb'⟩ := best_spec s E h
  exact best_unique s E hm hm' (fun b hb0 => (key_comp_le hf s _ _).mp (hb b hb0)) hb'

theorem admit_comp {f : ℚ → ℚ} (hf : StrictMono f) (s : ℕ → ℚ) (K : ℕ) :
    ∀ E : Finset ℕ, admit (f ∘ s) K E = admit s K E := by
  induction K with
  | zero => intro E; simp [admit]
  | succ K ih =>
    intro E
    by_cases h : E.Nonempty
    · rw [admit, dif_pos h, admit, dif_pos h, best_comp hf s E h, ih]
    · rw [admit, dif_neg h, admit, dif_neg h]

theorem admitted_set_invariant {f : ℚ → ℚ} (hf : StrictMono f) (s : ℕ → ℚ) (elig : ℕ → Prop)
    (K : ℕ) (cohort : Finset ℕ) :
    admitFrom (f ∘ s) elig K cohort = admitFrom s elig K cohort := by
  unfold admitFrom; exact admit_comp hf s K _

/-! ### (e) the threshold (>=) rule and ties -/

/-- Admitted pupils are weakly above every non-admitted member of the pool. -/
lemma admit_top (s : ℕ → ℚ) (K : ℕ) :
    ∀ E : Finset ℕ, ∀ a ∈ admit s K E, ∀ b ∈ E, b ∉ admit s K E → key s b ≤ key s a := by
  induction K with
  | zero => intro E a ha; simp [admit] at ha
  | succ K ih =>
    intro E a ha b hb hnb
    by_cases h : E.Nonempty
    · rw [admit, dif_pos h] at ha hnb
      obtain ⟨hm, hbest⟩ := best_spec s E h
      rcases Finset.mem_insert.mp ha with rfl | ha'
      · exact hbest b hb
      · have hbm : b ≠ best s E h := fun e => hnb (e ▸ Finset.mem_insert_self _ _)
        have hb' : b ∈ E.erase (best s E h) := Finset.mem_erase.mpr ⟨hbm, hb⟩
        have hnb' : b ∉ admit s K (E.erase (best s E h)) := fun x => hnb (Finset.mem_insert_of_mem x)
        exact ih _ a ha' b hb' hnb'
    · rw [admit, dif_neg h] at ha; simp at ha

/-- The paper's / simulator's rule: admit everyone eligible whose score is at least the cutoff `t`. -/
def thrSet (s : ℕ → ℚ) (E : Finset ℕ) (t : ℚ) : Finset ℕ := E.filter (fun a => t ≤ s a)

/-- Cutoff = the lowest score among the K pupils the exact rule admits. -/
noncomputable def cutoff (s : ℕ → ℚ) (K : ℕ) (E : Finset ℕ) (hne : (admit s K E).Nonempty) : ℚ :=
  (admit s K E).inf' hne s

/-- The threshold rule always admits at least everyone the exact rule admits. -/
theorem threshold_superset (s : ℕ → ℚ) (K : ℕ) (E : Finset ℕ) (hne : (admit s K E).Nonempty) :
    admit s K E ⊆ thrSet s E (cutoff s K E hne) := by
  intro a ha
  unfold thrSet
  exact Finset.mem_filter.mpr ⟨admit_subset s K E ha, Finset.inf'_le s ha⟩

/-- Exactly what >= does: it admits the exact set plus every non-admitted pupil tied with the cutoff score. -/
theorem threshold_eq_admit_union_ties (s : ℕ → ℚ) (K : ℕ) (E : Finset ℕ)
    (hne : (admit s K E).Nonempty) :
    thrSet s E (cutoff s K E hne) =
      admit s K E ∪ (E \ admit s K E).filter (fun b => s b = cutoff s K E hne) := by
  obtain ⟨a0, ha0, hmin⟩ := Finset.exists_mem_eq_inf' hne s
  ext b
  simp only [thrSet, Finset.mem_filter, Finset.mem_union, Finset.mem_sdiff]
  constructor
  · rintro ⟨hbE, hle⟩
    by_cases hb : b ∈ admit s K E
    · exact Or.inl hb
    · right
      have hk := admit_top s K E a0 ha0 b hbE hb
      have hs : s b ≤ s a0 := by
        rcases (key_le_iff s b a0).mp hk with h | ⟨h, _⟩
        · exact h.le
        · exact h.le
      refine ⟨⟨hbE, hb⟩, le_antisymm ?_ hle⟩
      show s b ≤ cutoff s K E hne
      rw [cutoff, hmin]; exact hs
  · rintro (hb | ⟨⟨hbE, _⟩, heq⟩)
    · exact ⟨admit_subset s K E hb, Finset.inf'_le s hb⟩
    · exact ⟨hbE, heq.ge⟩

/-- Number admitted by the threshold rule = K plus the number of tied non-admitted pupils. -/
theorem threshold_card (s : ℕ → ℚ) (K : ℕ) (E : Finset ℕ) (hne : (admit s K E).Nonempty) :
    (thrSet s E (cutoff s K E hne)).card =
      (admit s K E).card +
        ((E \ admit s K E).filter (fun b => s b = cutoff s K E hne)).card := by
  rw [threshold_eq_admit_union_ties s K E hne]
  apply Finset.card_union_of_disjoint
  rw [Finset.disjoint_left]
  intro x hx hx2
  exact (Finset.mem_sdiff.mp (Finset.mem_filter.mp hx2).1).2 hx

/-- With no tie at the cutoff the threshold rule is the exact rule. -/
theorem threshold_exact_if_no_tie (s : ℕ → ℚ) (K : ℕ) (E : Finset ℕ) (hne : (admit s K E).Nonempty)
    (hno : ∀ b ∈ E \ admit s K E, s b ≠ cutoff s K E hne) :
    thrSet s E (cutoff s K E hne) = admit s K E := by
  rw [threshold_eq_admit_union_ties s K E hne]
  have : (E \ admit s K E).filter (fun b => s b = cutoff s K E hne) = ∅ := by
    apply Finset.filter_eq_empty_iff.mpr
    exact fun b hb => hno b hb
  simp [this]

/-- Ties can over-admit: with one place and two distinct pupils sharing the top score, the threshold rule
    admits at least two while the exact rule admits one. -/
theorem threshold_can_overadmit (s : ℕ → ℚ) (E : Finset ℕ) (a b : ℕ) (ha : a ∈ E) (hb : b ∈ E)
    (hab : a ≠ b) (hs : s a = s b) (hmax : ∀ c ∈ E, s c ≤ s a)
    (hne : (admit s 1 E).Nonempty) :
    (admit s 1 E).card = 1 ∧ 2 ≤ (thrSet s E (cutoff s 1 E hne)).card := by
  refine ⟨?_, ?_⟩
  · rw [admit_card]
    have : 0 < E.card := Finset.card_pos.mpr ⟨a, ha⟩
    omega
  · obtain ⟨x, hx⟩ := hne
    have hx' : cutoff s 1 E hne ≤ s x := Finset.inf'_le s hx
    have hxE : x ∈ E := admit_subset s 1 E hx
    have hxa : s x ≤ s a := hmax x hxE
    have hsub : ({a, b} : Finset ℕ) ⊆ thrSet s E (cutoff s 1 E hne) := by
      intro y hy
      rcases Finset.mem_insert.mp hy with rfl | hy
      · exact Finset.mem_filter.mpr ⟨ha, hx'.trans hxa⟩
      · have := Finset.mem_singleton.mp hy
        subst this
        exact Finset.mem_filter.mpr ⟨hb, hx'.trans (hxa.trans hs.le)⟩
    have := Finset.card_le_card hsub
    rwa [Finset.card_pair hab] at this

end Admissions
end Guangzhou

#print axioms Guangzhou.Admissions.admitted_eligible
#print axioms Guangzhou.Admissions.exactly_K_admitted
#print axioms Guangzhou.Admissions.displacement
#print axioms Guangzhou.Admissions.displacement_rule
#print axioms Guangzhou.Admissions.admitted_set_invariant
#print axioms Guangzhou.Admissions.threshold_eq_admit_union_ties
#print axioms Guangzhou.Admissions.threshold_card
#print axioms Guangzhou.Admissions.threshold_can_overadmit
