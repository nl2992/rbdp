"""Summarise the three supplements at T = 128, B = 6, alpha = 0.1 (and the base cell for the adversarial null).
(1) supp_adversarial_null.jsonl: Monte Carlo first-promotion rate under the maximising null vs exact worst-case risk.
(2) stage4.jsonl: worst-case adaptive risk of the textbook-threshold and calibrated gates relative to alpha (unspent budget).
(3) supp_label_timing.jsonl + stage4.jsonl: labels, promotion probability and mean promotion round per method.
Writes results/phase13/supp_summary.json. Usage: .venv/bin/python scripts/paper4_continuation/rbdp/phase13/supp_summary.py"""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from paper_numbers import GROUPS, pick  # noqa: E402
RES = HERE.parents[3] / "docs/paper4_continuation/rbdp/results/phase13"
CFG, A = (128, 6, 0.1), 0.1
out = {}
adv = [json.loads(l) for l in open(RES / "supp_adversarial_null.jsonl")]
n = adv[0]["nsim"]
out["adversarial_null"] = {"datasets": len(adv), "nsim": n, **{k: dict(
    exact_over_alpha_mean=float(np.mean([r[k]["exact"] for r in adv]) / A), exact_over_alpha_max=float(np.max([r[k]["exact"] for r in adv]) / A),
    mc_over_alpha_mean=float(np.mean([r[k]["mc"] for r in adv]) / A), mc_over_alpha_max=float(np.max([r[k]["mc"] for r in adv]) / A),
    max_abs_gap=float(np.max([abs(r[k]["mc"] - r[k]["exact"]) for r in adv])),
    above_alpha_3se=int(sum(r[k]["mc"] > A + 3 * np.sqrt(A * (1 - A) / n) for r in adv))) for k in ("P3", "P4", "P7")}}
rows = [r for r in map(json.loads, open(RES / "stage4.jsonl")) if (r["T"], r["B"], r["alpha"]) == CFG and r["status"] == "replayed"]
fam = {"HZ": ("HZ",), "CR": ("CR-EB", "CR-EB2", "CR-E"), "WSR": ("WSR-aG", "WSR-PE"), "SMT": ("SMT",)}
slack = {}
for g, ms in fam.items():
    for kind in ("tb", "cal"):
        v = []
        for r in rows:
            c = [x for k, x in r["exact"].items() if "/" in k and k.split("/")[0] in ms and k.endswith("/" + kind) and x["risk_causal"] <= A + 1e-12]
            b = min(c, key=lambda x: x["cost"]); v.append((b["risk_causal"], b["cost"]))
        v = np.array(v); slack[f"{g}/{kind}"] = dict(risk_over_alpha=float(v[:, 0].mean() / A), mean_fitted_cost=float(v[:, 1].mean()))
slack["RB-DP"] = dict(risk_over_alpha=float(np.mean([r["exact"]["P7"]["risk_causal"] for r in rows]) / A), mean_fitted_cost=float(np.mean([r["exact"]["P7"]["cost"] for r in rows])))
slack["never"] = dict(risk_over_alpha=0.0, mean_fitted_cost=float(np.mean([r["exact"]["never"]["cost"] for r in rows])))
out["unspent_budget"] = {"datasets": len(rows), **slack}
p7 = {json.loads(l)["id"]: json.loads(l) for l in open(RES / "supp_label_timing.jsonl")}
W = np.array([r["n_windows"] for r in rows], float)
lt = {}
for g, grp in GROUPS.items():
    e = [r["exact"][pick(r["exact"], grp, A)] for r in rows]
    L = np.array([x["labels"] for x in e]); P = np.array([x["p_promote"] for x in e]); D = np.array([x["mean_delay"] or 0.0 for x in e])
    lt[g] = dict(labels=float((L * W).sum() / W.sum()), promote=float((P * W).sum() / W.sum()), mean_round=float((D * P * W).sum() / (P * W).sum()))
L = np.array([p7[r["id"]]["p7_labels"] for r in rows]); P = np.array([p7[r["id"]]["p7_promote"] for r in rows]); D = np.array([p7[r["id"]]["p7_mean_round"] or 0.0 for r in rows])
B0 = np.array([p7[r["id"]]["p7_prom_before_label"] for r in rows])
lt["RB-DP"] = dict(labels=float((L * W).sum() / W.sum()), promote=float((P * W).sum() / W.sum()), mean_round=float((D * P * W).sum() / (P * W).sum()),
                   share_of_promotions_before_any_label=float((B0 * W).sum() / (P * W).sum()))
out["labels_and_timing"] = {"datasets": len(rows), "note": "fitted-model expectations; RB-DP from 5000 simulated windows per dataset", **lt}
ids = {r["id"] for r in rows}
vt = [x for x in map(json.loads, open(RES / "supp_ville_trace_T128_B6.jsonl")) if x["id"] in ids]
ville = {}
for k in [k for k in vt[0] if "/" in k]:
    act = [x[k] for x in vt if x[k]["root_over_alpha"] > 1e-9]
    ville[k] = dict(min_slack_over_alpha=float(min(x[k]["min_slack"] for x in vt) / A), datasets_with_risk=len(act),
                    root_risk_over_alpha_mean=float(np.mean([x[k]["root_over_alpha"] for x in vt])),
                    root_risk_over_alpha_active=float(np.mean([a["root_over_alpha"] for a in act])) if act else 0.0)
out["certificate_trace"] = {"datasets": len(vt), "cell": "T=128, B=6, alpha=0.1", **ville}
json.dump(out, open(RES / "supp_summary.json", "w"), indent=1)
print(json.dumps(out, indent=1))
