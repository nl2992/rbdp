"""WP6.19-6.21: decompose the BAR1 gap on the stored adversarial cells (evidence_gap_v2/results/counterexamples.jsonl,
development evidence) into Delta_M1 (forbidding promotion before any label: early promotion) and
Delta_BAR1 - Delta_M1 (also requiring the latest label to be a win), by chain kind and cost."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
rows = [json.loads(l) for l in open(ROOT / "scripts/paper4_continuation/rbdp/evidence_gap_v2/results/counterexamples.jsonl")]
agg = defaultdict(lambda: dict(n=0, bar_pos=0, bar_zero=0, m1_pos=0, share=[], pef_pos=0, pef_and_pos=0))
for x in rows:
    e = x["ev"]
    if "BAR1" not in e or "M1" not in e or x["voi"] <= 1e-9:
        continue
    cost = "c,k>0" if (x.get("c", 0) > 0 or x.get("k", 0) > 0) else "c=k=0"
    a = agg[(x["kind"], cost)]
    a["n"] += 1
    b, m = e["BAR1"], e["M1"]
    a["bar_pos"] += b["gap_lo"] > 1e-9
    a["bar_zero"] += b["gap_hi"] <= 1e-9
    a["m1_pos"] += m["gap_lo"] > 1e-9
    pef = x["U"]["p_evidence_free"] > 1e-9
    a["pef_pos"] += pef
    a["pef_and_pos"] += pef and m["gap_lo"] > 1e-9
    if b["gap"] > 1e-9:
        a["share"].append(max(0.0, min(1.0, m["gap"] / b["gap"])))
out = {}
for k, a in sorted(agg.items()):
    s = sorted(a.pop("share"))
    a["early_share_mean"] = sum(s) / len(s) if s else None
    a["early_share_median"] = s[len(s) // 2] if s else None
    out[" ".join(k)] = a
    print(k, a)
(ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp6c_decompose.json").write_text(json.dumps(out, indent=1))
