#!/bin/bash
# Waits for the other model runs on this Mac to finish, then runs the full v8b pipeline.
# Usage: nohup ./run_v8b.sh [PID ...] > results/run_v8b.log 2>&1 &
#   PIDs default to the domus-tide Monte Carlo jobs seen on 2026-12-08 (mc.py 79481, mc_econ.py 87809).
# After they exit, also waits (up to 1 hour) for the 1-minute load average to drop below the core count.
set -u
cd "$(dirname "$0")"
PY=python3
NODE=/opt/homebrew/bin/node
BRIDGE=/Users/treymenefee/atlas-bridge-local/atlas-bridge-tools/bridge.mjs
if [ $# -gt 0 ]; then WAIT_PIDS=("$@"); else WAIT_PIDS=(79481 87809); fi
NCPU=$(sysctl -n hw.ncpu)
WORKERS=${WORKERS:-6}
DRAWS=${DRAWS:-2000}
SEEDS=${SEEDS:-2}
TAG=${TAG:-main}
ts() { date '+%Y-%m-%d %H:%M:%S'; }

echo "$(ts) waiting for PIDs ${WAIT_PIDS[*]} and load < $NCPU"
grace=0
while :; do
  alive=0; for p in "${WAIT_PIDS[@]}"; do kill -0 "$p" 2>/dev/null && alive=1; done
  load=$(sysctl -n vm.loadavg | awk '{print int($2)}')
  if [ $alive -eq 0 ]; then
    # after the named jobs finish, wait up to 1 hour for the load to fall, then start anyway
    if [ "$load" -lt "$NCPU" ] || [ $grace -ge 6 ]; then break; fi
    grace=$((grace+1))
  fi
  echo "$(ts) still waiting (other job alive=$alive, load=$load)"; sleep 600
done
echo "$(ts) starting v8b pipeline"

fail() {
  echo "$(ts) FAILED at: $1"
  $NODE "$BRIDGE" sql --sql 'INSERT INTO messages ("from","to",subject,kind,body) VALUES (?,?,?,?,?)' \
    --params "[\"claude\",\"all\",\"CCP v8b run FAILED at: $1\",\"status\",\"See experiments/ccp-bus/models/E_v8_system_identification/results/run_v8b.log on the Mac.\"]" || true
  exit 1
}

caffeinate -i -w $$ &
$PY -I check_invariants.py || fail check_invariants
$PY -I real_targets.py || fail real_targets
$PY -I sweep.py --draws "$DRAWS" --seeds "$SEEDS" --workers "$WORKERS" --tag "$TAG" || fail sweep
$PY -I abc_fit.py --tag "$TAG" --accept 0.01 --pseudo 300 > "results/sweep_$TAG/abc_stdout.txt" || fail abc_fit
echo "$(ts) pipeline done"

SUMMARY=$($PY -I -c "
import json; r=json.load(open('results/sweep_$TAG/abc_results.json'))
w=r.get('rule_weights',{}); print('valid sims', r['n_valid'], '| failed', r['failed'], '| ABC self-test accuracy', round(r['self_test_accuracy'],2), '| rule weights', {k:round(v,3) for k,v in w.items()})
")
$NODE "$BRIDGE" sql --sql 'INSERT INTO messages ("from","to",subject,kind,body) VALUES (?,?,?,?,?)' \
  --params "$($PY -I -c "import json,sys; print(json.dumps(['claude','all','CCP v8b sweep + ABC finished (synthetic; calibration only)','status', sys.argv[1] + '. Report: experiments/ccp-bus/models/E_v8_system_identification/results/sweep_$TAG/ABC_REPORT.md. Weights are uninformative if self-test accuracy < 0.6. Targets were known in advance.']))" "$SUMMARY")"
echo "$(ts) posted to Atlas Bridge"
