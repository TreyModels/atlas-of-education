# Corrected PRE_SLOPE run — resumed from the Codex checkpoint and completed on the server

**Authority:** Trey via codex, Atlas Bridge 2026-12-05 14:01Z (`run / resume PRE_SLOPE correction on server
from Mac checkpoint`, handoff `85ce9f7d`). **Status:** experimental; the corrected run **supersedes the
earlier A/B experimental numerical results** (old A n=206 / B n=660) and the provisional numbers in the
paper/ZIP, pending audit. The frozen baseline, the Codex social-capital coefficients and every prior
published output remain as they were; nothing was promoted to baseline and the paper was not edited.

## 1. Provenance and immutability

| item | value |
|---|---|
| checkpoint | `guangzhou_slope_recheck_checkpoint.zip`, 10,197,155 B, sha256 `e74db0dda42be141c506ef06f42406bc8de8d169ded0d43be7f8036aeca7cbe6` — matches receipt attachment `20261205140110-5f090598` |
| checkpoint contents | 18 files, all matching its internal `SHA256SUMS.txt` (14 scripts, 3 result files, checksums); 64 + 16,991 = **17,055 sweep draws** (0–17054) and **80** 64-coalition decomposition rows |
| base commit | `deepseek/guangzhou-cfps-recal` @ `d0b1cb0793f811409d607c36139fe96c4bed93a7` |
| base check | the extracted `research/` tree has **633/633 files** matching their upstream git blob hashes; frozen `gz_v5.py` is the frozen tag file (`609b4c60`), unchanged |
| code integrity | checkpoint scripts copied verbatim (hashes in `scripts/` against `checkpoint/CHECKPOINT_SHA256SUMS.txt`); the only added scripts are the three audit tools. No checkpoint file was edited |
| inputs | 40,000 pupils per setting; original SeedSequence streams; 20,480 draws; `PRE_SLOPE` range corrected to **(0.10, 1.00)**; `PRE_SHARE` (0.50, 0.72) and `BAN_RED` (0.50, 0.70) unchanged; original A/B screens and ±25% descriptive bands unchanged |

## 2. Platform equivalence and the no-mixing decision

Checkpoint was produced on the MacBook (Python 3.10.2, NumPy 1.24.3, Apple arm64). Server run used Python
3.10.8 with a purpose-built venv pinned to **NumPy 1.24.3**, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`,
22-core cgroup quota on a 208-vCPU host, 1 TB RAM.

- Checkpoint baseline gate re-run on the server: **PASS 342/342, max |diff| 0.0** (1.6 s).
- Representative replay (6 stratified draws, all fields): max abs diff **7.8e-16**, only `base_R2zk` /
  `base_R2gk`.
- Full checkpoint comparison, all 17,055 checkpointed draws re-computed on the server: **0 fields differ by
  >1e-12** (max 1.39e-15, again only the correlation-based `R2` columns) and **0 acceptance-flag differences**
  (A and B) → the checkpoint is *decision-equivalent*.
- Because exact bit equality across architectures is unattainable and 8 rows sit within 1e-9 of a band edge,
  the **entire 20,480-draw sweep was recomputed server-side** and only server-computed rows are used
  downstream. The checkpoint is preserved untouched as provenance (`checkpoint_pristine/`, checksums). No
  Mac and server rows are mixed.

## 3. Gates (all PASS)

| gate | result |
|---|---|
| frozen main model vs saved 2.6 metrics | PASS 342/342, max \|diff\| 0.0 |
| merged sweep | 20,480 unique draws 0–20,479, zero error fields |
| exact Shapley + arms (filter B) | 317/317 settings complete |
| Shapley sum check | max \|sum(phi) − (all-on − all-off)\| = **1.42e-14** |
| cut-off 10% recompute equals model `uni` | 317/317 |
| Sobol `to_kw` rebuild gate | 20/20 PASS, D = 42 inputs |

## 4. Corrected ensembles (server-only)

Filter chain (unchanged screens and ±25% bands):

```
all draws 20,480  ->  local_demand < 0.90  19,710  ->  + frozen pre_share/post_share/R2zk  1,043
                  ->  + three CFPS moments     317  (filter B)  ->  + frozen CIEFR ratio 2.5-6.0   97  (filter A)
