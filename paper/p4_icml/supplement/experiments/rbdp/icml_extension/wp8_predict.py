"""R15 / WP8.1-8.5: predict Delta_G / VOI_I >= 1% from fitted |lambda| >= 0.65 (rule fixed from R08)."""
import json
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[4]
R = ROOT / "docs/paper4_continuation/rbdp"
P7 = [R / "real_data/results" / d / "settings.jsonl" for d in ("phase7_baselines_T16_32", "phase10_baselines", "phase10c_baselines")]
p5, lam, fam = {}, {}, {}
for f in P7:
    for line in open(f):
        r = json.loads(line)
        k = (r["chain_id"], r["alpha"], r["B"], r["T"])
        if r["policy"].startswith("P5"):
            p5[k] = r["cost"]
        lam[r["chain_id"]] = r["lam"]
rows, excl = [], 0
for line in open(R / "results/phase13/panel.jsonl"):
    r = json.loads(line)
    k = (r["chain_id"], r["alpha"], r["B"], r["T"])
    vg = min(v["cost"] for n, v in r["variants"].items() if n.endswith("/cal") and v["risk_causal"] <= r["alpha"] + 1e-12)
    voi = r["C0"] - p5[k]
    if voi <= 1e-6:
        excl += 1; continue
    share = (vg - r["p7_cost"]) / voi
    L = lam[r["chain_id"]]
    rows.append(dict(id=r["setting_id"], chain=r["chain_id"], fam=r["chain_id"].split("/")[0], B=r["B"], T=r["T"], lam=L,
                     share=share, obs=share >= 0.01, pred=abs(L) >= 0.65))


def summ(rs):
    if not rs:
        return None
    tp = sum(r["obs"] and r["pred"] for r in rs); tn = sum(not r["obs"] and not r["pred"] for r in rs)
    fp = sum(r["pred"] and not r["obs"] for r in rs); fn = sum(r["obs"] and not r["pred"] for r in rs)
    base = max(sum(r["obs"] for r in rs), len(rs) - sum(r["obs"] for r in rs)) / len(rs)
    rho = spearmanr([abs(r["lam"]) for r in rs], [r["share"] for r in rs])[0] if len(rs) > 2 else None
    return dict(n=len(rs), tp=tp, tn=tn, fp=fp, fn=fn, acc=(tp + tn) / len(rs), base_rate_acc=base,
                n_obs_positive=tp + fn, spearman_abslam_share=None if rho is None or np.isnan(rho) else float(rho))


out = dict(n=len(rows), excluded_voi0=excl, overall=summ(rows))
for key in ("B", "fam"):
    g = defaultdict(list)
    for r in rows:
        g[r[key]].append(r)
    out[f"by_{key}"] = {str(k): summ(v) for k, v in sorted(g.items())}
out["by_sign"] = {"lam>0": summ([r for r in rows if r["lam"] > 0]), "lam<0": summ([r for r in rows if r["lam"] < 0])}
out["misses"] = [dict(id=r["id"], lam=r["lam"], B=r["B"], T=r["T"], share=r["share"]) for r in rows if r["obs"] and not r["pred"]]
out["lam_distribution"] = dict(abs_ge_065=sum(abs(r["lam"]) >= 0.65 for r in rows), quantiles=[float(np.quantile([r["lam"] for r in rows], q)) for q in (0, .1, .25, .5, .75, .9, 1)])
(R / "results/icml_extension/wp8_predict.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k != "misses"}, indent=1)[:3500]); print("misses", len(out["misses"]))
