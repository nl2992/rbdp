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
log "driver4 start (laptop: B <= 6, low memory: 16 GB Mac crashed twice at 5 workers)"




run 256:4:0.1 2 24
run 32:6:0.1 2 24
run 256:6:0.1 1 72
log "driver4: all batches attempted"
