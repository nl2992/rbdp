"""Phase 15: scaling factorial over label budget B and horizon T (held-out replay, resumable).

Same protocol as Phase 13 Stage 4 (stage4.one): held-out windows of length T from the Phase 8 replay episodes, RB-DP
solved by the sparse lattice-exact solver, and the full comparator family (42 variants, calibrated to exact worst-case
adaptive risk on the fitted model, best selected by fitted-model cost alone). Only the grid and the output file differ.
Design and analysis are frozen in docs/paper4_continuation/rbdp/results/phase15/config.json before any cell is run.
Output: docs/paper4_continuation/rbdp/results/phase15/scaling.jsonl, one line per (dataset, T, B, alpha).
Usage: python scripts/paper4_continuation/rbdp/phase15/scaling.py --cells=T:B:alpha[,T:B:alpha...] [--workers=2]
       [--hours=6] [--ids=id1;id2]
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import multiprocessing as mp
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "phase13"))
import stage4 as S4  # noqa: E402

R, p8, p11 = S4.R, S4.p8, S4.p11
OUT_DIR = R.RES.parent / "phase15"
OUT = OUT_DIR / "scaling.jsonl"
R.LOG = OUT_DIR / "run.log"  # keep the Phase 13 log untouched


def arg(name, default):
    return next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{name}=")), default)


if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = Path(arg("out", str(OUT)))
    cells = [(int(t), int(b), float(a)) for t, b, a in (c.split(":") for c in arg("cells", "").split(",") if c)]
    w, hours = int(arg("workers", 2)), float(arg("hours", 6))
    deadline = time.time() + hours * 3600
    done = {(r["id"], r["T"], r["B"], r["alpha"]) for r in map(json.loads, open(out))} if out.exists() else set()
    if arg("reuse_stage4", "1") == "1":  # identical code path: Stage 4 cells already replayed are not re-run
        s4 = S4.OUT
        done |= {(r["id"], r["T"], r["B"], r["alpha"]) for r in map(json.loads, open(s4)) if r.get("status") == "replayed"}
    ids = {json.loads(line)["id"] for line in open(p8.REPLAY)}
    only = set(arg("ids", "").split(";")) - {""}
    recs = [r for r in p11.census_ok() if r["id"] in ids and (not only or r["id"] in only)]
    tasks = [(r, c, deadline) for c in cells for r in recs if (r["id"],) + c not in done]
    R.log("phase15:", len(tasks), "tasks; cells", cells, "; deadline in", hours, "h")
    # A worker killed for memory must fail the run (the driver then retries with fewer workers), never hang it.
    ctx = mp.get_context("spawn")
    with cf.ProcessPoolExecutor(w, mp_context=ctx, max_tasks_per_child=1) as ex, open(out, "a") as fh:
        futs = [ex.submit(S4.one, t) for t in tasks]
        try:
            for f in cf.as_completed(futs):
                r = f.result()
                if r is None:
                    continue
                fh.write(json.dumps(r) + "\n")
                fh.flush()
                R.log("phase15", r["id"], r["T"], r["B"], r["alpha"], r.get("status"), "windows", r["n_windows"],
                      "p7_s", round(r.get("p7_solve_s", 0), 1), "cmp_s", round(r.get("comparators_s", 0), 1),
                      "rss_mb", round(r.get("peak_rss_mb", 0)))
        except cf.process.BrokenProcessPool:
            R.log("phase15: a worker died (likely out of memory); exiting for a retry with fewer workers")
            for f in futs:
                f.cancel()
            sys.exit(3)
