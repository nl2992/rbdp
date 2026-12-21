"""R22: remaining WP3.13 adversarial cases, with R01's reference, solver and checks unchanged."""
import hashlib, json, random, sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import wp3_gate as G  # noqa: E402

SEED = 20261221
OUT = HERE.parents[3] / "docs/paper4_continuation/rbdp/results/icml_extension/wp3_adversarial_R22.json"


def cells(rng):
    out = []
    for _ in range(8):
        c = G.generic(rng); c["B"] = 0; out.append(("Z", c))
    for i in range(10):
        c = G.generic(rng); c["T"], c["B"] = ((rng.choice([6, 7]), 1) if i < 6 else (7, 2)); out.append(("X", c))
    for _ in range(10):
        c = G.generic(rng); c["e0"], c["e1"] = F(rng.randint(1, 10), 20), F(rng.randint(1, 10), 20); out.append(("N", c))
    for _ in range(10):
        c = G.generic(rng); c["alpha"] = rng.choice([F(1, 3), F(1, 2), F(3, 4)]); c["prior"] = rng.choice([F(1, 2), F(2, 3)]); out.append(("P", c))
    for _ in range(10):
        c = G.generic(rng); c["alpha"] = rng.choice([F(2, 9), F(3, 11), F(5, 13), F(7, 17)]); out.append(("O", c))
    return out


def main():
    rng = random.Random(SEED)
    out = {"seed": SEED, "registration": "R22", "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "cells": []}
    for i, (kind, c) in enumerate(cells(rng)):
        rec = G.run(c); rec["kind"] = kind; rec["fails"] = G.check(rec, float(c["alpha"]))
        if kind == "N" and "ref_error" not in rec:
            from shiftlab.paper4 import risk_budget_dp_fast as fast
            C0 = fast.solve(G.cfg(c, "causal"))["C0"]
            for m in ("causal", "iid"):
                if "U" in rec[m] and abs(rec[m]["U"] - C0) > 1e-9:
                    rec["fails"].append(f"{m}:C5")
        out["cells"].append(rec); print(i, kind, rec["fails"], flush=True)
        OUT.write_text(json.dumps(out, indent=1))
    out["summary"] = {k: dict(Counter(f.split(":")[-1] for r in out["cells"] if r["kind"] == k for f in r["fails"])) for k in "ZXNPO"}
    OUT.write_text(json.dumps(out, indent=1)); print("SUMMARY", out["summary"])


if __name__ == "__main__":
    main()
