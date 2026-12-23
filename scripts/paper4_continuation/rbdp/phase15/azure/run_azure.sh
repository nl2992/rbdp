#!/bin/bash
# Phase 15 on one Azure spot VM (E64s v5: 64 vCPU, 512 GiB, Ubuntu 24.04), budget-capped.
# Runs the real-data B = 12 / 16 cells in priority order until the wall-clock cap, then stops the machine.
# Usage on the VM, from the unpacked bundle:  nohup bash run_azure.sh 18 > run_azure.out 2>&1 &
#   (argument: compute hours; at about $0.85/h spot, 18 h plus setup stays under $20)
set -u
HOURS=${1:-18}
cd "$(dirname "$0")" || exit 1
B=$PWD/rbdp
END=$(( $(date +%s) + ${HOURS%.*} * 3600 ))
left() { echo $(( (END - $(date +%s)) / 3600 )); }

if [ ! -x venv/bin/python ]; then
  sudo apt-get update -qq && sudo apt-get install -y -qq python3-venv python3-pip > /dev/null
  python3 -m venv venv && venv/bin/pip install -q numpy scipy && (venv/bin/pip install -q -e "$B" --no-deps || true)
fi
PY=$PWD/venv/bin/python
export PYTHONPATH=$B/src
R=$B/docs/paper4_continuation/rbdp/results/phase15
S=$B/scripts/paper4_continuation/rbdp/phase15
log() { echo "$(date '+%m-%d %H:%M:%S') $*" | tee -a $R/azure.log; }

# Priority (frozen with the design): the budget contrast needs B = 12 at the paper's longer horizons first.
#  1. (T=64, B=12)  2. (T=128, B=12)  3. (T=64, B=16)  4. (T=32, B=12)  5. (T=128, B=16)  6. (T=256, B=12)
#  7. (T=32, B=16)  8. (T=256, B=16)
# Datasets: the seeded 30-dataset subsample frozen in config.json (large_B_subsample).
# Workers start at 30 (one per dataset, about 17 GB each) and halve if the pool dies (out of memory); resumable.
IDS=$($PY -c "import json;print(';'.join(json.load(open('$R/config.json'))['large_B_subsample']['ids']))")
W=30
for cell in 64:12 128:12 64:16 32:12 128:16 256:12 32:16 256:16; do
  while :; do
    h=$(left); [ "$h" -lt 1 ] && { log "budget reached"; break 2; }
    log "cell $cell workers $W hours $h"
    if $PY -u $S/scaling.py --cells=$cell:0.1 --workers=$W --hours=$h "--ids=$IDS" --out=$R/azure_scaling.jsonl >> $R/azure.out 2>&1; then break; fi
    W=$(( W / 2 )); [ "$W" -lt 1 ] && { log "cell $cell failed at 1 worker"; break; }
  done
done
log "done; packing results"
tar czf $HOME/phase15_azure_results.tgz -C $R azure_scaling.jsonl azure.log azure.out run.log
log "results in ~/phase15_azure_results.tgz; stopping (deallocate from the portal or rely on auto-shutdown)"
sudo shutdown -h +5
