"""Phase 15 analysis (frozen with config.json before the results were seen).

Primary quantity per cell (T, B) at alpha: the held-out relative cost reduction of RB-DP against the best fit-selected
safe comparator, rel = sum(C_best - C_RBDP) / sum(C_best) over all windows of the common dataset inventory (the same
quantity as the paper's 1.09% at T=128, B=6). Changes in advantage, each with a 10,000-draw dataset-clustered paired
bootstrap (datasets resampled once per draw and used for every cell, so contrasts are paired):
  * budget contrast at each T: rel(T, B_max) - rel(T, B_min);
  * horizon contrast at each B: rel(T_max, B) - rel(T_min, B);
  * budget slope: OLS slope of rel on log2(B), averaged over T; horizon slope: OLS slope of rel on log2(T), averaged
    over B (the two primary estimands);
the same per tercile of fitted dependence |1 - t01 - t10| (lag-1 autocorrelation of the hidden chain). Secondary:
extra savings over never promoting relative to the comparator's, (C0 - C_RBDP) / (C0 - C_best) - 1.
Cells come from phase15/scaling.jsonl and, where the protocol is identical, phase13/stage4.jsonl (same code path).
Writes results/phase15/summary.json and summary.md.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "phase13"))
from paper_numbers import GROUPS, pick  # noqa: E402
import stage4 as S4  # noqa: E402

RES = S4.R.RES.parent / "phase15"
CFG = json.load(open(RES / "config.json"))
ALPHA, N_BOOT, SEED = CFG["alpha"], CFG["n_boot"], CFG["seed"]
GRID = [tuple(c) for c in CFG["grid"]]  # (T, B)

rows = {}
for f in (RES / "scaling.jsonl", S4.R.RES / "stage4.jsonl"):
    if f.exists():
        for line in open(f):
            r = json.loads(line)
            if r.get("status") == "replayed" and r["alpha"] == ALPHA and (r["T"], r["B"]) in GRID:
                rows.setdefault((r["id"], r["T"], r["B"]), r)  # phase15 first
ids = sorted({i for i, _, _ in rows})
inv = [i for i in ids if all((i, T, B) in rows for T, B in GRID)]
par = {r["id"]: r["solver_params"] for r in S4.p11.census_ok()}
dep = {i: abs(1 - par[i]["t01"] - par[i]["t10"]) for i in inv}
cuts = np.quantile([dep[i] for i in inv], [1 / 3, 2 / 3]) if inv else [0, 0]
stratum = {i: int(np.searchsorted(cuts, dep[i], side="right")) for i in inv}

# per dataset and cell: sums over windows of best-comparator cost, RB-DP cost, never cost
D = {}
for i in inv:
    for T, B in GRID:
        r = rows[(i, T, B)]
        nm = pick(r["exact"], GROUPS["ALL"], ALPHA)
        cb, cp, cn = (float(np.sum(r["cost"][k])) for k in (nm, "P7", "never"))
        D[(i, T, B)] = (cb, cp, cn)

Ts, Bs = sorted({T for T, _ in GRID}), sorted({B for _, B in GRID})


def cell_stats(sel):
    """rel and extra-savings per cell for a list of dataset ids (with repetition)."""
    out = {}
    for T, B in GRID:
        a = np.array([D[(i, T, B)] for i in sel])
        cb, cp, cn = a.sum(0)
        out[(T, B)] = ((cb - cp) / cb, (cn - cp) / (cn - cb) - 1 if cn > cb else np.nan)
    return out


def slope(xs, ys):
    xs, ys = np.log2(np.array(xs, float)), np.array(ys, float)
    return float(np.polyfit(xs, ys, 1)[0]) if len(xs) > 1 else np.nan


def estimands(cs):
    e = {}
    for T in Ts:
        bb = [B for B in Bs if (T, B) in cs]
        if len(bb) > 1:
            e[f"budget_contrast_T{T}"] = cs[(T, bb[-1])][0] - cs[(T, bb[0])][0]
    for B in Bs:
        tt = [T for T in Ts if (T, B) in cs]
        if len(tt) > 1:
            e[f"horizon_contrast_B{B}"] = cs[(tt[-1], B)][0] - cs[(tt[0], B)][0]
    bs = [slope([B for B in Bs if (T, B) in cs], [cs[(T, B)][0] for B in Bs if (T, B) in cs]) for T in Ts]
    ts = [slope([T for T in Ts if (T, B) in cs], [cs[(T, B)][0] for T in Ts if (T, B) in cs]) for B in Bs]
    e["budget_slope_per_doubling"] = float(np.nanmean(bs))
    e["horizon_slope_per_doubling"] = float(np.nanmean(ts))
    return e


def analyse(sel):
    rng = np.random.default_rng(SEED)
    cs = cell_stats(sel)
    est = estimands(cs)
    boots = defaultdict(list)
    sel = np.array(sel)
    for _ in range(N_BOOT):
        b = estimands(cell_stats(list(sel[rng.integers(0, len(sel), len(sel))])))
        for k, v in b.items():
            boots[k].append(v)
    res = {"n_datasets": len(sel),
           "cells": {f"T{T}_B{B}": {"rel": float(cs[(T, B)][0]), "extra_savings": float(cs[(T, B)][1])} for T, B in GRID},
           "estimands": {}}
    for k, v in est.items():
        bv = np.array(boots[k])
        p = float(max(1 / N_BOOT, min(1.0, 2 * min((bv <= 0).mean(), (bv >= 0).mean()))))
        res["estimands"][k] = {"est": float(v), "ci": list(map(float, np.percentile(bv, [2.5, 97.5]))), "p": p}
    return res


if __name__ == "__main__":
    out = {"alpha": ALPHA, "grid": GRID, "inventory": inv, "dependence_cuts": list(map(float, cuts)),
           "all": analyse(inv),
           "strata": {f"dependence_tercile_{s}": analyse([i for i in inv if stratum[i] == s]) for s in range(3)}}
    json.dump(out, open(RES / "summary.json", "w"), indent=1)
    L = [f"# Phase 15 scaling factorial (alpha = {ALPHA}); common inventory {len(inv)} datasets", ""]
    for name, blk in [("all", out["all"])] + list(out["strata"].items()):
        L += [f"## {name} ({blk['n_datasets']} datasets)", "", "| T \\ B | " + " | ".join(map(str, Bs)) + " |",
              "|---|" + "---|" * len(Bs)]
        for T in Ts:
            L.append(f"| {T} | " + " | ".join(f"{100 * blk['cells'][f'T{T}_B{B}']['rel']:+.2f}%" if (T, B) in GRID else "" for B in Bs) + " |")
        L += ["", "| estimand | estimate | 95% CI | p |", "|---|---|---|---|"]
        for k, v in blk["estimands"].items():
            L.append(f"| {k} | {100 * v['est']:+.3f} pp | [{100 * v['ci'][0]:+.3f}, {100 * v['ci'][1]:+.3f}] | {v['p']:.4f} |")
        L.append("")
    (RES / "summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
