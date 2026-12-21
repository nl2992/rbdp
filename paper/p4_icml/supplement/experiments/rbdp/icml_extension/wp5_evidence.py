"""R19 / WP5.3-5.4: evidence-bar (BAR_m), stake-1 (S_m) and M1 optima on the R08 cells at G = 401."""
import json, sys, time, traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts/paper4_continuation/rbdp/evidence_gap_v2"))
sys.path.insert(0, str(ROOT / "scripts/paper4_continuation/rbdp/icml_extension"))
from common import run  # noqa: E402
from wp5_sweeps import cells  # noqa: E402

OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp5_evidence.jsonl"
done = {json.dumps(json.loads(l)["cell"], sort_keys=True) for l in open(OUT)} if OUT.exists() else set()
with open(OUT, "a") as fh:
    for c in cells():
        if json.dumps(c, sort_keys=True) in done:
            continue
        p = dict(T=c["T"], B=c["B"], t01=c["eta"], t10=c["eta"], e0=c["e"], e1=1 - c["e"], prior1=0.5, c=c["c"], k=c["k"], alpha=c["alpha"])
        rules = [f"BAR{m}" for m in (1, 2, 3) if m <= c["B"]] + [f"S{m}" for m in (1, 2, 3) if m <= c["B"]] + ["M1"]
        t0 = time.perf_counter()
        try:
            o = run(p, rules, n_beta=401); o.update(cell=c, status="ok")
        except Exception as e:
            o = dict(cell=c, status="error", err=repr(e)[:300], tb=traceback.format_exc()[-300:], secs=time.perf_counter() - t0)
        fh.write(json.dumps(o) + "\n"); fh.flush(); print({k: o[k] for k in ("cell", "status")}, flush=True)
