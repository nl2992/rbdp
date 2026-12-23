#!/bin/bash
# Phase 15 driver: run the real-data scaling grid cheapest first, unattended and resumable.
# Worker counts follow peak memory per worker (16 GB machine): B <= 4 small; B = 6 about 3.5 GB (T = 256: 3.2 GB);
# B = 8 up to 9 GB; B >= 12 measured by the pilot. Each batch retries once if the pool dies.
# Start detached:  nohup bash scripts/paper4_continuation/rbdp/phase15/driver.sh > /dev/null 2>&1 &
cd "$(dirname "$0")/../../../.." || exit 1
PY=${PY:-python}
S=scripts/paper4_continuation/rbdp/phase15
R=docs/paper4_continuation/rbdp/results/phase15
log() { echo "$(date '+%m-%d %H:%M:%S') $*" >> $R/driver.log; }
run() {  # cells workers hours [extra args]
  for attempt in 1 2; do
    log "batch $1 workers $2 attempt $attempt"
    $PY -u $S/scaling.py --cells=$1 --workers=$2 --hours=$3 "${@:4}" >> $R/driver.out 2>&1 && break
  done
}
log "start"
# reproduction check: Stage 4 cell (64, 6) re-run on two datasets in this environment, separate file
run 64:6:0.1 2 1 --reuse_stage4=0 --out=$R/repro.jsonl "--ids=screen100/FOREX_audchf-hour-Close;atlas_v2/elec2"
run 32:2:0.1,32:4:0.1,64:2:0.1,64:4:0.1,128:2:0.1,128:4:0.1,256:2:0.1,256:4:0.1 5 24
run 32:6:0.1,32:8:0.1,64:6:0.1,128:6:0.1,256:6:0.1 3 24
run 64:8:0.1,128:8:0.1,256:8:0.1 1 72
run 32:12:0.1,64:12:0.1,128:12:0.1,256:12:0.1 1 168
run 32:16:0.1,64:16:0.1,128:16:0.1,256:16:0.1 1 336
log "all batches attempted"
