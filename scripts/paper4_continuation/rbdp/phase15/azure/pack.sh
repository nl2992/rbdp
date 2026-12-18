#!/bin/bash
# Build the bundle to copy to the Azure VM: committed code at HEAD, the promotion datasets (symlinks resolved),
# and the run script. Usage (from the repository root):  bash scripts/paper4_continuation/rbdp/phase15/azure/pack.sh OUT_DIR
set -eu
OUT=${1:?output directory}
mkdir -p "$OUT/bundle/rbdp"
git archive HEAD | tar x -C "$OUT/bundle/rbdp"
mkdir -p "$OUT/bundle/rbdp/data/raw/real_chains/promotion"
cp -RL data/raw/real_chains/promotion/. "$OUT/bundle/rbdp/data/raw/real_chains/promotion/"
cp scripts/paper4_continuation/rbdp/phase15/azure/run_azure.sh "$OUT/bundle/"
tar czf "$OUT/phase15_bundle.tgz" -C "$OUT" bundle
rm -rf "$OUT/bundle"
ls -lh "$OUT/phase15_bundle.tgz"
