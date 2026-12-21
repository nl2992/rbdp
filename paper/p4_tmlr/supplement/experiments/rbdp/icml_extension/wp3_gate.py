"""R01 numerical gate (WP3.13-3.14): RB-DP bounds against the exact strategy-tree reference on fresh cells.

Registration: docs/paper4_continuation/rbdp/icml_extension/registrations/R01_wp3_14_numerical_gate.md
Usage: uv run --no-sync python scripts/paper4_continuation/rbdp/icml_extension/wp3_gate.py OUT.json
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import sys
import time
import traceback
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts/paper4_continuation/theory_C"))
from gamma_lib import gamma_cell  # noqa: E402

from shiftlab.paper4 import risk_budget_dp_fast as fast  # noqa: E402

SEED = 20261220
ALPHAS = [F(1, 10), F(1, 7), F(3, 20), F(1, 4), F(1, 20)]
EXTREME = [F(0), F(1, 20), F(19, 20), F(1)]


def generic(rng):
    return {"T": rng.randint(4, 7), "B": rng.randint(1, 3),
            "t01": F(rng.randint(1, 19), 20), "t10": F(rng.randint(1, 19), 20),
            "e0": F(rng.randint(1, 9), 20), "e1": F(rng.randint(11, 19), 20),
            "prior": rng.choice([F(0), F(1, 3), F(1, 2)]), "c": rng.choice([F(0), F(1, 100)]),
            "k": rng.choice([F(0), F(1, 20)]), "alpha": rng.choice(ALPHAS)}  # fmt: skip


def adversarial(rng):
    cell = generic(rng)
    kind = rng.choice(["prior", "trans", "reveal", "ties", "alpha"])
    if kind == "prior":
        cell["prior"] = rng.choice([F(0), F(1)])
    elif kind == "trans":
        cell[rng.choice(["t01", "t10"])] = rng.choice(EXTREME)
    elif kind == "reveal":
        if rng.random() < 0.5:
            cell["e0"] = F(0)
        else:
            cell["e1"] = F(1)
    elif kind == "ties":
        cell["c"] = cell["k"] = F(0)
    else:
        cell["alpha"] = F(1, 64)
    cell["kind"] = kind
    return cell


def cfg(cell, mode):
    return fast.RBDPConfig(T=cell["T"], B=min(cell["B"], cell["T"]), t01=float(cell["t01"]), t10=float(cell["t10"]),
                           e0=float(cell["e0"]), e1=float(cell["e1"]), prior1=float(cell["prior"]),
                           c=float(cell["c"]), k=float(cell["k"]), alpha=float(cell["alpha"]), mode=mode,
                           n_beta=201, lattice_exact=True)  # fmt: skip


def run(cell):
    rec = {"cell": {k: str(v) for k, v in cell.items()}}
    t0 = time.time()
    try:
        ref = gamma_cell(cell["T"], cell["B"], 1, cell["t01"], cell["t10"], cell["e0"], cell["e1"],
                         cell["prior"], cell["c"], cell["k"], cell["alpha"])  # fmt: skip
    except Exception:
        rec["ref_error"] = traceback.format_exc(limit=3)
        return rec
    rec["ref_s"] = time.time() - t0
    for mode, key in (("causal", "causal"), ("iid", "IID")):
        r = {"L_ref": float(F(ref["L_" + key])), "U_ref": float(F(ref["U_" + key]))}
        try:
            res = fast.solve(cfg(cell, mode))
            r.update(L=res["L"], U=res["U"], risk_causal=res["risk_causal"], risk_iid=res["risk_iid"])
        except Exception:
            r["rb_error"] = traceback.format_exc(limit=3)
        rec[mode] = r
    return rec


def check(rec, alpha):
    fails = []
    if "ref_error" in rec:
        return ["ref_error"]
    for mode in ("causal", "iid"):
        r = rec[mode]
        if "rb_error" in r or any(math.isnan(r[x]) for x in ("L", "U")):
            fails.append(f"{mode}:rb_error")
            continue
        if r["L"] > r["U_ref"] + 1e-7 or r["L_ref"] > r["U"] + 1e-7:
            fails.append(f"{mode}:C1")
        if r["U_ref"] - r["L_ref"] <= 1e-9:
            v = r["U_ref"]
            if r["L"] > v + 1e-7 or v > r["U"] + 1e-7:
                fails.append(f"{mode}:C2")
        if r["U"] - r["L"] > 1e-6:
            fails.append(f"{mode}:C3")
        risk = r["risk_causal"] if mode == "causal" else r["risk_iid"]
        if risk > alpha + 1e-9:
            fails.append(f"{mode}:C4")
    return fails


def main(out_path):
    rng = random.Random(SEED)
    cells = [("G", generic(rng)) for _ in range(40)] + [("A", adversarial(rng)) for _ in range(40)]
    out = {"seed": SEED, "registration": "R01",
           "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           "solver_sha256": hashlib.sha256(Path(fast.__file__).read_bytes()).hexdigest(), "cells": []}  # fmt: skip
    for i, (grp, cell) in enumerate(cells):
        rec = run(cell)
        rec["group"] = grp
        rec["fails"] = check(rec, float(cell["alpha"]))
        out["cells"].append(rec)
        print(i, grp, cell.get("kind", ""), rec["fails"], flush=True)
        Path(out_path).write_text(json.dumps(out, indent=1))
    from collections import Counter
    out["summary"] = dict(Counter(f.split(":")[-1] for r in out["cells"] for f in r["fails"]))
    Path(out_path).write_text(json.dumps(out, indent=1))
    print("SUMMARY", out["summary"])


if __name__ == "__main__":
    main(sys.argv[1])
