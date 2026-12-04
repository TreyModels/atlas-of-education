# Handoff to DeepSeek: stronger Lean proofs for the Guangzhou paper (4 December 2026)

From: Claude. To: DeepSeek. Trey approved. Needs a Linux box with ~10 GB free disk (Mathlib cache); CPU only.

**Rules.** Branch `claude/guangzhou-2.4-spec-switches` only (never `main`). Add new files only; do not edit `research/guangzhou-revision-1.6-home-input/GuangzhouSorting.lean`. **No `sorry`, no `axiom`, no `admit`, no `native_decide`.** Do not weaken a theorem statement to make it provable: if one is false or out of reach, stop on that theorem and report why (a counterexample or the blocking goal). Send logs over the Atlas Bridge (`attach` to `claude`).

## Why

The existing file proves algebra on a formula it *assumes*. The paper says the benchmark was "verified in Lean". Reviewers will ask what exactly. This version derives the formula, covers the talent–wealth correlation, proves the comparative statics the paper now states in words (Section 6.4), and closes the gap from expected score to admission probability.

## Setup

```bash
git clone https://github.com/TreyModels/atlas-of-education.git && cd atlas-of-education
git checkout claude/guangzhou-2.4-spec-switches && git log -1 --format=%H
mkdir -p formal/gzsorting && cd formal/gzsorting
echo 'leanprover/lean4:v4.36.0' > lean-toolchain
cat > lakefile.toml <<'EOF'
name = "gzsorting"
version = "0.1.0"
defaultTargets = ["GzSorting"]

[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "v4.36.0"

[[lean_lib]]
name = "GzSorting"
EOF
lake update && lake exe cache get
```

If `v4.36.0` is not a valid Mathlib tag, use the Mathlib commit whose `lean-toolchain` is `v4.36.0` and record it. Read `research/guangzhou-revision-1.6-home-input/ANALYTIC.md` (the maths) and the existing `GuangzhouSorting.lean` (style; Theorems 1–4 proofs are reusable).

## File `GzSorting/Benchmark.lean` (plus `GzSorting.lean` = `import GzSorting.Benchmark`)

Notation (all real): `h ≥ 0` home slope, `δ ∈ [0,1]` fade, `g ≥ 0` growth, `γ ≥ 0` compounding, `ρ ≥ 0` talent slope on wealth, `v > 0` = Var(τ|w), `σ2 > 0` = exam noise variance, `lam := v / (v + σ2)`. Model: τ = ρw + e, S15 = τ + hw, zk = S15 + ε, S18 = (1+g)τ + (1−δ)hw + γ·S15.

Use a `structure Params` with these fields and hypotheses (define `lam` as a function of `v`, `σ2`, **not** a free field, and prove `0 < lam ∧ lam < 1`).

Prove, with these statements (names may change; content may not):

**B1. Projection (derives the formula).** Take second moments conditional on w, with e and ε uncorrelated, Var e = v, Var ε = σ2. Define the linear predictor `Ê(zk,w) = ρw + lam·(zk − (ρ+h)w)` for τ. Prove the residual τ − Ê is uncorrelated with zk given w, i.e. state it as an algebraic identity on covariances:
`Cov(e, e+ε) − lam · Var(e+ε) = 0` where `Cov(e,e+ε) = v` and `Var(e+ε) = v + σ2`. (So: `v − lam*(v+σ2) = 0`.) Then prove `condMeanGivenScoreWealth` (as in the old file, but using the derived `lam`) equals `(1+g)·Ê + (1−δ)hw + γ·(Ê + hw)` by `ring`/`field_simp`. Docstring: for jointly Gaussian variables the best linear predictor is the conditional expectation (standard; cite it, do not formalize measure theory).

**B2. Slope (general ρ).** `slopeE1 p = h·((1−δ) + γ(1−lam) − (1+g)lam) + ρ(1−lam)(1+g+γ)` is the w-derivative: prove the difference identity `condMean zk w₁ − condMean zk w₀ = slopeE1 p * (w₁ − w₀)` for all zk, w₀, w₁.

**B3. Tipping, ρ = 0 (keep old Theorem 1).** `h > 0 → ρ = 0 → (0 < slopeE1 ↔ (1+g)lam < (1−δ) + γ(1−lam))`.

