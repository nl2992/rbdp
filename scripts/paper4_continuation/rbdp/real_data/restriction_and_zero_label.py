"""(4) Restriction price on one denominator by B, matched over the 528 panel settings; (6) label-free safe baseline V_A(B=0)
versus V_A(B) on the same fitted chains: share of RB-DP savings C0-V_A available with no labels.
Writes results/restriction_zero_label_v1.json."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[0] / "iid_failure"))
import run_phase9 as p9  # noqa: E402
from iidlib import Chain  # noqa: E402
from runner import solver_policy  # noqa: E402
R = HERE.parents[3] / "docs/paper4_continuation/rbdp"
par, P5 = {}, {}
for d in ("phase7_baselines_T16_32", "phase10_baselines", "phase10c_baselines"):
    for line in open(R / "real_data/results" / d / "settings.jsonl"):
        r = json.loads(line); k = (r["chain_id"], r["alpha"], r["B"], r["T"]); par[k] = r
        if r["policy"].startswith("P5") and not r["policy"].startswith("P5r"): P5[k] = r["cost"]
rows = []
for line in open(R / "results/phase13/panel.jsonl"):
    r = json.loads(line); k = (r["chain_id"], r["alpha"], r["B"], r["T"])
    vg = min(v["cost"] for n, v in r["variants"].items() if n.endswith("/cal") and v["risk_causal"] <= r["alpha"] + 1e-12)
    rows.append(dict(k=k, C0=r["C0"], VA=r["p7_cost"], VG=vg, VI=P5[k], c=par[k]))

def zero(t):
    k, c = t["k"], t["c"]
    ch = Chain(c["t01"], c["t10"], c["e0"], c["e1"], c["prior1"], k[3], 0, 0.01, 0.0)
    return solver_policy(ch, k[1], "causal")["U"]

if __name__ == "__main__":
    with mp.Pool(6) as pool: V0 = pool.map(zero, rows)
    out = {}
    for B in (1, 2, 3, 4):
        S = [(r, v0) for r, v0 in zip(rows, V0) if r["k"][2] == B and r["C0"] - r["VA"] > 1e-6]
        if not S: out[B] = dict(n=0); print(B, 'no settings with savings'); continue
        sav = np.array([r["C0"] - r["VA"] for r, _ in S]); voi = np.array([r["C0"] - r["VI"] for r, _ in S])
        rs = np.array([r["VG"] - r["VA"] for r, _ in S])
        z = np.array([(r["C0"] - v0) / (r["C0"] - r["VA"]) for r, v0 in S])
        out[B] = dict(n=len(S), restr_share_savings_median=float(np.median(rs / sav)), restr_share_savings_mean=float(np.mean(rs / sav)),
                      restr_share_voi_median=float(np.median(rs / np.maximum(voi, 1e-9))), restr_share_voi_max=float(np.max(rs / np.maximum(voi, 1e-9))),
                      share_restr_gt1pct_savings=float(np.mean(rs / sav > 0.01)),
                      zero_label_share_median=float(np.median(z)), zero_label_share_mean=float(np.mean(z)), zero_label_share_max=float(np.max(z)),
                      zero_label_gt1pct=float(np.mean(z > 0.01)))
        print(B, {a: round(b, 4) for a, b in out[B].items()}, flush=True)
    (R / "results/restriction_zero_label_v1.json").write_text(json.dumps(out, indent=1))
