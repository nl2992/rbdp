"""Two-price decomposition on the 528 cross-domain settings (fitted-model costs, exact).

V_I  = cost of the i.i.d.-optimal planner P5 (i.i.d.-risk constraint only);
V_A  = RB-DP cost (adaptive-risk constraint), the P7 rows;
V_G  = cheapest calibrated contemporary test (21 'cal' variants of phase 13) whose exact adaptive risk is <= alpha.
Price of safety = V_A - V_I; price of policy restriction = V_G - V_A; V_I <= V_A <= V_G up to solver tolerance.
Usage: python scripts/paper4_continuation/rbdp/phase13/two_price.py  -> results/phase13/two_price.{json,md}
"""
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[4]
R = ROOT / "docs/paper4_continuation/rbdp"
P7 = [R / "real_data/results" / d / "settings.jsonl" for d in ("phase7_baselines_T16_32", "phase10_baselines", "phase10c_baselines")]
TOL = 1e-9
p5, p7 = {}, {}
for f in P7:
    for line in open(f):
        r = json.loads(line)
        k = (r["chain_id"], r["alpha"], r["B"], r["T"])
        if r["policy"].startswith("P5"):
            p5[k] = r["cost"]
        if r["policy"].startswith("P7"):
            p7[k] = r["cost"]
rows = []
for line in open(R / "results/phase13/panel.jsonl"):
    r = json.loads(line)
    k = (r["chain_id"], r["alpha"], r["B"], r["T"])
    vg = min(v["cost"] for n, v in r["variants"].items() if n.endswith("/cal") and v["risk_causal"] <= r["alpha"] + 1e-12)
    vi, va = p5[k], r["p7_cost"]
    assert abs(va - p7[k]) < 1e-12
    rows.append(dict(id=r["setting_id"], C0=r["C0"], VI=vi, VA=va, VG=vg))
a = lambda x: np.array([r[x] for r in rows])
C0, VI, VA, VG = a("C0"), a("VI"), a("VA"), a("VG")
safety, restr, voi = VA - VI, VG - VA, C0 - VI
assert (safety > -TOL).all() and (restr > -TOL).all() and (VI <= VG + TOL).all()
m = voi > 1e-6
tied = restr <= TOL
out = dict(n_settings=len(rows), n_voi_positive=int(m.sum()),
           price_of_safety=dict(median=float(np.median(safety)), max=float(safety.max()), n_zero=int((safety <= TOL).sum()),
                                rel_voi_median=float(np.median(safety[m] / voi[m])), rel_voi_max=float((safety[m] / voi[m]).max())),
           price_of_restriction=dict(median=float(np.median(restr)), max=float(restr.max()), n_strict=int((~tied).sum()), n_tied=int(tied.sum()),
                                     rel_voi_median=float(np.median(restr[m] / voi[m])), rel_voi_max=float((restr[m] / voi[m]).max())),
           normalised_gap_VG=dict(median=float(np.median((VG - VA)[m] / (C0 - VA)[m])), max=float(((VG - VA)[m] / (C0 - VA)[m]).max()),
                                  note="(V_G - V_A)/(C0 - V_A): share of RB-DP's achievable saving the best calibrated comparator leaves unrealised"),
           restriction_exceeds_safety=int((restr > safety + TOL).sum()),
           restriction_greater_among_strict=int(((restr > safety + TOL) & ~tied).sum()))
(R / "results/phase13/two_price.json").write_text(json.dumps(out, indent=1))
md = ["# Two-price decomposition, 528 cross-domain settings (fitted-model costs)", "",
      "V_I = P5 i.i.d.-optimal cost; V_A = RB-DP; V_G = cheapest calibrated comparator with exact adaptive risk <= alpha. Units: one round's loss.", "",
      "```json", json.dumps(out, indent=1), "```", ""]
(R / "results/phase13/two_price.md").write_text("\n".join(md))
print(json.dumps(out, indent=1))

# breakdown by (T, B): where does the restriction price appear?
by = {}
for r, s, q in zip(rows, safety, restr):
    pass
import re
tb = {}
for r, s, q in zip(rows, safety, restr):
    mT, mB = re.search(r"B=(\d+)\|T=(\d+)", r["id"]).groups()
    tb.setdefault((int(mT), int(mB)), []).append((s, q))
lines = ["", "| B | T | settings | strictly cheaper RB-DP | mean safety price | mean restriction price | restriction > safety |", "|---|---|---|---|---|---|---|"]
for (B, T), v in sorted(tb.items()):
    s_ = np.array([x[0] for x in v]); q_ = np.array([x[1] for x in v])
    lines.append(f"| {B} | {T} | {len(v)} | {(q_ > TOL).sum()} | {s_.mean():.4f} | {q_.mean():.4f} | {(q_ > s_ + TOL).sum()} |")
out["by_B_T"] = {f"B={B},T={T}": dict(n=len(v), strict=int(sum(x[1] > TOL for x in v)), mean_safety=float(np.mean([x[0] for x in v])),
                                      mean_restriction=float(np.mean([x[1] for x in v])), restriction_gt_safety=int(sum(x[1] > x[0] + TOL for x in v)))
                 for (B, T), v in sorted(tb.items())}
(R / "results/phase13/two_price.json").write_text(json.dumps(out, indent=1))
(R / "results/phase13/two_price.md").write_text("\n".join(md + lines) + "\n")
print("\n".join(lines))
