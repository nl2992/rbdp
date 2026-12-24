"""Same-size uniform risk grid vs RB-DP on the 40 random cells of run_uniform_grid_random.py.

The uniform grid has M close to RB-DP's N = d * 2^B points, with M not a multiple of 2^B (a multiple would contain the dyadic
lattice and be exact by Corollary 2). RB-DP rows are reused from uniform_grid_baseline_random_v1.jsonl.
Run from the repo root:  .venv/bin/python scripts/paper4_continuation/rbdp/baselines/run_uniform_grid_samesize.py
"""
from __future__ import annotations
import json, time, sys
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from run_uniform_grid_random import cells, ROOT  # noqa: E402
from shiftlab.paper4.risk_budget_dp_fast import RBDPConfig, solve

OUT = ROOT / "docs/paper4_continuation/rbdp/results/uniform_grid_samesize_v1.jsonl"
SRC = ROOT / "docs/paper4_continuation/rbdp/results/uniform_grid_baseline_random_v1.jsonl"


def pick_K(cell, n_rb):
    """w_step_div K with M = round(K/alpha) nearest to n_rb and not a multiple of 2^B."""
    a, D = cell["alpha"], 2 ** cell["B"]
    best = None
    for K in range(1, 200):
        M = max(1, round(K / a))
        if M % D == 0:
            continue
        if best is None or abs(M - n_rb) < abs(best[1] - n_rb):
            best = (K, M)
    return best


def job(args):
    i, cell, K, M = args
    cfg = RBDPConfig(**cell, mode="causal", n_beta=401, lattice_exact=False, w_step_div=K)
    t0 = time.time(); r = solve(cfg)
    return {"cell_id": i, "cell": cell, "K": K, "M": cfg.n_w, "U": r["U"], "L": r["L"], "C0": r["C0"],
            "risk_causal": r["risk_causal"], "secs": time.time() - t0}


if __name__ == "__main__":
    rb = {}
    for l in open(SRC):
        o = json.loads(l)
        if o["rbdp"]: rb[o["cell_id"]] = o
    cs = cells(); jobs = []
    for i, c in enumerate(cs):
        pk = pick_K(c, rb[i]["N_w"])
        if pk is None: continue  # alpha=1/20 with B=2: every integer K gives M a multiple of 2^B
        jobs.append((i, c, pk[0], pk[1]))
    with Pool(8) as pool, open(OUT, "w") as fh:
        for o in pool.imap_unordered(job, jobs):
            o["N_rbdp"] = rb[o["cell_id"]]["N_w"]; o["U_rbdp"] = rb[o["cell_id"]]["U"]; o["L_rbdp"] = rb[o["cell_id"]]["L"]
            fh.write(json.dumps(o) + "\n"); fh.flush()
