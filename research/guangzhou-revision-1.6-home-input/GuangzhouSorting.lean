import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic

/-!
# Guangzhou Two-Gate Sorting Machine: Heterogeneous-Agent Formalization (Lean 4)

Formalizes the heterogeneous-agent model and closed-form analytic benchmark
from *Does the Sorting Machine Find Talent? (Revision 2.3)*:
  1. Heterogeneous pupil types (`Agent`) with wealth, latent talent, hukou,
     boarding status, tutoring take-up, and alternative-route access.
  2. Structural skill production across the zhongkao (age 15) and gaokao (age 18)
     gates with split fade-out, dynamic compounding, and boarding-limited home input.
  3. Machine-checked proofs (compiled 2 Dec 2026 with Lean 4 stable and Mathlib
     v4.36.0: no errors, two deprecation warnings) of:
     - Analytic equal-score tipping condition (E1)
     - Impossibility of rich-favoring equal-score sorting under perfect exam reliability
     - Positive wealth slope at equal score and equal talent (E2; the paper's
       S* > 1 additionally needs the conditional variance to be free of w,
       which is argued in ANALYTIC.md and not formalized here)
     - Monotonicity of equal-score sorting in dynamic compounding (`DYN_COMP`)
     - Boarding attenuation of the continuing senior-high home-input gap
     - Split-decay amplification of the joint gap (`DECAY_HOME < DECAY`)
     - Fixed-capacity zero-sum seat conservation across a finite cohort

## Scope (read before citing)
The theorems in Section 2 concern the linear-Gaussian benchmark of paper
Section 4.8, not the full simulation `gz_v5.py`. Differences:
  * Growth: the full model uses GROW·[(1−DYN_COMP)·τ + DYN_COMP·z15] with z15
    standardized to SD(τ), so its talent coefficient is 1 + GROW·(1−DYN_COMP)
    and its compounding weight is GROW·DYN_COMP·SD(τ)/SD(S15). Here `g` and `γ`
    are the benchmark's reduced-form coefficients.
  * E1/E2 assume no continuing home input (HOME_HS = 0) and a single fade rate
    (DECAY_HOME = DECAY); Theorems 5–6 are separate statements about N11a/N11b.
  * `lam` is a free parameter; in the benchmark it equals
    Var(τ|w) / (Var(τ|w) + NOISE²).
  * `pre_eff`, `post_eff` and `route_bonus` are flat constants: the full model's
    σ^zk, σ^gk and ability/wealth multipliers m_i are absorbed into them, and
    full-time study (N15) is omitted.
-/

namespace GuangzhouSorting

/-- Structural parameters of the two-gate heterogeneous-agent model. -/
structure Params where
  h          : ℝ  -- HOME: pre-gate home input per SD of log wealth
  δ          : ℝ  -- DECAY: fade-out of teacher & pre-gate tutoring head start
  δ_home     : ℝ  -- DECAY_HOME = DECAY * HOME_FADE_RATIO
  g          : ℝ  -- GROW: senior-high growth rate on talent
  γ          : ℝ  -- DYN_COMP * GROW: reduced-form compounding weight on S15
  ρ          : ℝ  -- TAL_WEALTH: latent talent slope on wealth
  lam        : ℝ  -- λ: within-wealth zhongkao reliability in (0, 1]
  home_hs    : ℝ  -- HOME_HS: share of faded home input restored for day pupils
  board_home : ℝ  -- BOARD_HOME: fraction of continuing home input kept by boarders
  pre_eff    : ℝ  -- PRE_EFF·σ^zk·m_i collapsed to one constant
  post_eff   : ℝ  -- POST_EFF·σ^gk·m_i collapsed to one constant
  route_bonus : ℝ -- ART_BONUS / HK_BONUS·σ^gk collapsed to one constant
  h_nonneg   : 0 ≤ h
  δ_bounds   : 0 ≤ δ ∧ δ ≤ 1
  δ_home_le  : 0 ≤ δ_home ∧ δ_home ≤ δ
  g_nonneg   : 0 ≤ g
  γ_nonneg   : 0 ≤ γ
  ρ_nonneg   : 0 ≤ ρ
  lam_bounds : 0 < lam ∧ lam ≤ 1
  home_hs_nn : 0 ≤ home_hs
  board_bnds : 0 ≤ board_home ∧ board_home ≤ 1

