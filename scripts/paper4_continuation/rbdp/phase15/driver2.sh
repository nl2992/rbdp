#!/bin/bash
# Phase 15 driver, laptop only (the cloud run was not available). Replaces driver.sh after its B <= 4 batch:
# B <= 8 on the full inventory (primary), then the B = 12 / 16 cells on the frozen 30-dataset subsample in the
# priority order of the design, one worker at a time (memory), each worker count halving on a pool failure.
# Start detached:  nohup bash scripts/paper4_continuation/rbdp/phase15/driver2.sh > /dev/null 2>&1 &
cd "$(dirname "$0")/../../../.." || exit 1
PY=${PY:-python}
S=scripts/paper4_continuation/rbdp/phase15
R=docs/paper4_continuation/rbdp/results/phase15
log() { echo "$(date '+%m-%d %H:%M:%S') $*" >> $R/driver.log; }
run() {  # cells workers hours [extra args]
  w=$2
  while [ "$w" -ge 1 ]; do
    log "batch $1 workers $w"
    $PY -u $S/scaling.py --cells=$1 --workers=$w --hours=$3 "${@:4}" >> $R/driver.out 2>&1 && return
    w=$(( w / 2 ))
  done
  log "batch $1 failed at 1 worker"
}
while pgrep -f "phase15/scaling.py" > /dev/null; do sleep 60; done
log "driver2 start"
IDS=$($PY -c "import json;print(';'.join(json.load(open('$R/config.json'))['large_B_subsample']['ids']))")
run 32:2:0.1,32:4:0.1,64:2:0.1,64:4:0.1,128:2:0.1,128:4:0.1,256:2:0.1,256:4:0.1 5 24
run 32:6:0.1,32:8:0.1,64:6:0.1,128:6:0.1,256:6:0.1 3 48
run 64:8:0.1,128:8:0.1,256:8:0.1 1 120
for cell in 64:12 128:12 64:16 32:12 128:16 256:12 32:16 256:16; do
  run $cell:0.1 1 168 "--ids=$IDS"
done
log "driver2: all batches attempted"
