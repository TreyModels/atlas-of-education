#!/bin/sh
# v2 robustness battery: the frozen guangzhou-final scripts (verbatim copies) on the v2 ensemble, then Sobol x3.
# Usage: sh run_battery.sh PYTHON WORKERS     (run from this folder, after the v2 sweep has finished)
set -e
P=$1; W=$2
export OPENBLAS_NUM_THREADS=1
$P sobol_v2.py check
for s in final_arms final_appendix_b final_cutoff final_ceiling final_noroutes final_shapley final_stages final_campus; do
  echo "== $s $(date -u +%H:%M:%S)"; $P $s.py $W
done
$P priors_v2.py
echo "== final_repeats $(date -u +%H:%M:%S)"; $P final_repeats.py $W both
for d in v2 homehalf allhalf; do
  echo "== sobol $d $(date -u +%H:%M:%S)"; $P sobol_v2.py run $d 2048 $W && $P sobol_v2.py analyze $d 2048
done
echo BATTERY_DONE