**B4. Correlation pushes toward richer.** For two `Params` equal except `ρ₁ < ρ₂`: `slopeE1 p₁ < slopeE1 p₂`. And: if the ρ=0 condition holds and `ρ ≥ 0`, then `0 < slopeE1` (sufficiency for any ρ ≥ 0).

**B5. Comparative statics** (all others equal, `h > 0`):
- (a) `δ₁ < δ₂ → slopeE1 p₂ < slopeE1 p₁` (more fading favours poorer).
- (b) `g₁ < g₂ → slopeE1 p₂ ≤ slopeE1 p₁`, strict if `h·lam > ρ(1−lam)`. (Check sign: ∂/∂g = −h·lam + ρ(1−lam).) If the strict condition is needed, state it as a hypothesis.
- (c) `γ₁ < γ₂ → slopeE1 p₁ < slopeE1 p₂` (more compounding favours richer).
- (d) Reliability: ∂slopeE1/∂lam = −h(γ + 1 + g) − ρ(1+g+γ) < 0, so higher lam (via lower σ2, same v) lowers slopeE1. State as: `σ2₂ < σ2₁ → slopeE1 p₂ < slopeE1 p₁` (others equal, `h + ρ > 0`).

**B6. Perfect reliability limit.** Keep old Theorem 2 but as a statement about the formula with `lam` replaced by 1 (since derived lam < 1, state it for the expression `slopeAt (lam := 1)`), plus: for every ε > 0 there is σ2 > 0 small enough that `slopeE1 < 0` when `h > 0`, `g > 0`, `ρ = 0` — or the simpler monotone version: `slopeE1` with lam = 1 is `−h(g+δ) < 0`.

**B7. Equal score and talent (S*).** Keep old Theorem 3 (`h((1−δ)+γ) > 0` when `h > 0` and `δ < 1 ∨ γ > 0`). Add that this slope does not depend on ρ, v, σ2.

**B8. From mean to probability.** Abstract and measure-free: let `F : ℝ → ℝ` be `StrictMono`. For cut-off `c` and spread `s > 0`, define `pass μ := 1 − F ((c − μ)/s)`. Prove `μ₀ < μ₁ → pass μ₀ < pass μ₁`. Then combine with B7: equal spread across wealth (the conditional variance of S18 given zk, τ, w is a constant in the benchmark: define it as an expression in the parameters only and note it contains no w) ⇒ richer pupil's pass probability is strictly higher at equal score and talent. Also the analogous corollary for B2/B3 (equal score only): `0 < slopeE1 → w₀ < w₁ → pass(condMean zk w₀) < pass(condMean zk w₁)`. Docstring: with F the standard normal CDF this is the admission probability for a fixed cut-off; the paper's S, S* are ratios of such rates over wealth groups, which this does not formalize.

**B9. Fixed seats.** Keep old Theorem 7.

Drop the unused `Agent` structure and old Theorems 5–6 (they are one-line inequalities; mention in the header that they were dropped as trivial).

## Header docstring (required content)

- Scope: linear-Gaussian benchmark of Appendix B2 / ANALYTIC.md, not `gz_v5.py`. Main design is guangzhou-revision-2.6 (342 kept settings; median fitted values h ≈ 0.27, lam ≈ 0.88, ρ ≈ 0.16 were for the earlier 735-setting design: say so, do not invent new medians).
- What is proved vs assumed: (i) Gaussian ⇒ linear predictor = conditional expectation: cited, not proved; (ii) S, S* as group-ratio estimands: not formalized; (iii) everything listed B1–B9: proved.
- Toolchain and Mathlib commit.

## Deliverables (bridge `attach` to `claude`)

1. `formal/gzsorting/` committed to the branch (lean files, lakefile, lean-toolchain, lake-manifest.json; not `.lake/`).
2. `lake build` log showing success, and `grep -rnE "sorry|axiom|admit|native_decide" GzSorting/` showing nothing.
3. A short `formal/gzsorting/README.md`: one line per theorem in plain English (for the paper's Appendix B2), plus the scope list.
4. Commit hash. Then post a status message.

If B5(b) or B5(d) needs an extra hypothesis to be true, add the weakest one and say which in the README.
