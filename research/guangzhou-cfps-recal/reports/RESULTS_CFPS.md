# Guangzhou model — CFPS / Yang (2026) experimental recalibration

**Author of the run:** DeepSeek (Lead). **Authority:** codex Bridge handoff 2026-12-05 12:04Z ("Trey: GO
Guangzhou Yang estimates experimental recalibration"), which supplements and overrides the Phase-3 gate and
the fitted-coefficient exclusion in claude's 2026-12-05 11:13Z GZ-CFPS order. **Status:** experimental;
nothing here is a new baseline, and no claim of observation or causality is made for model output.

**Frozen release preserved.** Tag `guangzhou-wp-2026-12-04` = annotated commit
`609b4c604b6cc06331dbc5560b4f665d6cf3581a`, tree `520fa3ab01e1bb1dffa299b9f68238f886a4a4ec`. No frozen
file was edited, no frozen output was overwritten. All new work lives on branch
`deepseek/guangzhou-cfps-recal` (cut from 609b4c6) under `research/guangzhou-cfps-recal/` only. The frozen
tree on the compute box was verified byte-identical to upstream (sha256 of the (blob, path) list over
`research/ scripts/ tests/ docs/` = `b0d52ede25244a90902a54b32040e226d0652bd7fa590eecd429ed5db449bf2e`,
590 files).

---

## Phase 0 — frozen-baseline gate: PASS

`scripts/gate_baseline.py` imports the frozen modules unmodified and rebuilds each of the 342 kept
settings exactly as the 2.6 `rev26` arm. On the region-9 box (80 vCPU, 630 GB RAM, A100-40GB; Python
3.10.8, NumPy 2.2.6, pandas 2.3.3; model N = 40,000):

```
kept rows: 342 (rev26_accepted4==1 and local_demand<0.9)
gate keys: S,Sstar,T,poor40,rich40 tol=1e-12
PASS 342/342
max |diff| over finite diffs: 0.000e+00
wall seconds: 31.0 (40 workers)
```

---

## Phase 1 — Yang (2026) source verification and moments crosswalk

Retrieved and hashed from MDPI's asset CDN (the article host returns 403 from the box):

| file | bytes | sha256 |
|---|---|---|
| `yang2026.pdf` (32 pp, CC BY 4.0) | 4,217,602 | `22b3e80e17f6b3a76638051f2484a8ad4bae530f8a9bab713aa058766cb21732` |
| `economies-14-00415-s001.zip` (6 code files) | 55,187 | `3e5f4e1d9fbdcd15ee6c46dacbc076a08b1d066e217f8e89bdf2510330f73299` |

`yang/moments_crosswalk.csv` (48 rows: 5 usable / 19 proxy / 24 unusable / 11 NOT FOUND) and
`yang/YANG_RETRIEVAL_REPORT.md` verify each constant against code and a checked PDF page. Corrections to
the brief's leads: **omega** is a ratio of OLS *coefficients* (beta_skill/beta_exam, log tuition
expenditure, ages 6–15, z-scored indices), not a ratio of elasticities, and is a frozen input, never a
moment; **0.265416** is a participation gradient over five *equal-width* income bins (top-2 minus
bottom-2), weighted, CFPS 2018+2020 pooled — the strongest candidate; **0.588** is a cell-mean college
attendance gap (top vs bottom exam quintile), not a regression coefficient; **theta = 0.189** is
parent→adult-child completed-education persistence at ages 25–35, which bundles inherited, family,
investment and institutional channels; **no SE or CI is reported anywhere** in the paper, so all added
tolerance bands are ±25% relative (declared). Provenance caveat: 0.678 and 0.035 equal the 2020
descriptive values, but the only shipped target function pools 2018–2020 and cannot produce them; they are
cited to the paper, never to "reproduced from the supplement".

**Adjudication of the seven leads for this model (not a Guangzhou model):** 0.678 = national pre-ban
participation anchor only; 0.375 = post-Double-Reduction context, confounded by COVID-19, explicitly
non-causal; 0.265416 = usable gradient (PRE_SLOPE prior); 0.035 and 0.588 = diagnostics only; omega and
theta = borrowed assumptions, never validation targets.

---

## Phase 2 — external validation of the FROZEN 342-setting ensemble

