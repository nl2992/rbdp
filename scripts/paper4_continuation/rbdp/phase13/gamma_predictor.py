"""Which fitted-chain features predict a non-negligible price of safety? On the 528 cross-domain settings (exact fitted-model
costs): rho = (V_A - V_I)/(C0 - V_I) against persistence lam = 1 - t01 - t10 (negative: anti-persistent), signal |e1 - e0|, B, T.
Writes results/phase13/gamma_predictor.json."""
import json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[4]; R = ROOT / "docs/paper4_continuation/rbdp"
S = "real_data/results"
par, p5 = {}, {}
for d in ("phase7_baselines_T16_32", "phase10_baselines", "phase10c_baselines"):
    for line in open(R / S / d / "settings.jsonl"):
        r = json.loads(line); k = (r["chain_id"], r["alpha"], r["B"], r["T"])
        par[k] = r
        if r["policy"].startswith("P5"): p5[k] = r["cost"]
rows = []
for line in open(R / "results/phase13/panel.jsonl"):
    r = json.loads(line); k = (r["chain_id"], r["alpha"], r["B"], r["T"]); c = par[k]
    voi = r["C0"] - p5[k]
    if voi > 1e-6:
        rows.append(dict(lam=c["t01"] * -1 - c["t10"] + 1, sig=abs(c["e1"] - c["e0"]), B=r["B"], T=r["T"], rho=(r["p7_cost"] - p5[k]) / voi))
a = lambda x: np.array([r[x] for r in rows])
lam, sig, B, T, rho = a("lam"), a("sig"), a("B"), a("T"), a("rho")
out = dict(n=len(rows), share_rho_gt_1pct=float((rho > .01).mean()), share_rho_gt_10pct=float((rho > .10).mean()))
for name, m in (("anti (lam<-0.1)", lam < -0.1), ("near-iid (|lam|<=0.1)", abs(lam) <= 0.1), ("persistent (lam>0.1)", lam > 0.1)):
    out[name] = dict(n=int(m.sum()), median_rho=float(np.median(rho[m])) if m.any() else None, mean_rho=float(rho[m].mean()) if m.any() else None,
                     share_gt_1pct=float((rho[m] > .01).mean()) if m.any() else None)
for b in sorted(set(B)):
    m = B == b; out[f"B={int(b)}"] = dict(n=int(m.sum()), mean_rho=float(rho[m].mean()), share_gt_1pct=float((rho[m] > .01).mean()))
out["spearman_rho_vs_lam"] = float(np.corrcoef(np.argsort(np.argsort(lam)), np.argsort(np.argsort(rho)))[0, 1])
out["spearman_rho_vs_B"] = float(np.corrcoef(np.argsort(np.argsort(B)), np.argsort(np.argsort(rho)))[0, 1])
print(json.dumps(out, indent=1)); (R / "results/phase13/gamma_predictor.json").write_text(json.dumps(out, indent=1))
