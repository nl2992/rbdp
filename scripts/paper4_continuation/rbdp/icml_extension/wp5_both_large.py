"""R20: targeted 'both large' search near eta = 9/10, with wp5_sweeps.one unchanged."""
import json, sys, traceback
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts/paper4_continuation/rbdp/icml_extension"))
from wp5_sweeps import one  # noqa: E402

OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp5_both_large.jsonl"
cells = [dict(eta=eta, e=e, B=B, T=32, alpha=0.1, c=0.01, k=0.0) for eta in (0.85, 0.9, 0.95) for e in (0.1, 0.2) for B in (2, 3, 4)]
done = [{k: json.loads(l)[k] for k in cells[0]} for l in open(OUT)] if OUT.exists() else []
with open(OUT, "a") as fh:
    for p in cells:
        if p in done:
            continue
        try:
            r = dict(one(p), status="ok")
        except Exception as e:
            r = dict(p, status="error", err=repr(e)[:300], tb=traceback.format_exc()[-300:])
        fh.write(json.dumps(r) + "\n"); fh.flush(); print({k: r.get(k) for k in ("eta", "e", "B", "status", "Gamma_share", "DeltaG_share")}, flush=True)
