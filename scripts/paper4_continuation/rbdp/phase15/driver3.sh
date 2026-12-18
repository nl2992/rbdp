#!/bin/bash
# Phase 15 driver, laptop share when the B = 8 / 12 cells run on Colab (colab/phase15_colab.ipynb):
# the B <= 6 cells of the frozen grid, the T = 64 budget curve first, then T = 128, then the rest.
# Start detached:  nohup bash scripts/paper4_continuation/rbdp/phase15/driver3.sh > /dev/null 2>&1 &
cd "$(dirname "$0")/../../../.." || exit 1
PY=${PY:-python}
S=scripts/paper4_continuation/rbdp/phase15
R=docs/paper4_continuation/rbdp/results/phase15
log() { echo "$(date '+%m-%d %H:%M:%S') $*" >> $R/driver.log; }
run() {  # cells workers hours
  w=$2
  while [ "$w" -ge 1 ]; do
    log "batch $1 workers $w"
    $PY -u $S/scaling.py --cells=$1 --workers=$w --hours=$3 >> $R/driver.out 2>&1 && return
    w=$(( w / 2 ))
  done
  log "batch $1 failed at 1 worker"
}
log "driver3 start (laptop: B <= 6)"
run 64:2:0.1,64:4:0.1 5 6
run 64:6:0.1 3 6
run 128:2:0.1,128:4:0.1 5 12
run 128:6:0.1 3 12
run 32:2:0.1,32:4:0.1,256:2:0.1,256:4:0.1 5 24
run 32:6:0.1,256:6:0.1 3 48
log "driver3: all batches attempted"
