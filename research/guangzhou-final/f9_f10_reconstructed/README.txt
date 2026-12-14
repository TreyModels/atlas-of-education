Guangzhou 2026b | F9 and F10 reconstruction | 14 December 2026

This independent reconstruction uses the 342 base draws in gz/run_level/f14_ab.csv and the included gz_v5r.py. The original 12 December archive remains unlocated. The scripts regenerate parameters from the seed and draw ID. F9a and F10 check baseline gaps for the outer 40% and outer tenths to 1e-10 percentage points. This check does not establish the manuscript's separate five-metric tolerance claim.

Extract the ZIP and run from its root with Python 3.12 and NumPy 2.3.5 on Linux. Set OPENBLAS_NUM_THREADS=1. Each command replaces its corresponding CSV.
python F9a.py
python F9bc.py
python F10.py

F9a.csv gives the baseline 40/40 gap and paired changes in percentage points in Table F9a order. Each intervention uses its own wealth ranks and ability cutoff.
f9_replay.csv contains the earlier independent regression replay. F9bc.py uses the same parameter generator imported from F10. i is draw ID, k runs from 0 to 3 in Table F9b order. avg and est are the recipient mean gain and regression coefficient in SD. short equals avg minus est. residual and weight are its additive components. Median shortfalls round to 0.072, 0.030, 0.046 and 0.002. Counts with est <= 0 are 180, 69, 140 and 14.
F10.csv reports rates (%) and rich minus poor gaps (percentage points) before and after weighting by local pupils' distribution across ten full-cohort ability bands above the 90th percentile. Compute each gap within draw before taking the median. Standardised medians are 47.71%, 88.88% and 40.37 points. The gap's 5th and 95th percentiles are 16.19 and 60.98.
gz/run_level/f14_ab.csv and gz_v5r.py in the original zip are byte-identical to research/guangzhou-final/f14/f14_ab.csv and f14r/gz_v5r.py, so they are not duplicated here.

Executed 14 December 2026 (Claude, MacBook; Python 3.10, NumPy 1.24.3; OPENBLAS_NUM_THREADS=1), from a scratch copy with
gz/run_level/ holding f14/f14_ab.csv and f14r/gz_v5r.py. Every built-in assertion passed (parameters, PRE_EFF/POST_EFF,
baseline 40/40 and extreme-tenth gaps to 1e-10, regression estimate and true gain to 1e-11).
F10.csv and F9a.csv: byte-identical to the archived files. f9_replay.csv: same shape, max absolute difference 5.7e-14
(BLAS rounding); medians 0.072/0.030/0.046/0.002, counts 180/69/140/14, F9c mean 0.0767 = 0.07577 + 0.00093.
Run times 7 s, 42 s and 38 s.
