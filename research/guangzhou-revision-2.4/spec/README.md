# Revision 2.4: spec runs

Built to Trey's Revision 2.4 spec (Atlas Bridge message d77ea0c6, 3 Dec 2026; Trey: "v3 is 2.4"). This replaces the two
mis-specified switches in `../full/` (`TUT_FLOOR` raised the weakest pupils' gain; `BOARD_TAL` acted in senior 1 for all boarders).
Those switches stay in `gz_v5.py`, off, and are not used here.

## New switches in `gz_v5.py` (off by default; no random numbers; Revision 2.3 reproduces exactly)
- `QF_CUT`, `QF_BASIS`: **quality floor** (Loyalka & Zakharov 2016). Post-gate term and holiday tutoring gives **zero** gain to
  pupils whose quality index is below `QF_CUT` (benefit removed; harm from negative `POST_EFF` is kept, so it never raises skill). Index = wealth rank (`'wealth'`, a spend/tier proxy) or talent rank (`'talent'`,
  low achievers). Never raises a gain. Pre-gate and full-time tutoring are unchanged. Range drawn: `QF_CUT ~ U(0, 0.4)`.
  Note: `qf_talent` changes little at low cuts, because most low-talent pupils are not on the academic track and so take no
  post-gate tutoring. Read it as informative mainly near the top of the range.
- `BOARD_LAG`: **boarding × ability, lagged** (Behaghel, de Chaisemartin & Gurgand 2017). Nothing in senior 1. Academic boarders
  gain `BOARD_LAG * max(0, 2*talent rank - 1) * (1 - wealth rank)` by the gaokao: able, less wealthy boarders gain most; weaker
  pupils lose nothing. Kept out of the no-tutoring gaokao scale so tutoring and route units are unchanged. Range: `U(0, 0.15)`.
- Labels: `DYN_COMP` = self-productivity; `COMP_INV` = dynamic complementarity (Heckman et al.).

Ranges are guesses. Draws use stream `SeedSequence([1122026, draw, 26])` in the order QF_CUT, BOARD_LAG; streams 24 (v24 arm)
and 25 (`COMP_INV`) are reused unchanged from `../full/common.py`.

## Arms
`baseline` (2.3) · `v24` (non-cognitive weight + post-gate tutoring may be harmful) · `qf_wealth` · `qf_talent` · `boardlag` ·
`compinv` · `spec_full` = v24 + qf_wealth + boardlag + compinv.

## Run order (run only; do not edit code)
```bash
python3 test_spec_switches.py 400          # must end PASS
python3 spec_sweep.py 0 5120 $W; python3 spec_sweep.py 5120 10240 $W; python3 spec_sweep.py 10240 15360 $W; python3 spec_sweep.py 15360 20480 $W
python3 merge_spec.py                      # must print: merged 20480 draws, no errors
python3 repeat_spec.py $W 5 40000
python3 repeat_spec.py $W 50 40000
python3 summarize_spec.py                  # writes summary_spec.json
```
Gate after summarize: `by_screen["0.9"].accepted.baseline` must be 708 (same as the 2.4 exploratory run).

These are sensitivities of a stylized model with guessed ranges. Acceptance by the three screening windows is not empirical
validation. Nothing here is calibrated to CFPS or CEPS, and nothing here should be quoted as a fact about Guangzhou.
