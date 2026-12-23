"""R03: evidence-automaton gate on fresh seeds. See registrations/R03_wp3_10_evidence.md."""
from __future__ import annotations

import json
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts/paper4_continuation/rbdp/evidence_work"))
import stress as S  # noqa: E402

OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp3_evidence_R03.jsonl"
TODO = ([("R", s) for s in range(1000, 1060)] + [("I", s) for s in range(1000, 1060)]
        + [("S", s) for s in range(1000, 1030)] + [("D", s) for s in range(1000, 1020)])


def one(kind, seed):
    I = S.inst(100_000 + seed) if kind == "R" else S.informative(seed, kind == "S") if kind in "IS" else S.degenerate(seed)
    d = S.ExactDP(I)
    v = d.value()
    every = {(z, m) for z in range(len(I["step"])) for m in range(I["B"] + 1)}
    val = lambda **kw: S.ExactDP({**I, **kw}).value()  # noqa: E731
    row = dict(kind=kind, seed=seed, K=I["K"], T=I["T"], B=I["B"], q=str(I["q"]), alpha=str(I["alpha"]), mode=I["mode"],
               nz=len(I["step"]), value=float(v), lp=S.lp_value(I), rows=len(d.rows), off=S.off_lattice(d),
               rule_binds=bool(val(allow=every) < v), cap_binds=bool(val(mode="iid") < val(mode="causal")))  # fmt: skip
    row["diff"] = row["value"] - row["lp"]
    if kind == "S":
        row["solver"] = S.run_solver(I, 5 if seed % 2 else 201)
    return row


if __name__ == "__main__":
    done = {(r["kind"], r["seed"]) for r in map(json.loads, open(OUT))} if OUT.exists() else set()
    for kind, seed in TODO:
        if (kind, seed) in done:
            continue
        try:
            row = one(kind, seed)
        except Exception:
            row = dict(kind=kind, seed=seed, error=traceback.format_exc(limit=4))
        with open(OUT, "a") as fh:
            fh.write(json.dumps(row) + "\n")
        print(kind, seed, row.get("diff"), row.get("off"), "ERR" if "error" in row else "", flush=True)
    print("done")
