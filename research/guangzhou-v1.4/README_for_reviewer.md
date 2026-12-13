# Guangzhou model v1.4: review package (13 Dec 2026)

Trey would like a second opinion on whether **PLAN_v14.md** is the right experiment to run before it is built.

## Start here

1. `PLAN_v14.md`: the proposed experiment, revision 2 (after two Opus reviews, `REVIEW_v14_A_design.md` and `REVIEW_v14_B_implementation.md`). Not yet run.
2. `REVIEW_v13_opus_2026-12-13.md`: why the previous version (v1.3) is not being used.
3. `paper/Sorting_Machine_edited_voice_2026-12-12.md`: the paper the model serves. Read the Abstract, Sections 4 and 5, and Tables 5-10.

## Supporting files

- `cfps/cfps_calibration.json`: CFPS 2016/2020/2022 **aggregates only**: weighted means, SEs, income gaps, and cells of n ≥ 30. No microdata is included.
- `cfps/cfps_calibration.py`: the script that produced them, showing the variable definitions.
- `v12/TARGETS.md` and `v12/FINDINGS_2026-12-13.md`: v1.3 targets and earlier results.
- `v13/`: the v1.3 model build (`build_gz_v13.py`, `gz_v13.py`), driver (`run_v13.py`) and gate.
- `v13/v13_all.csv`: v1.3 output for all 20,480 parameter worlds. **Superseded, not for the paper.**

## Questions for you

- Is the scenario × effect-size design the right way to make the model an "executable literature review"? The scenarios are CFPS, CIEFR/literature and Yang (2026); the effect sizes run from 0 to 1.5 SD.
- Are the right real-world facts used as calibration inputs, and the right ones as socioeconomic tests?
- What would make this have to be redone later?

The model code imports helpers from other folders in the repo (`guangzhou-final`, `guangzhou-v2/v2_1`), which are not included here. The code is for reading, not for running standalone.
