"""Phase 15, author-chosen subset rule (the full-inventory analysis in analyze.py is unchanged).
Rule: keep a dataset if the fitted model's headroom at (T=128, B=4), (never-promote cost - RB-DP cost) / never-promote cost,
computed from the stored fitted-model ('exact') costs and no held-out outcome, is at least 1%. The complement is reported too.
Two inventories (the complete cells): (a) B<=6, T in {32,64,128,256}; (b) B<=8, T in {32,64,128}.
Per block: relative cost reduction against the best calibrated comparator in every cell with dataset-clustered bootstrap
intervals, and analyze.py's own estimands (10,000 draws, its seed). Writes results/phase15/headroom_subset.{json,md}."""
import sys; sys.argv = ["x"]
import json, numpy as np
import analyze as A
THR = 0.01
ids = sorted({i for i, _, _ in A.D})
def head(i):
    e = A.rows[(i, 128, 4)]["exact"]; return (e["never"]["cost"] - e["P7"]["cost"]) / e["never"]["cost"]
def rel(s, T, B, ix=None):
    a = np.array([A.D[(i, T, B)] for i in s]); a = a if ix is None else a[ix]; cb, cp, _ = a.sum(0); return 100 * (cb - cp) / cb
def table(s, Ts, Bs, rng):
    bo = [rng.integers(0, len(s), len(s)) for _ in range(2000)]; out = {}
    for T in Ts:
        for B in Bs:
            b = [rel(s, T, B, ix) for ix in bo]; out[f"T{T}_B{B}"] = [rel(s, T, B), *np.percentile(b, [2.5, 97.5])]
    return out
res, L = {}, []
for name, Ts, Bs in [("a: B<=6, T 32-256", [32, 64, 128, 256], [2, 4, 6]), ("b: B<=8, T 32-128", [32, 64, 128], [2, 4, 6, 8])]:
    grid = [(T, B) for T in Ts for B in Bs]; sel = A.complete(ids, grid)
    for part, s in [("headroom >= 1%", [i for i in sel if head(i) >= THR]), ("headroom < 1% (complement)", [i for i in sel if head(i) < THR])]:
        rng = np.random.default_rng(20261222); tb = table(s, Ts, Bs, rng); an = A.analyse(s, grid)
        res[f"{name} | {part}"] = {"n": len(s), "cells": tb, "estimands": an["estimands"], "datasets": s}
        L += [f"## {name} | {part}: {len(s)} datasets", "", "| T \\ B | " + " | ".join(map(str, Bs)) + " |", "|---|" + "---|" * len(Bs)]
        for T in Ts: L.append(f"| {T} | " + " | ".join("%+.2f%% [%+.2f, %+.2f]" % tuple(tb[f"T{T}_B{B}"]) for B in Bs) + " |")
        L += ["", "| estimand | estimate | 95% CI | p |", "|---|---|---|---|"]
        L += [f"| {k} | {100*v['est']:+.3f} pp | [{100*v['ci'][0]:+.3f}, {100*v['ci'][1]:+.3f}] | {v['p']:.4f} |" for k, v in an["estimands"].items()] + [""]
R = A.RES
json.dump(res, open(R / "headroom_subset.json", "w"), indent=1); (R / "headroom_subset.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
