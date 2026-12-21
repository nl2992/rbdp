"""Classify R08 cells by the registered regime rule and certification rule. Writes results/icml_extension/wp5_classes.json."""
import json
from pathlib import Path
D = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/icml_extension"
TAU, out = 0.01, []
for r in map(json.loads, open(D / "wp5_sweeps.jsonl")):
    p = {k: r[k] for k in ("eta", "e", "B", "T", "alpha", "c", "k")}
    if "VA" not in r:
        out.append(dict(p, status="error", err=r.get("err"))); continue
    g, d = r["Gamma_share"], r["DeltaG_share"]
    cls = [n for n, ok in [("both vanish", g < TAU and d < TAU), ("safety only", g >= TAU and d < TAU),
                           ("restriction > safety", d >= TAU and d > g), ("both large", g >= 5 * TAU and d >= 5 * TAU)] if ok]
    order_ok = r["VI"] <= r["VA"] + 1e-9 and r["VA"] <= r["VG"] + 1e-9 and r["riskA"] <= r["alpha"] + 1e-9
    out.append(dict(p, Gamma_share=g, DeltaG_share=d, classes=cls or ["unclassified (both >= tau, safety >= restriction)"],
                    order_ok=order_ok, UA_minus_LA=r["VA"] - r["LA"], cert_1e9=order_ok and r["VA"] - r["LA"] <= 1e-9))
(D / "wp5_classes.json").write_text(json.dumps(out, indent=1))
for o in out:
    print(o)