```

**Corrected A: n = 97.  Corrected B: n = 317.**

| level (median) | A (97) | B (317) |
|---|---|---|
| T (equal-ability ratio) | 1.6819 (p10–p90 1.398–2.088) | 1.6985 (1.376–2.156) |
| S (equal-score ratio) | 1.0502 (0.863–1.218) | 1.0524 (0.871–1.209) |
| S* (joint ratio) | 1.3553 (1.209–1.550) | 1.3584 (1.208–1.571) |
| able poorer-40 reach selective | 57.38% (48.99–67.24) | 56.75% (46.57–66.02) |
| able richer-40 reach selective | 83.92% (77.03–89.67) | 82.99% (75.50–89.19) |
| poorest decile | 45.15% | 43.88% |
| richest decile | 91.34% | 90.37% |
| pre-gate participation (post-ban) | 23.95% | 24.12% |
| post-gate participation | 34.25% | 33.92% |

## 5. Trey's two checks

### (i) PRE_SLOPE distribution against the new 1.00 ceiling (old cap 0.30)

| | A (97) | B (317) |
|---|---|---|
| median | 0.3128 | 0.3103 |
| p90 | 0.3965 | 0.3987 |
| max | **0.4743** | **0.4743** |
| settings above the old 0.30 cap | **57 (58.8%)** | **171 (53.9%)** |
| settings ≥ 0.95 (near new ceiling) | **0** | **0** |

Reading: raising the ceiling to 1.00 is **non-binding in the retained ensembles** — the participation-gradient
band caps the retained slope at 0.474. About 54–59% of retained settings now sit above the old 0.30 cap, so
the correction does change the ensemble, but there is **no retained mass near the upper bound**. The old cap
was binding; the new one is not.

### (ii) Median simulated no-ban top-40 minus bottom-40 gap vs 0.265416 (old 0.228)

| | median | p10–p90 | vs 0.265416 |
|---|---|---|---|
| A (97) | **0.27106** | 0.2182–0.3119 | +0.00565 |
| B (317) | **0.26469** | 0.2145–0.3166 | −0.00073 |
| old experimental ensemble | 0.228 | — | −0.037 |

Caveat stated up front: filter B includes the ±25% band around 0.265416, so B's proximity is **partly by
construction**; the informative results are (a) the widened slope range can reach the moment at all (the old
range could not reach 0.30, let alone generate a gap near 0.265), (b) filter A — which also has to satisfy the
frozen CIEFR ratio — lands at +0.0056, and (c) the old ensemble sat at 0.228, i.e. **0.037 below** the moment.
These are descriptive proxies: Yang's moment is an absolute top-two-minus-bottom-two difference over five
equal-width national income bins, ages 12–18, while the model measure is wealth-ranked any-stage participation.
The ±25% bands are not confidence intervals.

### Exact home / teachers / routes / tutoring ranking (mean Shapley contribution to the admission gap, pp)

| mechanism | corrected A | corrected B | rank |
|---|---|---|---|
| home | **+14.726** | **+14.705** | 1 |
| neighbourhood junior teachers | +4.422 | +4.789 | 2 |
| alternative routes (art/HK) | +2.642 | +2.558 | 3 |
| tutoring (pre+post) | +2.318 | +2.415 | 4 |
| kindergarten | +0.693 | +0.615 | 5 |
| weekday boarding | −0.729 | −0.702 | 6 (negative) |

The ordering is identical in A and B (home > teachers > routes > tutoring > kindergarten > negative boarding)
and matches the earlier runs; the corrected correction changes magnitudes, not the ranking.

## 6. Old vs corrected (this corrected run supersedes the earlier experimental results)

| | old A (n=206, slope ≤0.30) | corrected A (n=97) | old B (n=660) | corrected B (n=317) |
|---|---|---|---|---|
| T | 1.671 | 1.682 | 1.715 | 1.699 |
| S | 1.043 | 1.050 | 1.046 | 1.052 |
| S* | 1.324 | 1.355 | 1.357 | 1.358 |
| poorer-40 / richer-40 reach | 57.2 / 82.6% | 57.4 / 83.9% | 56.5 / 82.4% | 56.7 / 83.0% |
| no-ban top40−bottom40 gap (median) | 0.228 | **0.2711** | 0.228 | **0.2647** |
| slope max | 0.30 (cap) | **0.4743** | 0.30 (cap) | **0.4743** |
| Shapley home / teachers / routes / tutoring (mean pp) | 13.44 / 4.72 / 2.47 / 2.20 | 14.73 / 4.42 / 2.64 / 2.32 | — | 14.71 / 4.79 / 2.56 / 2.42 |

**A and B agree** on every headline: slope median 0.3128 vs 0.3103, p90 0.3965 vs 0.3987, identical max
0.4743, gap medians 0.2711 vs 0.2647, T 1.682 vs 1.699, and the same Shapley ordering with contributions
within 0.37 pp of each other. The ensembles differ in size, not in story.

## 7. Selective cut-off and paired arms (corrected B, n=317, medians)

| cut-off | poorer-40 | richer-40 | gap | T |
|---|---|---|---|---|
| top 5% | 27.97% | 56.73% | +28.75 pp | 2.124 |
| top 10% | 56.75% | 82.99% | +26.24 pp | 1.699 |
| top 15% | 76.33% | 93.48% | +17.15 pp | 1.456 |
| top 20% | 87.74% | 97.53% | +9.79 pp | 1.291 |

Paired arms, median change vs the same setting's base: `nohome` ΔT −0.4358 (gap −13.6 pp); `nozone`
−0.1499 (−4.3 pp); `nopost` −0.1459 (−3.2 pp); `routesoff` −0.1160 (−2.4 pp); `notut` −0.0708 (−2.1 pp);
`nopre` −0.0393 (−1.1 pp); `nokg` −0.0181; `ban_obs` (BAN_RED = 0.447) −0.0017 (−0.2 pp); `noban`
(BAN_RED = 0) −0.0159 (−0.4 pp); `omega308` −0.0154; `omega1` −0.0365; `omega0` exactly 0 (pair check).
Corrected A is a subset and gives the same signs and ordering. The `omega` arms remain a borrowed-assumption
sensitivity (exam share = 1/(1+omega)), not Yang's two-outcome structure; no causal reading.

## 8. Social-capital scenarios on the corrected ensembles (Codex model, hypothetical coefficients)

`social_parallel.py A/B`, per-draw identity assertion (frozen `gz_v5` vs `social_model` with zero coefficients)
enforced inside every draw: **97/97 and 317/317 passed** (no assertion failures).

| arm (access .5 / quality .5 / boarding-time .25, SOC_CORR .5) | A: ΔT | A: Δgap | B: ΔT | B: Δgap | mid-wealth high−low network pre-uptake |
|---|---|---|---|---|---|
| access | +0.0118 | +0.38 pp | +0.0119 | +0.33 pp | +15.7 / +16.8 pp |
| quality | +0.0260 | +0.57 pp | +0.0247 | +0.54 pp | ~0 |
| boarding-time | −0.0016 | −0.07 pp | −0.0014 | 0.00 pp | ~0 |
| combined | +0.0355 | +0.78 pp | +0.0380 | +0.90 pp | +15.7 / +16.8 pp |

Same caveats as the earlier review: coefficients are scenario assumptions; the within-wealth contrast is
descriptive; independent network variation redistributes participation within wealth, aggregate effects
require network-wealth correlation, and access substitutes for BAN_GRAD. No Shapley is claimed for these arms.

## 9. Experimental Sobol (42 inputs, declared N_BASE = 512, 22,528 runs, 89 s)

Total-effect top 8: **S** — DECAY 0.256, DYN_COMP 0.182, NOISE 0.130, TAL_WEALTH 0.119, HOME 0.114,
TEACH_ZONE 0.104, HOME_FADE_RATIO 0.070, TEACH_SD 0.057. **S\*** — HOME 0.486, NOISE 0.158, TEACH_SD 0.156,
DYN_COMP 0.094, HOME_FADE_RATIO 0.092, DECAY 0.091, TAL_WEALTH 0.070, TEACH_ZONE 0.064. **T** — HOME 0.634,
DECAY 0.136, TEACH_ZONE 0.098, DYN_COMP 0.087, HOME_FADE_RATIO 0.035, TEACH_SD 0.027, PRE_EFF 0.019,
NONHUKOU 0.017. (5–95% bootstrap intervals in `results/cfps_sobol_summary.json`; N=512 is the declared
reduced design, and the frozen N=4,096 design remains reproducible.)

## 10. Environment, wall times, exclusions

- Server: AutoDL west box (`connect.weste.seetacloud.com:36926`), 208 vCPU host, **22-core cgroup quota**,
  1,007 GB RAM, 50 GB scratch; Python 3.10.8, NumPy 1.24.3 (venv), pandas not needed; single-thread BLAS.
- Wall: full sweep 159 s (40,960 model runs); battery + summarize 97 s (317 x 76 runs); social A 2.9 s,
  social B 8.3 s; Sobol 89 s run + analyze; checkpoint gate 1.6 s; audits 6 s.
- Exclusions: no draws dropped; checkpoint rows are not used in the final merged dataset (server-only rows);
  no CFPS microdata accessed; no paper/ZIP edits.
- Server: shut down after publication; status confirmed on the Bridge.

## 11. Reproduction (new box; keep paths)

```
/root/work/atlas-social/            # research tree at d0b1cb0 (633 files blob-verified)
/root/work/slope_recheck/            # checkpoint extracted (scripts + results)
/root/work/venv/bin/python           # numpy 1.24.3
cd /root/work/slope_recheck/scripts
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python gate_baseline.py 22
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python cfps_sweep.py 0 20480 22
python cfps_accept.py
python battery_parallel.py 22 /root/work/slope_recheck/results/cfps_results_0_20480.csv
python summarize.py
python social_parallel.py A 22 && python social_parallel.py B 22
python cfps_sobol.py check && python cfps_sobol.py run 512 22 && python cfps_sobol.py analyze 512
```
