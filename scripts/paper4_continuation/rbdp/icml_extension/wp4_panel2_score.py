"""Score R07 (WP4.2 Panel 2) by the registered metrics. Writes results/icml_extension/wp4_panel2_score.json."""
import json
from collections import defaultdict, Counter
from pathlib import Path
import numpy as np

D = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/icml_extension"
R = [json.loads(l) for l in open(D / "wp4_panel2.jsonl")]
cell = defaultdict(dict)
for r in R:
    cell[(r["T"], r["B"], r["eta"])][(r["solver"], 0 if r["solver"] == "refine" else r["K"])] = r
out = dict(status=dict(Counter(f"{r['solver']}{r['K'] or ''}:{r['status']}" for r in R)))
per = defaultdict(lambda: dict(n=0, ok=0, max_gap=0.0, rel_voi_loss=[], secs=[], mb=[]))
time_to = dict(sparse_1e3=[], refine_1e3=[], refine_reached=0, refine_cells=0, grid_faster_than_sparse=0)
lp_vs = []
for k, c in cell.items():
    sp, b0 = c.get(("sparse", 0)), c.get(("B0", 0))
    ref = sp["U"] if sp and sp["status"] == "ok" else None  # sparse U: exact policy evaluation (U >= V*); its U - L is reported separately
    voi = b0["U"] - ref if (ref is not None and b0 and b0["status"] == "ok") else None
    for (s, K), r in c.items():
        if s in ("B0",):
            continue
        p = per[f"{s}{K or ''}"] if s != "refine" else per["refine"]; p["n"] += 1
        if r["status"] != "ok":
            continue
        p["ok"] += 1; p["secs"].append(r["secs"]); p["mb"].append(r["peak_mb"])
        if "L" in r and r.get("L") is not None:
            p["max_gap"] = max(p["max_gap"], r["U"] - r["L"])
        if ref is not None and voi and voi > 1e-9:
            p["rel_voi_loss"].append((r["U"] - ref) / voi)
    if ref is not None and ("LP", 0) in c and c[("LP", 0)]["status"] == "ok":
        lp_vs.append(abs(c[("LP", 0)]["U"] - ref))
    rf = c.get(("refine", 0))
    if rf and sp and sp["status"] == "ok":
        time_to["refine_cells"] += 1
        time_to["sparse_1e3"].append(sp["secs"])
        if rf["status"] == "ok" and rf["U"] - rf["L"] <= 1e-3:
            time_to["refine_reached"] += 1; time_to["refine_1e3"].append(rf["secs"])
            time_to["grid_faster_than_sparse"] += rf["secs"] < sp["secs"]
for k, p in per.items():
    v = p.pop("rel_voi_loss"); s = p.pop("secs"); m = p.pop("mb")
    p.update(max_rel_voi_loss=max(v) if v else None, n_rel_voi_loss_gt_1e9=sum(x > 1e-9 for x in v),
             median_secs=float(np.median(s)) if s else None, max_secs=max(s) if s else None, max_mb=max(m) if m else None)
out["per_solver"] = dict(per)
out["lp_max_abs_diff_vs_sparse"] = max(lp_vs) if lp_vs else None
out["time_to_1e-3"] = dict(cells=time_to["refine_cells"], refine_reached=time_to["refine_reached"],
                           refine_faster_than_sparse=time_to["grid_faster_than_sparse"],
                           sparse_median_s=float(np.median(time_to["sparse_1e3"])), refine_median_s=float(np.median(time_to["refine_1e3"])) if time_to["refine_1e3"] else None)
out["grids_win_rule"] = time_to["grid_faster_than_sparse"] > time_to["refine_cells"] / 2
(D / "wp4_panel2_score.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
