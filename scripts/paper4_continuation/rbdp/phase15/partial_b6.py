"""Partial report of the Phase 15 real-data grid: B <= 6 only, on the datasets complete in all those cells.

Not the frozen primary analysis (B <= 8), which analyze.py runs once the B = 8 cells exist. Adds per-cell
dataset-clustered intervals, resampled as in analyze.py (datasets drawn once per draw, shared by all cells).
Writes results/phase15/partial_b6.json and prints it.
"""
from __future__ import annotations

import json

import numpy as np

import analyze as A

GRID = [c for c in A.GRID if c[1] <= 6]
ids = A.complete(sorted({i for i, _, _ in A.D}), GRID)


def cells(sel):
    rng = np.random.default_rng(A.SEED)
    idx = rng.integers(0, len(sel), (A.N_BOOT, len(sel)))
    out = {}
    for T, B in GRID:
        a = np.array([A.D[(i, T, B)][:2] for i in sel])  # (comparator, RB-DP) summed window costs
        cb, cp = a[idx].sum(1).T
        rel = (a[:, 0].sum() - a[:, 1].sum()) / a[:, 0].sum()
        out[f"T{T}_B{B}"] = {"rel": float(rel), "ci": np.percentile((cb - cp) / cb, [2.5, 97.5]).tolist()}
    return out


dep = {i: abs(1 - A.par[i]["t01"] - A.par[i]["t10"]) for i in ids}
cuts = np.quantile(list(dep.values()), [1 / 3, 2 / 3])
tercile = {i: int(np.searchsorted(cuts, dep[i], side="right")) for i in ids}
strata = {name: [i for i in ids if tercile[i] == k] for k, name in enumerate(["weak", "medium", "strong"])}
out = {"alpha": A.ALPHA, "n_boot": A.N_BOOT, "seed": A.SEED, "n_datasets": len(ids), "inventory": ids,
       "dependence_cuts": cuts.tolist(), "all": cells(ids),
       "strata": {k: {"n_datasets": len(v), "cells": cells(v)} for k, v in strata.items()}}
# the frozen analysis's two primary estimands (average slope per doubling of B and of T), on this sub-grid
est = A.analyse(ids, GRID)["estimands"]
out["slopes"] = {k: est[k] for k in ("budget_slope_per_doubling", "horizon_slope_per_doubling")}
json.dump(out, open(A.RES / "partial_b6.json", "w"), indent=1)
for k, v in out["slopes"].items():
    print(k, round(100 * v["est"], 3), [round(100 * x, 3) for x in v["ci"]], v["p"])

for name, block in [("all", out["all"])] + [(k, v["cells"]) for k, v in out["strata"].items()]:
    print(name)
    for k, v in block.items():
        print(f"  {k:8s} {100 * v['rel']:+.2f}  [{100 * v['ci'][0]:+.2f}, {100 * v['ci'][1]:+.2f}]")
print(out["n_datasets"], [v["n_datasets"] for v in out["strata"].values()])
