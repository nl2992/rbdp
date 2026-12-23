"""Fitted-model cost of the repaired i.i.d. planner P5r versus RB-DP (V_A) on the 528 cross-domain settings.
P5r = i.i.d.-optimal plan repaired to adaptive risk <= alpha (run_phase9.p5r_plan); RB-DP = exact adaptive optimum.
Reports (cost(P5r) - V_A)/(C0 - V_A): the share of RB-DP's savings that repair after the fact gives up.
Usage: repair_vs_exact_fitted.py [--workers=N] [--limit=N]; writes results/repair_vs_exact_fitted_v1.jsonl and a summary."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[0] / "iid_failure"))
import run_phase9 as p9  # noqa: E402
from iidlib import Chain  # noqa: E402
ROOT = HERE.parents[3]; R = ROOT / "docs/paper4_continuation/rbdp"
par = {}
for d in ("phase7_baselines_T16_32", "phase10_baselines", "phase10c_baselines"):
    for line in open(R / "real_data/results" / d / "settings.jsonl"):
        r = json.loads(line); par[(r["chain_id"], r["alpha"], r["B"], r["T"])] = r
tasks = []
for line in open(R / "results/phase13/panel.jsonl"):
    r = json.loads(line); k = (r["chain_id"], r["alpha"], r["B"], r["T"])
    tasks.append((k, par[k], r["C0"], r["p7_cost"]))

def one(t):
    k, c, C0, va = t
    ch = Chain(c["t01"], c["t10"], c["e0"], c["e1"], c["prior1"], k[3], k[2], 0.01, 0.0)
    pl = p9.p5r_plan(ch, k[1])
    return dict(id=f"{k[0]}|a={k[1]}|B={k[2]}|T={k[3]}", C0=C0, V_A=va, P5r=pl["cost"], risk_causal=pl["risk_causal"])

if __name__ == "__main__":
    a = sys.argv; w = int(next((x.split("=")[1] for x in a if x.startswith("--workers=")), 6))
    lim = int(next((x.split("=")[1] for x in a if x.startswith("--limit=")), 10**9))
    with mp.Pool(w) as pool: rows = pool.map(one, tasks[:lim])
    (R / "results/repair_vs_exact_fitted_v1.jsonl").write_text("\n".join(map(json.dumps, rows)))
    sh = np.array([(r["P5r"] - r["V_A"]) / (r["C0"] - r["V_A"]) for r in rows if r["C0"] - r["V_A"] > 1e-6])
    print(len(rows), "settings; share of RB-DP savings given up by repair: median %.4f mean %.4f max %.4f; strict (>1e-6): %d" %
          (np.median(sh), sh.mean(), sh.max(), int((sh > 1e-6).sum())))