/-- A heterogeneous pupil agent in the Guangzhou cohort. -/
structure Agent where
  id        : ℕ
  w         : ℝ     -- Standardized log family wealth
  τ         : ℝ     -- Latent starting ability (talent)
  jteach    : ℝ     -- Junior-school teacher quality (includes zone gradient + noise)
  school_va : ℝ     -- Senior-high school value added (2x for elite public, 0 for private)
  hs_inputs : ℝ     -- Senior-high classroom teacher + top-band peer premiums
  isLocal   : Bool  -- Local Guangzhou hukou indicator (h_i)
  isBoarder : Bool  -- Per-pupil boarding indicator (d_i)
  preTut    : Bool  -- Pre-gate tutoring take-up
  postTut   : Bool  -- Post-gate tutoring take-up
  hasRoute  : Bool  -- Alternative route (art or HK/Macau/Taiwan joint exam)
  ε_zk      : ℝ     -- Zhongkao exam noise
  ε_gk      : ℝ     -- Gaokao exam noise

/-! ## 1. Structural Skill Production (Equations N4, N11a, N11b, N15, N16) -/

/-- Institutional and early-tutoring component of the age-15 head start (H^o_i). -/
def headStartOther (p : Params) (a : Agent) : ℝ :=
  a.jteach + if a.preTut then p.pre_eff else 0

/-- Home-input component of the age-15 head start (H^h_i). -/
def headStartHome (p : Params) (a : Agent) : ℝ :=
  p.h * a.w

/-- Skill at age 15 prior to exam noise (S^{15}_i, Eq. N4). -/
def skill15 (p : Params) (a : Agent) : ℝ :=
  a.τ + headStartOther p a + headStartHome p a

/-- Observed zhongkao score (zk_i, Eq. N4). -/
def zhongkaoScore (p : Params) (a : Agent) : ℝ :=
  skill15 p a + a.ε_zk

/-- Continuing senior-high family input attenuated by per-pupil boarding (Eq. N11a). -/
def continuingHomeInput (p : Params) (a : Agent) : ℝ :=
  p.home_hs * p.δ_home * p.h * a.w * (if a.isBoarder then p.board_home else 1)

/-- Simplified effective gaokao score with split decay, compounding, boarding,
    post-gate tutoring and route bonuses. A stylized reading of N11b, N15 and
    N16: see the Scope note (growth form, unit scaling, no full-time study). -/
def effectiveGaokao (p : Params) (a : Agent) : ℝ :=
  continuingHomeInput p a
  + (1 + p.g) * a.τ
  + p.γ * skill15 p a
  + (1 - p.δ) * headStartOther p a
  + (1 - p.δ_home) * headStartHome p a
  + a.school_va + a.hs_inputs
  + (if a.postTut then p.post_eff else 0)
  + (if a.hasRoute then p.route_bonus else 0)
  + a.ε_gk

/-! ## 2. Closed-Form Linear-Gaussian Benchmark (Section 4.8, Eqs. E1 & E2)
Benchmark: τ = ρw + e, S15 = τ + hw, zk = S15 + ε, S18 = (1+g)τ + (1−δ)hw + γ·S15,
with HOME_HS = 0 and DECAY_HOME = DECAY. -/

/-- Conditional expectation E[S^{18} | zk, w] in the linear-Gaussian benchmark. -/
def condMeanGivenScoreWealth (p : Params) (zk w : ℝ) : ℝ :=
  (1 + p.g) * (p.ρ * w + p.lam * (zk - (p.ρ + p.h) * w))
  + (1 - p.δ) * p.h * w
  + p.γ * (p.lam * zk + (1 - p.lam) * (p.ρ + p.h) * w)

/-- Closed-form wealth derivative ∂E[S^{18} | zk, w] / ∂w (Equation E1). -/
def slopeE1 (p : Params) : ℝ :=
  p.h * ((1 - p.δ) + p.γ * (1 - p.lam) - (1 + p.g) * p.lam)
  + p.ρ * (1 - p.lam) * (1 + p.g + p.γ)

