"""Phase 15 synthetic arm: RB-DP against the best exactly calibrated stake-1 e-process gate over the full (B, T) grid.

Same cells and code as evidence_gap/stake1_sweep.py (symmetric anti-persistent chains eta in {2/3, 3/4, 9/10},
e = 1/10, alpha = 1/10, c = k = 0, d = 1; best gate over every query rule, threshold and mixing; RB-DP by the sparse
lattice-exact solver), on the frozen grid B in {2, 4, 6, 8, 12, 16} x T in {32, 64, 128, 256}. Cells already in
evidence_gap/stake1_sweep.jsonl are reused; the rest are solved here (resumable, one process per cell).
Output: docs/paper4_continuation/rbdp/results/phase15/stake1_scaling.jsonl.
Usage: python scripts/paper4_continuation/rbdp/phase15/synthetic.py [--workers=3]
"""
from __future__ import annotations

import json
import multiprocessing as mp
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "evidence_gap"))
import stake1_sweep as SW  # noqa: E402

OUT = SW.RES / "phase15/stake1_scaling.jsonl"
BS, TS = (2, 4, 6, 8, 12, 16), (32, 64, 128, 256)


def cell(task):
    name, B, T = task
    t0 = time.perf_counter()
    voi, voi_up, risk = SW.rbdp_voi(SW.ETAS[name], T, B)
    s, _ = SW.stake1_voi(SW.ETAS[name], T, B)
    return dict(eta=name, B=B, T=T, voi_rbdp=voi, voi_rbdp_upper=voi_up, voi_stake1=s, gap=voi - s,
                share_lost=(voi - s) / voi, risk_rbdp=risk, secs=time.perf_counter() - t0, source="phase15")


if __name__ == "__main__":
    w = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--workers=")), 3))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    have = {(r["eta"], r["B"], r["T"]) for r in map(json.loads, open(OUT))} if OUT.exists() else set()
    old = {(r["eta"], r["B"], r["T"]): r for r in map(json.loads, open(SW.RES / "evidence_gap/stake1_sweep.jsonl"))}
    with open(OUT, "a") as fh:
        for k, r in old.items():
            if k[1] in BS and k[2] in TS and k not in have:
                fh.write(json.dumps({**r, "source": "evidence_gap/stake1_sweep.jsonl"}) + "\n")
                have.add(k)
    # cheapest first, so a deadline leaves the expensive (B = 16, T = 256) cells for last
    tasks = sorted([(n, B, T) for n in SW.ETAS for B in BS for T in TS if (n, B, T) not in have], key=lambda x: x[1] * x[2])
    print(len(tasks), "cells to solve", flush=True)
    with mp.Pool(w) as pool, open(OUT, "a") as fh:
        for r in pool.imap_unordered(cell, tasks):
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            print(time.strftime("%H:%M:%S"), r["eta"], r["B"], r["T"], f"share={r['share_lost']:.3f}", f"{r['secs']:.0f}s", flush=True)
