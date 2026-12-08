# Revision 2.5: income recalibration and kindergarten head start

Built 4 Dec 2026 on branch `claude/guangzhou-2.4-spec-switches`. Switches live in `../guangzhou-revision-1.6-home-input/gz_v5.py`
(off by default; none draws random numbers; Revision 2.4 reproduces exactly: `test_rev25_switches.py` and
`../guangzhou-revision-2.4/full/test_defaults_reproduce.py 400` both PASS).

## What changed
| Code name | Plain meaning | Model value / range | Source (locator) | Status |
|---|---|---|---|---|
| `INC_SIGMA` | spread of log household income (was a hard-coded 0.7) | default 0.7 (2.4); 2.5 arm draws U(0.48, 0.58) | `research/guangzhou-income/MODEL_CHECK.md`; official Gini ~0.29 (survey lower bound, 0.30-0.33 plausible) -> lognormal sigma ~0.53 | Literature (official statistics) + derivation |
| `MED_INCOME` | median household income | default 200,000 (2.4); 2.5 arm 163,000 | same file; per-capita disposable income and household size 2.22 (7th census) | Literature + derivation |
| `KG_SHARE` | share buying a premium kindergarten | 0.0874 | Guangzhou Education Bureau 2025: non-inclusive kindergartens hold 8.74% of children (from a user-supplied report; **verify against the Bureau before citing**) | Rule / to verify |
| `KG_EFF` | early advantage still present at 15 for premium-kindergarten pupils, SD of skill | default 0; 2.5 arm draws U(0, 0.10) | 0 = no lasting effect (Shanghai/Guizhou 2025, n=697, null by Grade 2); 0.05 = assumed age-12/18 ceiling; up to 0.10 lets early advantage lock in. All **unverified secondary-report figures** | Open guess |
| `KG_ACC_SHARE` | bottom-wealth share without a quality preschool | default 0; 2.5 arm 0.10 | none | Open guess |
| `KG_ACC_GAP` | SD of skill at 15 those families lose | default 0; 2.5 arm draws U(0, 0.05) | Wang et al. 2024 (quality premium concentrated among disadvantaged children; **verify**) | Open guess |

`KG_EFF` and `KG_ACC_GAP` enter the head start, so they fade at `DECAY` in senior 1 and feed `DYN_COMP` through skill at 15.
Purchase is deterministic by wealth rank (top `KG_SHARE`; bottom `KG_ACC_SHARE`), so paired arms stay paired.
Not modelled: foreign-teacher English specifically (no long-run evidence; the model has no separate English component).
Attendance vs none (+0.47 SD in rural samples) is not modelled: preschool attendance is near universal in Guangzhou.

## Arms (all on the original 20,480 cohort seeds; stream 27 is new, streams 24-26 unused)
`baseline` (2.3/2.4 inputs) · `income` · `kg` · `kg_poor` · `rev25` = income + kg + kg_poor.
Acceptance is recomputed per arm, so income recalibration can change which settings fit.

## Run order (run only; do not edit code)
```bash
python3 test_rev25_switches.py 400
python3 ../guangzhou-revision-2.4/full/test_defaults_reproduce.py 400
python3 rev25_sweep.py 0 5120 $W; python3 rev25_sweep.py 5120 10240 $W; python3 rev25_sweep.py 10240 15360 $W; python3 rev25_sweep.py 15360 20480 $W
python3 merge_rev25.py                     # must print: merged 20480 draws, no errors
python3 summarize_rev25.py                 # writes summary_rev25.json
python3 sorting_losses_rev25.py            # writes sorting_losses_rev25.csv and _summary.json
```
Timing on 2 CPUs: 600 draws in 73 s, so the full sweep is about 40 minutes there and well under 10 on 12 CPUs.

These are sensitivities of a stylised model with guessed ranges. Nothing here is a fact about Guangzhou.
