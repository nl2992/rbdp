"""R04: draft thm:evidence2(1) gate bound (both versions) against the strategy-tree LP. See registrations/R04."""
import json
import sys
import traceback
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts/paper4_continuation/rbdp/evidence_gap_v2"))
import exact_lp as X  # noqa: E402

OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp6_gate_bound_R04.json"


def A(n, B, r, g, win=True):
    v1 = g * r / (2 * (1 - r)); k = 2 * v1; G0 = g * r / (1 - r * r); G1 = r * G0  # noqa: E702
    Gx, tail = (G1, k * r * r / (1 - r * r)) if win else (G0, k * r / (1 - r * r))
    if n == 1:
        return (B - 1) * v1 + Gx
    return (1 + k) ** (n - 2) * ((1 + k) * (B - n) * v1 + Gx + tail)


rng = np.random.default_rng(20261223)
res = {"seed": 20261223, "registration": "R04", "cells": [], "worst": {"win": 1e9, "any": 1e9}, "violations": [], "errors": []}
for it in range(80):
    B = int(rng.integers(1, 4)); T = {1: 9, 2: 8, 3: 7}[B]  # noqa: E702
    r, g = float(rng.uniform(0.02, 0.95)), float(rng.uniform(0.05, 0.95))
    alpha = float(rng.choice([0.05, 0.1, 0.25, 0.5, 1.0]))
    a = g**0.5
    cell = dict(B=B, T=T, r=r, g=g, alpha=alpha, slack={})
    try:
        mdl = X.Model(T, B, (1 + r) / 2, (1 + r) / 2, (1 - a) / 2, (1 + a) / 2)
        for m in range(1, B + 1):
            for ver, rule in (("win", lambda lab, m=m: len(lab) >= m and lab[-1] == 1), ("any", lambda lab, m=m: len(lab) >= m)):
                e = X.solve_lp(mdl, alpha, rule, "iid")
                s = alpha * max(A(n, B, r, g, ver == "win") for n in range(m, B + 1)) - (T / 2 - e)
                cell["slack"][f"{ver}{m}"] = s
                res["worst"][ver] = min(res["worst"][ver], s)
                if s < -1e-9:
                    res["violations"].append(dict(cell=it, ver=ver, m=m, slack=s))
    except Exception:
        res["errors"].append(dict(cell=it, tb=traceback.format_exc(limit=3)))
    res["cells"].append(cell)
    print(it, B, round(r, 3), round(g, 3), alpha, {k: round(v, 6) for k, v in cell["slack"].items()}, flush=True)
OUT.write_text(json.dumps(res, indent=1))
print("worst", res["worst"], "violations", len(res["violations"]), "errors", len(res["errors"]))
