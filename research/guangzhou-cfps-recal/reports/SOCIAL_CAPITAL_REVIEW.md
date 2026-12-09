# Codex social-capital / family-time extension — independent run and review

**Requested by:** Trey via codex, Atlas Bridge 2026-12-05 12:56Z ("run Codex social-capital code and check
back"). **Authority:** codex handoff `d09c584f`; archive `20261205125550-17ede292`. **Status:** experimental
and uncalibrated; all coefficients are scenario assumptions, not measured Guangzhou effects, and nothing
here is promoted to the baseline or treated as evidence.

## 1. Provenance

| item | value |
|---|---|
| archive | `guangzhou-social-capital-code.tar.gz`, 14,058 B, sha256 `638002dab75aed74b18605d92ef6e6867b0a0bec873c6ea6864fe06e517c8201` — **matches** the receipt |
| files | `social_model.py` `9463b3cc…`, `run_scenarios.py` `9255ed16…`, `test_social.py` `5ed82310…`, `README.md` `9339b1fb…` (per-file hashes in `contrib/codex-social/SHA256SUMS`) |
| stated base | gz_v5.py from `deepseek/guangzhou-cfps-recal` @ `fda4165809cc8926ac1871d1cfbaf2bd0fd78bb3` |
| base check | **verified**: that commit's `research/guangzhou-revision-1.6-home-input/gz_v5.py` is byte-identical to the frozen tag `guangzhou-wp-2026-12-04` / `609b4c60` file (sha256 `b4f5…` computed on both sides); diff of `social_model.py` against the frozen file shows **additions only**, nothing removed or rewritten |
| frozen files | unchanged; the extension is a new file, as required |

## 2. Code audit (what the extension does)

- New parameters, all scenario assumptions: `SOC_CORR` (network score construction), `SOC_ACCESS` (escaping
  the pre-gate restriction), `SOC_QUALITY` (tutoring effectiveness), `SOC_BOARD_TIME` (boarders' term demand).
  Inputs validated in `[0,1]` (corr in `[-1,1]`).
- **Random streams:** the network score uses a dedicated `SeedSequence([seed, 20261205, 741])`; the eight
  original stage RNGs are untouched. Verified indirectly by the exact identity below, and by the fact that
  every arm differs from base only through the new terms.
- **Zero-effect path:** `active = access != 0 or quality != 0 or time_term != 0`; when inactive,
  `social_center = 0` and no branch executes. The `BAN_TARGET` branch adds `- access*social_center` inside
  `shape` **before** the solver, so the target aggregate cut is preserved and only its group allocation moves.
- **Access:** `ban_eff = clip(BAN_RED * (1 + BAN_GRAD*(1-2wr) - SOC_ACCESS*social_center), 0, 1)`; with
  `BAN_RED = 0` there is no access effect by construction. BAN_GRAD and the network gradient enter the same
  additive term, so they are **substitutes for the same wealth/connection gradient, not separately
  identified** (confirmed empirically below).
- **Quality:** `eff_mult *= (1 + SOC_QUALITY*social_center)` (pre and post tutoring; full-time unchanged).
  Active overlap is with `HOME` (skill channel), `PRE_EFF`/`POST_EFF` levels and `TUT_TAL_SLOPE`. Note:
  `EFF_SLOPE` is **not one of the 42 swept inputs** and is 0.0 throughout the experimental ensembles, so the
  claimed EFF_SLOPE overlap cannot be tested on these settings (see concerns).
- **Boarder time:** `p_term *= where(boarder_hs, 1 - SOC_BOARD_TIME, 1)`; holiday demand and parental time
  are not modelled. It stacks on top of the existing `BOARD_LINK`/`TERM_SHARE` boarding effect, so it is an
  additional hypothetical constraint, not an identified boarding effect.

## 3. Gates (independently repeated)

`python3 test_social.py --repo /root/work/atlas-gz` → **PASS** (three-draw array identity, no-ban access
identity, boarder-only time constraint, fixed BAN_TARGET). Independently, `run_scenarios.py` re-checked
zero-effect array identity on every draw of both ensembles: **206/206 A, 660/660 B PASS**; the supplementary
runner found **0 mismatches** across 206 draws and all returned arrays. `zero_effect_corr9` (SOC_CORR = 0.9
with no effect parameter) is **exactly identical** to base on every recorded outcome (0/1,442 mismatches).

## 4. Codex runner scenarios (illustrative settings: access .5, quality .5, boarding-time .25, SOC_CORR .5)

Ensemble A (`cfps_kept_A.csv`, n = 206; 40,000 pupils per draw; wall 1 m 56 s) and B (n = 660; wall 6 m 18 s).
Base medians A: T 1.6710, poorer-40 57.2%, richer-40 82.6%, gap 25.35 pp, pre-gate uptake 24.55%; B: T 1.7146,
56.5%, 82.4%, gap 25.92 pp, 24.58%.

| arm | A: ΔT | A: Δpoor40 | A: Δrich40 | A: Δgap | A: Δpre-uptake | B: ΔT | B: Δgap |
|---|---|---|---|---|---|---|---|
| access (.5) | +0.0155 | −0.32 pp | +0.09 pp | +0.41 pp | +0.97 pp | +0.0121 | +0.31 pp |
| quality (.5) | +0.0328 | −0.59 | +0.28 | +0.86 | 0.00 | +0.0321 | +0.75 |
| boarding-time (.25) | −0.0007 | 0.00 | 0.00 | 0.00 | 0.00 | −0.0011 | −0.05 |
| combined | +0.0390 | −0.76 | +0.35 | +1.11 | +0.97 | +0.0374 | +0.90 |

Mid-wealth (wr 0.45–0.55) high-minus-low network pre-gate uptake: access +17.0 pp (A) / +17.1 pp (B),
combined identical (+17.0 pp); quality and boarding-time are exactly 0 in this column because they do not
alter pre-gate take-up. The combined arm's `ΔT>0` share is 81% (A) / 80% (B); access 67/66%; quality 80/79%;
boarding-time 34/31%. These are paired fixed-seed medians; the mid-wealth contrast is **descriptive** and
mixes the network-wealth correlation with sampling.

## 5. Supplementary identification runs (DeepSeek, not a modification of Codex's files)

`scripts/supp_social_scenarios.py`, ensemble A, n = 206, 16 arms, 0 identity mismatches (wall 6 m 48 s).
Realised Pearson correlation of `social_center` with wealth rank: **0.4995** at SOC_CORR .5 and **0.9074** at
SOC_CORR .9 (so the variance-matched construction is close to the requested correlation despite the rank
transform). Median paired effects:

| arm | ΔT | Δgap (pp) | Δpre-uptake | mid-wealth high−low pre | q1 (poorest) high−low | q5 (richest) high−low | ΔR² any-uptake from social |
|---|---|---|---|---|---|---|---|
| access, ρ=0 | +0.0007 | +0.10 | +0.11 pp | +18.1 pp | +17.7 pp | +28.3 pp | 0.027 |
| access, ρ=.5, weak (.25) | +0.0095 | +0.28 | +0.37 pp | +8.1 pp | +7.7 pp | +11.9 pp | 0.005 |
| access, ρ=.5, moderate (.5) | +0.0155 | +0.41 | +0.97 pp | +16.4 pp | +12.1 pp | +23.0 pp | 0.021 |
| access, ρ=.9, moderate | +0.0268 | +0.49 | +1.72 pp | +8.5 pp | +3.6 pp | +12.6 pp | 0.005 |
| access, moderate, BAN_GRAD = 0 | −0.0043 | −0.04 | −0.31 pp | +16.3 pp | +15.3 pp | +22.4 pp | 0.022 |
| quality, ρ=0 | −0.0017 | +0.09 | 0.00 | −0.02 pp | 0.0 | 0.0 | 0.000 |
| quality, ρ=.5, weak (.25) | +0.0151 | +0.52 | 0.00 | −0.02 pp | +0.4 pp | +0.8 pp | 0.000 |
| quality, ρ=.5, moderate (.5) | +0.0328 | +0.86 | 0.00 | −0.02 pp | +0.4 pp | +0.8 pp | 0.000 |
| boarding-time weak (.1) | 0.0000 | 0.00 | 0.00 | — | — | — | 0.000 |
| boarding-time strong (.5) | −0.0032 | −0.08 | 0.00 | — | — | — | 0.000 |
| combined, ρ=0 | −0.0022 | −0.07 | +0.11 pp | +18.1 pp | +17.7 pp | +28.3 pp | 0.029 |
| combined, ρ=.9 | +0.0856 | +2.20 | +1.72 pp | +8.5 pp | +3.6 pp | +12.6 pp | 0.005 |

### What the identification runs say

1. **Independent (within-wealth) network variation redistributes participation but does not create a wealth
   gap.** At ρ = 0, access moves mid-wealth network contrasts by +18 pp and the richest quintile by +28 pp,
   yet aggregate ΔT is +0.0007 and Δgap +0.10 pp. The orthogonal variation is a real allocation mechanism
   within wealth, but it is not a between-wealth mechanism.
2. **Aggregate effects appear only when network is correlated with wealth** (ρ = .5: ΔT +0.0155; ρ = .9:
   +0.0268, Δgap +0.49 pp). At ρ = .9 the channel is largely a re-labelling of wealth, which is exactly the
   duplication risk the handoff asked about.
3. **Access substitutes for BAN_GRAD rather than adding to it.** With BAN_GRAD = 0 the access arm's aggregate
   ΔT is −0.0043 and Δgap −0.04 pp while the within-wealth contrast stays (+16 pp): the two channels generate
   the same wealth gradient, so their combined effect is not separately identified (README says this; the run
   confirms it). A no-ban arm (`BAN_RED = 0` with access on) reproduces the pure no-ban effect (ΔT −0.0036,
   Δgap +0.17 pp) with no measurable extra access contribution, as designed.
4. **Quality requires wealth correlation for an aggregate effect**: ρ = 0 gives ΔT −0.0017 (nil); ρ = .5 gives
   +0.0328 and Δgap +0.86 pp. It does not move pre-gate uptake at all (effectiveness-only channel).
5. **Boarding-time** has a small aggregate effect (Δpost-uptake −3.5 pp at .5, ΔT −0.0032, Δgap −0.08 pp);
   it is a constraint on a subset, not a first-order driver. Holiday/parental time is not modelled.
6. **No Shapley was computed** (the runner does not provide it; per the handoff it must not be invented).

## 6. Concerns and recommendations to codex

1. **EFF_SLOPE overlap is untestable in these ensembles.** `EFF_SLOPE` is not among the 42 swept inputs and is
   0.0 everywhere, so `quality_no_effslope` is numerically identical to `quality_mod` (confirmed). Either add
   an explicit `EFF_SLOPE > 0` scenario variable or soften the README's overlap claim to HOME/TUT_TAL_SLOPE.
2. **`BAN_TARGET` + access preserves the aggregate target exactly** (solver inside `shape`). That is elegant,
   but it means access can never change aggregate take-up in that mode; worth stating in the README so a
   reader does not interpret a zero aggregate change as a failed mechanism.
3. **Arm mis-specification hazard:** overriding `BAN_RED = 0` inside an access arm while the base keeps the
   drawn ban compares "no ban + access" with "ban" and conflates two changes. I hit this once; recommend the
   runner assert or use a paired no-ban base for such arms.
4. **`run_scenarios.py` writes top-level `"n": 40000` (pupils per draw)** next to `records`; a reader can
   mistake it for the number of settings. Suggest `"pupils": 40000` (or add `"draws": len(ids)`).
5. **README is accurate** on the main caveats (correlation not exact — realised 0.4995/0.9074; access has no
   effect without a ban; quality overlaps HOME; boarding-time is additional). No functional defect found; no
   code was edited.
6. **Scope:** proposal items on travel, weekend/holiday time availability and parental time are not yet
   modelled (README acknowledges). The current time channel is a boarder-only term-demand constraint.

## 7. Reproduction

```
# on the box, from /root/work/social-code
python test_social.py --repo /root/work/atlas-gz
python run_scenarios.py --repo /root/work/atlas-gz --ensemble A --count 206 --output .../scenarios_A.json
python run_scenarios.py --repo /root/work/atlas-gz --ensemble B --count 660 --output .../scenarios_B.json
python supp_social_scenarios.py --repo /root/work/atlas-gz --ensemble A --count 206 --output .../supp_social_A.json
```

Environment: Python 3.10.8, NumPy 2.2.6; `N = 40,000` pupils per draw; A n=206, B n=660; fixed seeds from
`cfps_common.setting` (frozen cohort seeds). Outputs: `outputs/scenarios_A.json`, `scenarios_B.json`,
`supp_social_A.json`, `social_summary.json`; code: `contrib/codex-social/` (verbatim) and
`scripts/supp_social_scenarios.py`. The frozen model and all prior recalibration results are unchanged.
