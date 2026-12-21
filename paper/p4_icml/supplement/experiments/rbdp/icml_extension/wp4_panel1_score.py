"""Score R06 (WP4.1 Panel 1) by the registered rule. Writes results/icml_extension/wp4_panel1_score.json."""
import json
from collections import defaultdict
from pathlib import Path

D = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/icml_extension"
R = [json.loads(l) for l in open(D / "wp4_panel1.jsonl")]
lp = {(r["T"], r["B"], r["alpha"], r["eta"]): r["V"] for r in R if r["solver"] == "LP" and r["status"] == "ok"}
out = {"LP": dict(n=sum(r["solver"] == "LP" for r in R), ok=len(lp), secs=sum(r.get("secs", 0) for r in R if r["solver"] == "LP"),
                  peak_mb=max(r.get("peak_mb", 0) for r in R if r["solver"] == "LP"))}
st = defaultdict(lambda: dict(n=0, ok=0, timeout=0, error=0, passed=0, failed=[], max_gap=0.0, mean_gap=0.0,
                              max_dev_U_LP=0.0, max_risk_excess=-1.0, secs=0.0, peak_mb=0.0, U_equals_LP=0))
for r in R:
    if r["solver"] == "LP":
        continue
    s = st[f"{r['solver']}{r['K'] or ''}"]
    s["n"] += 1
    if r["status"] != "ok":
        s[r["status"]] += 1
        continue
    v = lp.get((r["T"], r["B"], r["alpha"], r["eta"]))
    if v is None:
        continue
    s["ok"] += 1
    g = r["U"] - r["L"]
    s["max_gap"] = max(s["max_gap"], g); s["mean_gap"] += g
    s["max_dev_U_LP"] = max(s["max_dev_U_LP"], abs(r["U"] - v)); s["U_equals_LP"] += abs(r["U"] - v) <= 1e-9
    s["max_risk_excess"] = max(s["max_risk_excess"], r["risk"] - r["alpha"])
    s["secs"] += r["secs"]; s["peak_mb"] = max(s["peak_mb"], r["peak_mb"])
    ok = r["L"] - 1e-9 <= v <= r["U"] + 1e-9 and r["risk"] <= r["alpha"] + 1e-9 and (r["solver"] == "grid" or g <= 1e-9)
    s["passed"] += ok
    if not ok:
        s["failed"].append([r["T"], r["B"], r["alpha"], r["eta"]])
for s in st.values():
    s["mean_gap"] /= max(s["ok"], 1)
out.update(st)
(D / "wp4_panel1_score.json").write_text(json.dumps(out, indent=1))
for k, v in out.items():
    print(k, v)
