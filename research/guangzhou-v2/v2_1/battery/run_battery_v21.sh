#!/bin/bash
# v2.1 battery: frozen battery scripts (verbatim copies) through the v2.1 shim, one stream per tutoring-effect variant.
# Usage: ./run_battery_v21.sh PYTHON WORKERS TECH   (TECH = Y or O); logs in results_TECH/battery.log
P=$1; W=$2; export V21_TECH=$3 V21_GPU=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$(dirname "$0")"; mkdir -p results_$3; L=results_$3/battery.log
for s in final_cutoff final_appendix_b final_noroutes final_ceiling paperc_takeup final_arms final_stages breakeven_v2 final_shapley final_campus; do
  echo "== $s $(date -u +%H:%M:%S)" >> $L; $P $s.py $W >> $L 2>&1; echo "   exit $? $(date -u +%H:%M:%S)" >> $L
done
echo "== final_repeats $(date -u +%H:%M:%S)" >> $L; $P final_repeats.py $W both >> $L 2>&1; echo "   exit $?" >> $L
echo "== sobol v2 512 $(date -u +%H:%M:%S)" >> $L; $P sobol_v2.py run v2 512 $W >> $L 2>&1 && $P sobol_v2.py analyze v2 512 >> $L 2>&1; echo "   exit $?" >> $L
echo "BATTERY_DONE $(date -u +%H:%M:%S)" >> $L