/-- Conditional expectation E[S^{18} | zk, τ, w] holding both score and talent equal. -/
def condMeanGivenScoreTalentWealth (p : Params) (τ w : ℝ) : ℝ :=
  (1 + p.g + p.γ) * τ + ((1 - p.δ) + p.γ) * p.h * w

/-- Closed-form wealth derivative ∂E[S^{18} | zk, τ, w] / ∂w (Equation E2). -/
def slopeE2 (p : Params) : ℝ :=
  p.h * ((1 - p.δ) + p.γ)

/-- Algebraic identity: the wealth difference in E[S^{18} | zk, w] at equal
    entrance score zk equals `slopeE1 p * (w_rich - w_poor)`. -/
theorem eq_E1_identity (p : Params) (zk w_rich w_poor : ℝ) :
    condMeanGivenScoreWealth p zk w_rich - condMeanGivenScoreWealth p zk w_poor
      = slopeE1 p * (w_rich - w_poor) := by
  unfold condMeanGivenScoreWealth slopeE1
  ring

/-- **Theorem 1 (Equal-Score Tipping Condition, E1):**
    When talent is orthogonal to wealth (`ρ = 0`) and home input is positive (`h > 0`),
    richer agents are strictly ahead at equal zhongkao scores if and only if
    `(1 - δ) + γ * (1 - λ) > (1 + g) * λ`. -/
theorem analytic_E1_tipping (p : Params) (hρ : p.ρ = 0) (hh : 0 < p.h) :
    0 < slopeE1 p ↔ (1 + p.g) * p.lam < (1 - p.δ) + p.γ * (1 - p.lam) := by
  unfold slopeE1
  rw [hρ]
  simp only [zero_mul, add_zero]
  constructor
  · intro hpos
    by_contra hneg
    push_neg at hneg
    nlinarith [mul_nonneg hh.le (sub_nonneg.2 hneg)]
  · intro hcond
    nlinarith [mul_pos hh (sub_pos.2 hcond)]

/-- **Theorem 2 (Exam Noise Is Necessary for Equal-Score Rich Advantage):**
    With a perfectly reliable entrance exam (`λ = 1`), positive home input (`h > 0`),
    and positive talent growth (`g > 0`), poorer agents strictly outperform richer
    peers at equal zhongkao scores (`slopeE1 < 0`). No assumption on `ρ` is needed:
    its term vanishes when `λ = 1`. -/
theorem perfect_reliability_favors_poorer (p : Params)
    (hlam : p.lam = 1) (hh : 0 < p.h) (hg : 0 < p.g) :
    slopeE1 p < 0 := by
  unfold slopeE1
  rw [hlam]
  have hδ : 0 ≤ p.δ := p.δ_bounds.1
  have hneg : (1 - p.δ) + p.γ * (1 - 1) - (1 + p.g) * 1 < 0 := by linarith
  nlinarith [mul_pos hh (neg_pos.2 hneg)]

/-- **Theorem 3 (Positive Wealth Slope at Equal Score and Talent, E2):**
    Holding both entrance score and starting talent fixed, the wealth difference
    in expected gaokao skill is strictly positive whenever `h > 0` and either
    some head start survives (`δ < 1`) or some early skill compounds (`γ > 0`). -/
theorem analytic_E2_slope_positive (p : Params) (τ w_rich w_poor : ℝ)
    (hw : w_poor < w_rich) (hh : 0 < p.h) (hsurv : p.δ < 1 ∨ 0 < p.γ) :
    condMeanGivenScoreTalentWealth p τ w_poor < condMeanGivenScoreTalentWealth p τ w_rich := by
  unfold condMeanGivenScoreTalentWealth
  have hδ : p.δ ≤ 1 := p.δ_bounds.2
  have hγ : 0 ≤ p.γ := p.γ_nonneg
  have hfactor : 0 < (1 - p.δ) + p.γ := by
    rcases hsurv with h1 | h2 <;> linarith
  nlinarith [mul_pos (mul_pos hfactor hh) (sub_pos.2 hw)]

/-- **Theorem 4 (Compounding Shifts the Equal-Score Slope Toward Richer Agents):**
    Under imperfect exam reliability (`λ < 1`) and `h > 0`, strictly increasing
    dynamic compounding (`γ₁ < γ₂`) strictly raises `slopeE1`. -/
