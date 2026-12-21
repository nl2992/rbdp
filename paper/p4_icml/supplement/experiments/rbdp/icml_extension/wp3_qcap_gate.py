"""R02 gate: rational caps (WP3.5) and fully revealing labels (WP3.13). See registrations/R02_wp3_5_qcap_reveal.md."""
from __future__ import annotations

import hashlib
import json
import random
import sys
import time
import traceback
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
REV = ROOT / "scripts/paper4_continuation/rbdp/review"
sys.path.insert(0, str(REV))
import check_kstate  # noqa: E402
import check_qcap as cq  # noqa: E402

SEED = 20261221
QS = [F(1, 4), F(1, 3), F(3, 7), F(1, 2), F(4, 7), F(2, 3), F(3, 4), F(5, 6)]


def safe_post(self, b, y):
    w = [bi * (ei if y else 1 - ei) for bi, ei in zip(b, self.e)]
    z = sum(w)
    return tuple(b) if z == 0 else tuple(x / z for x in w)


check_kstate.KCell.post = safe_post


def q_cell(rng):
    cell, _ = cq.rand_cell(rng)
    return cell, rng.choice(QS)


def reveal_cell(rng):
    x = F(rng.randint(1, 19), 20)
    e = (F(0), x) if rng.random() < 0.5 else (x, F(1))
    P = tuple(check_kstate.rand_row(rng, 2) for _ in range(2))
    cell = check_kstate.KCell(T=rng.randint(3, 5), B=rng.randint(1, 3), P=P, e=e, prior=(F(1, 2), F(1, 2)),
                              c=rng.choice([F(0), F(1, 100)]), k=rng.choice([F(0), F(1, 20)]),
                              alpha=rng.choice([F(1, 10), F(1, 7), F(1, 5), F(1, 4)]))  # fmt: skip
    return cell, F(1, 2)


def main(out):
    sys.setrecursionlimit(100000)
    rng = random.Random(SEED)
    cells = [("Q",) + q_cell(rng) for _ in range(60)] + [("R",) + reveal_cell(rng) for _ in range(20)]
    res = {"seed": SEED, "registration": "R02", "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           "cells": []}  # fmt: skip
    for i, (g, cell, q) in enumerate(cells):
        rec = {"group": g, "cell": cell.describe(), "q": str(q), "fails": []}
        t0 = time.time()
        try:
            v_c, v_i = cq.lp_values(cell, q)
            for mode, vlp in (("causal", v_c), ("iid", v_i)):
                ch = {"rows": 0, "chord_tests": 0, "chord_fail": [], "offlattice": []}
                v = cq.run(cell, q, mode, ch)
                rec[mode] = {"V_dp": float(v), "V_lp": vlp, "diff": float(v) - vlp, "rows": ch["rows"],
                             "chord_tests": ch["chord_tests"], "n_chord_fail": len(ch["chord_fail"]),
                             "n_offlattice": len(ch["offlattice"])}  # fmt: skip
                if abs(float(v) - vlp) > 1e-7:
                    rec["fails"].append(f"{mode}:C1")
                if ch["chord_fail"] or ch["offlattice"]:
                    rec["fails"].append(f"{mode}:C2")
            rec["gamma"] = rec["causal"]["V_dp"] - rec["iid"]["V_dp"]
        except Exception:
            rec["error"] = traceback.format_exc(limit=4)
            rec["fails"].append("C3")
        rec["secs"] = time.time() - t0
        res["cells"].append(rec)
        print(i, g, q, rec["fails"], round(rec["secs"], 1), flush=True)
        Path(out).write_text(json.dumps(res, indent=1, default=str))


if __name__ == "__main__":
    main(sys.argv[1])
