"""R17 / WP5.2: P5r (run_phase9.p5r_plan, G=401) vs RB-DP on the R08 cells."""
import json, sys, time, traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts/paper4_continuation/rbdp/real_data"))
sys.path.insert(0, str(ROOT / "scripts/paper4_continuation/rbdp/icml_extension"))
import run_phase9 as p9  # noqa: E402
from iidlib import Chain  # noqa: E402
from shiftlab.paper4.risk_budget_dp_fast import RBDPConfig, solve  # noqa: E402
from wp5_sweeps import cells  # noqa: E402


def solver_policy_401(ch, alpha, mode):
    return solve(RBDPConfig(T=ch.T, B=ch.B, t01=ch.t01, t10=ch.t10, e0=ch.e0, e1=ch.e1, prior1=ch.prior1, c=ch.c, k=ch.k,
                            alpha=alpha, n_beta=401, mode=mode, lattice_exact=True, compute_lower=False))


p9.solver_policy = solver_policy_401
OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp5_p5r.jsonl"
done = {json.dumps(json.loads(l)["cell"], sort_keys=True) for l in open(OUT)} if OUT.exists() else set()
with open(OUT, "a") as fh:
    for p in cells():
        key = json.dumps(p, sort_keys=True)
        if key in done:
            continue
        t0 = time.perf_counter()
        try:
            ch = Chain(p["eta"], p["eta"], p["e"], 1 - p["e"], 0.5, p["T"], p["B"], c=p["c"], k=p["k"])
            A = solver_policy_401(ch, p["alpha"], "causal"); I = solver_policy_401(ch, p["alpha"], "iid")
            pl = p9.p5r_plan(ch, p["alpha"])
            C0 = A["C0"]; VA, VI = A["U"], I["U"]
            row = dict(cell=p, status="ok", C0=C0, VA=VA, VI=VI, P5r=pl["cost"], Pi_R=pl["cost"] - VA, Gamma=VA - VI,
                       VOI_A=C0 - VA, Pi_R_share=(pl["cost"] - VA) / (C0 - VA) if C0 - VA > 1e-12 else None,
                       p5r=dict((k, pl[k]) for k in ("choice", "alpha_prime", "a", "risk_causal", "risk_causal_p5", "n_solves")),
                       secs=time.perf_counter() - t0)
        except Exception as e:  # kept
            row = dict(cell=p, status="error", err=repr(e), tb=traceback.format_exc()[-400:], secs=time.perf_counter() - t0)
        fh.write(json.dumps(row) + "\n"); fh.flush(); print(row, flush=True)