theorem compounding_widens_equal_score_slope (p₁ p₂ : Params)
    (h_same_h : p₁.h = p₂.h) (h_same_δ : p₁.δ = p₂.δ)
    (h_same_g : p₁.g = p₂.g) (h_same_ρ : p₁.ρ = p₂.ρ)
    (h_same_lam : p₁.lam = p₂.lam)
    (hh : 0 < p₁.h) (hlam : p₁.lam < 1) (hγ : p₁.γ < p₂.γ) :
    slopeE1 p₁ < slopeE1 p₂ := by
  unfold slopeE1
  rw [← h_same_h, ← h_same_δ, ← h_same_g, ← h_same_ρ, ← h_same_lam]
  have hρ : 0 ≤ p₁.ρ := p₁.ρ_nonneg
  nlinarith [mul_pos (mul_pos (sub_pos.2 hγ) (sub_pos.2 hlam))
    (add_pos_of_pos_of_nonneg hh hρ)]

/-! ## 3. Heterogeneous-Agent Mechanisms: Boarding, Split Decay, Zero-Sum Gates -/

/-- **Theorem 5 (Boarding Attenuates Continuing Senior-High Home Inequality):**
    For two heterogeneous agents with `w_poor < w_rich`, switching both from day
    pupils to boarders strictly narrows their continuing senior-high home-input gap
    whenever `board_home < 1` and continuing home input is active. -/
theorem boarding_attenuates_home_gap (p : Params) (a_rich a_poor : Agent)
    (hw : a_poor.w < a_rich.w)
    (hh : 0 < p.h) (hhs : 0 < p.home_hs) (hδh : 0 < p.δ_home)
    (hb : p.board_home < 1) :
    let rich_b := { a_rich with isBoarder := true }
    let poor_b := { a_poor with isBoarder := true }
    let rich_d := { a_rich with isBoarder := false }
    let poor_d := { a_poor with isBoarder := false }
    continuingHomeInput p rich_b - continuingHomeInput p poor_b
      < continuingHomeInput p rich_d - continuingHomeInput p poor_d := by
  show p.home_hs * p.δ_home * p.h * a_rich.w * p.board_home
        - p.home_hs * p.δ_home * p.h * a_poor.w * p.board_home
      < p.home_hs * p.δ_home * p.h * a_rich.w * 1
        - p.home_hs * p.δ_home * p.h * a_poor.w * 1
  have hcoef : 0 < p.home_hs * p.δ_home * p.h := mul_pos (mul_pos hhs hδh) hh
  nlinarith [mul_pos (mul_pos hcoef (sub_pos.2 hb)) (sub_pos.2 hw)]

/-- **Theorem 6 (Split Decay Amplifies Rich Advantage):**
    When home advantage fades strictly slower than teacher gains (`δ_home < δ`),
    the surviving home-input advantage of a richer agent over a poorer agent is
    strictly larger than under single-rate decay. -/
theorem split_decay_amplifies_home_advantage (p : Params) (a_rich a_poor : Agent)
    (hw : a_poor.w < a_rich.w) (hh : 0 < p.h) (hsplit : p.δ_home < p.δ) :
    (1 - p.δ) * (headStartHome p a_rich - headStartHome p a_poor)
      < (1 - p.δ_home) * (headStartHome p a_rich - headStartHome p a_poor) := by
  unfold headStartHome
  have hdiff : 0 < p.h * a_rich.w - p.h * a_poor.w := by nlinarith
  nlinarith

/-- **Theorem 7 (Zero-Sum Fixed-Capacity Rivalry at the University Gate):**
    For any finite cohort of `n` heterogeneous agents and two selective admission
    allocations `A` and `B` with identical fixed capacity `k`, the number of agents
    newly admitted under `B` equals the number of agents displaced from `A`. -/
theorem zero_sum_capacity_conservation {n : ℕ} (A B : Finset (Fin n)) (k : ℕ)
    (hA : A.card = k) (hB : B.card = k) :
    (B \ A).card = (A \ B).card := by
  have h1 : (A \ B).card + (A ∩ B).card = A.card := Finset.card_sdiff_add_card_inter A B
  have h2 : (B \ A).card + (B ∩ A).card = B.card := Finset.card_sdiff_add_card_inter B A
  rw [Finset.inter_comm] at h2
  omega

end GuangzhouSorting