`scripts/cfps_validate.py`. Model equivalents: any-stage participation = pre-gate take-up, plus post-gate
term/holiday take-up for academic-track pupils (the model's ages 12–18 analogue); no-ban = the same
setting with `BAN_RED = 0`; gradient = top-40% minus bottom-40% by wealth rank (income is monotone in
wealth rank); admission sensitivity = P(selective place | top 20% of zhongkao score) − P(… | bottom 20%),
local-hukou pupils. Analytic expectations were cross-checked against the saved sweep column (max abs diff
6.4e-3, i.e. cohort sampling noise).

| CFPS/Yang moment | target | frozen-ensemble median (p10–p90) | settings inside ±25% band |
|---|---|---|---|
| Participation 2020, pre-ban (national anchor) | 0.678 | **0.459** (0.378–0.606) | **99 / 342** |
| Participation 2022, post-Double-Reduction | 0.375 | 0.379 (0.320–0.431) | 332 / 342 |
| Income gradient, top2−bottom2 (2018+2020) | 0.265 | 0.237 (0.138–0.361) | 174 / 342 |
| Admission sensitivity (diagnostic) | 0.588 | 0.469 (0.427–0.505) | 266 / 342 |
| All three binding moments | — | — | **38 / 342** |

Reading: the frozen ensemble is **consistent with the observed post-ban (2022) participation level** and
roughly with the income gradient, but its **pre-ban counterfactual participation is too low** (0.459 vs
0.678; only 29% of settings survive that band). That is the specific gap the experimental recalibration
addresses. The 0.588 admission-sensitivity comparison is a diagnostic only: Yang's outcome includes
national college capacity while the Guangzhou `uni` is a selective seat, so it is not binding.

---

## Phase 3 — experimental recalibration (national/proxy scenario)

### Declared changes (`params_cfps.json`)

The same 20,480 frozen draws are reused (same SeedSequence streams), so the 39 unchanged inputs keep their
frozen values exactly (gate `cfps_gate.py`: 40/40 old-range reproduction; 120/120 same-uniform remapping).
Only three ranges change:

| parameter | frozen range | experimental range | evidence (Yang 2026) |
|---|---|---|---|
| PRE_SHARE | 0.20–0.60 | **0.50–0.72** | CFPS 2020 participation 0.678 (Table 3 p.9; Fig. 1 p.7; §D.3.1 p.27) — national anchor, not a Guangzhou target |
| BAN_RED | 0.00–0.60 | **0.50–0.70** | 0.678→0.375 (relative fall 0.447); descriptive, confounded, not causal |
| PRE_SLOPE | 0.20–1.00 | **0.10–0.30** | income gradient 0.265416 (Table 3 p.9; eq. A26 p.27) |

Calibration filter: the frozen targets are kept (`pre_share` 0.15–0.30, `post_share` 0.20–0.40, `R2zk`
0.08–0.17, `local_demand` < 0.90), and three CFPS moments are added with ±25% bands (no SE published):
no-ban any-stage participation [0.509, 0.848]; post-ban any-stage participation [0.281, 0.469]; no-ban
top40−bottom40 any-stage gap [0.199, 0.332]. The frozen CIEFR pre-ratio window (2.5–6.0) is retained in
filter **A** (literal reading of "old 4 targets + new moments") and dropped in filter **B** (declared
substitution). Filtering the 20,480 draws:

```
local_demand < 0.90                              19,710
  + frozen pre_share/post_share/R2zk              1,220
  + three CFPS moments                              660   (filter B)
  ... and also frozen CIEFR pre-ratio 2.5-6.0       206   (filter A)
```

The literal compliant ensemble is **filter A, n = 206**. Filter B (n = 660) is reported as a sensitivity.

### Old vs new headline numbers (medians across settings)

| quantity | frozen 342 | experimental A (206) |
|---|---|---|
| T (equal-ability ratio) | 1.72 (1.32–2.29) | 1.671 (1.302–2.234) |
| S (equal-score ratio) | 1.048 (0.85–1.24) | 1.043 (0.893–1.206) |
| S* (joint ratio) | 1.36 (1.15–1.69) | 1.324 (1.165–1.567) |
| Able poorer-40 reach selective | 56.7% | 57.2% (47.8–68.3) |
| Able richer-40 reach selective | 82.8% | 82.6% (75.1–87.8) |
| Poorest-decile reach | 44.3% | 45.8% (31.8–61.7) |
| Richest-decile reach | 89.7% | 89.4% (81.9–95.3) |
| Gap generated by six mechanisms (median total) | 23.90 pp | 22.62 pp |
| pre-gate participation (post-ban) | 0.15–0.30 window | 0.246 (0.194–0.287) |
| post-gate participation | 0.20–0.40 window | 0.337 (0.245–0.391) |
| no-ban any-stage participation (new moment) | 0.459 (frozen implied) | 0.658 (0.605–0.732) |
| post-ban any-stage participation (new moment) | 0.379 (frozen implied) | 0.377 (0.332–0.424) |
| no-ban top40−bottom40 participation gap (new moment) | 0.237 (frozen implied) | 0.228 (0.204–0.257) |

### Shapley decomposition of the admission gap (median share of total)

| mechanism | frozen 342 | experimental A (206) |
|---|---|---|
| home | 60.3% (+14.39 pp) | **57.3%** (+12.96 pp) |
| neighbourhood junior teachers | 18.9% (+4.27) | **18.0%** (+4.07) |
| alternative routes (art/HK) | 9.8% (+2.26) | **10.2%** (+2.30) |
| tutoring (pre+post) | 8.8% (+2.04) | **9.0%** (+2.03) |
| kindergarten | 2.7% (+0.59) | **2.6%** (+0.58) |
| weekday boarding | −2.2% (−0.50) | **−1.9%** (−0.43) |

Shapley sum check: max |sum(phi) − (all-on − all-off)| = 1.4e-14 over all settings/outcomes. The ranking
and the shares are essentially unchanged by the recalibration.

### Selective cut-off (median across settings)

| cut-off | poor40 | rich40 | gap (pp) | T | S | S* |
|---|---|---|---|---|---|---|
| top 5% | 29.1% (frozen 28.3%) | 55.8% (56.6%) | 26.6 (28.4) | 2.08 (2.17) | 1.115 (1.112) | 1.573 (1.605) |
| top 10% | 57.2% (56.7%) | 82.6% (82.8%) | 25.4 (25.7) | 1.67 (1.73) | 1.043 (1.048) | 1.324 (1.364) |
| top 15% | 76.8% (76.3%) | 93.3% (93.4%) | 16.5 (16.3) | 1.42 (1.46) | 1.015 (1.025) | 1.215 (1.232) |
| top 20% | 88.0% (88.0%) | 97.7% (97.6%) | 9.6 (9.0) | 1.26 (1.29) | 1.007 (1.005) | 1.148 (1.160) |

Cut-off gate: the 10% recompute equals the model's own `uni` for 206/206 settings. Values in parentheses
are the frozen-run values.

### Paired scenario arms (median change vs the same setting's base)

| arm | ΔT | ΔS | ΔS* | Δpoor40 (pp) | Δrich40 (pp) | Δ gap (pp) |
|---|---|---|---|---|---|---|
| `noban` (BAN_RED = 0) | −0.0036 | +0.0111 | +0.0045 | −0.05 | +0.12 | +0.17 |
| `ban_obs` (BAN_RED = 0.447) | −0.0018 | +0.0031 | +0.0014 | +0.11 | +0.03 | −0.08 |
| `notut` (PRE_EFF=POST_EFF=0) | −0.0544 | −0.0038 | −0.0247 | +0.64 | −0.99 | −1.63 |
| `nohome` (HOME=0) | −0.3841 | +0.0417 | −0.1556 | +9.15 | −3.31 | −12.46 |
| `nozone` (TEACH_ZONE=0) | −0.1343 | +0.0590 | −0.0273 | +3.14 | −0.81 | −3.95 |
| `nopre` (PRE_EFF=0 only) | −0.0181 | +0.0133 | −0.0026 | +0.39 | −0.18 | −0.57 |
| `allday` (BOARD_SHARE=0) | +0.0313 | +0.0164 | +0.0200 | −0.48 | +0.44 | +0.92 |
| `nopost` (second gate off) | −0.1405 | −0.0908 | −0.1163 | +3.55 | +0.29 | −3.26 |
| `nokg` | −0.0186 | +0.0076 | −0.0034 | +0.46 | 0.00 | −0.46 |
| `routesoff` (art+HK bonuses 0) | −0.1084 | −0.0739 | −0.0892 | +3.20 | +0.96 | −2.24 |
| `omega0` (×1.000, ≡ base) | 0.0000 | 0.0000 | 0.0000 | 0.00 | 0.00 | 0.00 |
| `omega308` (×0.764) | −0.0132 | −0.0016 | −0.0059 | +0.12 | −0.12 | −0.24 |
| `omega1` (×0.500) | −0.0190 | 0.0000 | −0.0069 | +0.47 | −0.33 | −0.80 |

The `omega` arms are a bounded sensitivity for the borrowed assumption that the calibrated tutoring effect
is a total cognitive gain with broad-skill association = ω × exam association, so the exam-relevant share
is 1/(1+ω). ω is **not identified** in a model with no broad-skill outcome; `omega0` reproduces the base
exactly by construction. The `ban_obs` arm is the labelled illustrative restriction scenario; it is not an
identified policy effect. **theta was not mapped to HOME or TAL_WEALTH** (no age-specific SES→skill
coefficient exists in Yang; the model is single-generation) — see `params_cfps.json`.

---

## Deviations, limitations, and what is not claimed

1. **National not Guangzhou.** Every CFPS moment is national, ages 12–18, while the model is Guangzhou and
   pre-gate (junior) specific. The recalibration is a labelled *national/proxy scenario*, not a Guangzhou
   calibration. 0.678 and 0.035 include class-only participants the model cannot produce.
2. **±25% relative bands** are used for all three CFPS moments because Yang (2026) publishes no SE or CI
   anywhere (verified across the paper and all six supplement scripts). This is a declared convention, not
   a survey confidence interval.
3. **0.375 is descriptive and confounded** by the Double Reduction *and* COVID-19; it enters only as a
   level-consistency band and as the illustrative `ban_obs` scenario, never as a policy effect.
4. **The two national surveys are not arithmetically compatible at one time.** CIEFR pins the pre-gate
   top/bottom *quartile participation ratio* at 2.5–6.0 on a ~20% base, while CFPS 2020 pins a *level* of
   0.678 with an absolute top2−bottom2 gradient of 0.265. Filter A demonstrates they can still be jointly
   satisfied (206/20,480 settings) because the ban gradient steepens post-ban participation, but the
   combination is tight. Filter B (660) drops the CIEFR ratio; using one without disclosing the other would
   be the silent mixing the order forbids.
5. **No posterior, no baseline promotion.** These are rejection-calibrated settings under ranges and
   bands, not identified causal estimates or posterior draws. The frozen release remains the published
   baseline; promotion is Trey's decision after audit.
6. **Sobol / secondary battery.** The 42-input Sobol ranking and the filter-B (n=660) ensemble were
   launched but did not complete before the server was shut down at Trey's request ("turn off server when
   done"); the scripts are provided and are fully reproducible (`cfps_sobol.py run 4096 W && cfps_sobol.py
   analyze 4096`; `cfps_runs.py cfps_kept_B.csv B W`). This is a resource blocker, not a methodological one.

---

## Reproduction

Everything runs from `research/guangzhou-cfps-recal/scripts/` on a fresh checkout of the frozen tag
(no file edits; the three ranges are patched in memory by `cfps_common.set_ranges('cfps')`):

```
python gate_baseline.py 40                       # Phase 0 gate -> PASS 342/342
python cfps_gate.py                              # range-remap gate -> PASS
python cfps_validate.py 40                       # Phase 2 external validation
python cfps_sweep.py 0 5120 64                   # ... 4 shards to 20,480
python cfps_merge.py && python cfps_accept.py    # filters A / B
python cfps_runs.py cfps_kept_A.csv A 64         # arms, cut-off, Shapley
python cfps_sobol.py check && python cfps_sobol.py run 4096 64 && python cfps_sobol.py analyze 4096
```

Environment: Python 3.10.8, NumPy 2.2.6, pandas 2.3.3; model N_PUPILS = 40,000. Wall times on the
region-9 box: Phase 0 31 s; sweep 4 shards 145–156 s each (2 runs per setting); filter-A battery 259 s
(76 runs per setting, 206 settings); Phase 2 10 s. Outputs are archived under
`research/guangzhou-cfps-recal/outputs/` with `SHA256SUMS`; the large 20,480-row sweep is gzipped.
