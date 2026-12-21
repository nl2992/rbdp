"""R08 / WP5: single-factor sweeps of Gamma = V_A - V_I and Delta_G = V_G - V_A (exact in-model)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import json, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts/paper4_continuation/rbdp/phase13"))
import comparators as C  # noqa: E402
import run_phase13 as R  # noqa: E402
from shiftlab.paper4.risk_budget_dp_fast import RBDPConfig, solve  # noqa: E402

OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp5_sweeps.jsonl"
BASE = dict(eta=0.75, e=0.1, B=4, T=32, alpha=0.1, c=0.01, k=0.0)
SWEEP = dict(eta=[0.1, 0.25, 0.5, 2 / 3, 0.75, 0.9], e=[0.05, 0.1, 0.2, 0.3], B=[1, 2, 4, 6], T=[16, 32, 64],
             alpha=[0.05, 0.1, 0.2], c=[0.0, 0.01, 0.05], k=[0.0, 0.05])
GROUPS = {"HZ": ("HZ",), "CR": ("CR-EB", "CR-EB2", "CR-E"), "WSR": ("WSR-aG", "WSR-PE"), "SMT": ("SMT",)}


def cells():
    seen = []
    for f, vals in SWEEP.items():
        for v in vals:
            p = dict(BASE, **{f: v})
            if p not in seen:
                seen.append(p)
    return seen


def one(p):
    t0 = time.perf_counter()
    kw = dict(T=p["T"], B=p["B"], t01=p["eta"], t10=p["eta"], e0=p["e"], e1=1 - p["e"], prior1=0.5, c=p["c"], k=p["k"],
              alpha=p["alpha"], n_beta=401, lattice_exact=True)
    rA, rI = solve(RBDPConfig(mode="causal", **kw)), solve(RBDPConfig(mode="iid", **kw))
    ch = C.Chain(p["eta"], p["eta"], p["e"], 1 - p["e"], 0.5, p["T"], p["B"], p["c"], p["k"])
    v = R.variants(ch, C.Post(ch), p["alpha"])
    safe = {n: x["cost"] for n, x in v.items() if x["risk_causal"] <= p["alpha"] + 1e-12}
    fam = {g: min((c for n, c in safe.items() if n.split("/")[0] in grp), default=None) for g, grp in GROUPS.items()}
    C0 = ch.C0()
    VI, VA, VG = rI["U"], rA["U"], min(safe.values())
    voi = C0 - VI
    return dict(p, C0=C0, VI=VI, VA=VA, VG=VG, LA=rA["L"], riskA=rA["risk_causal"], LI=rI["L"], fam=fam,
                Gamma=VA - VI, DeltaG=VG - VA, Gamma_share=(VA - VI) / voi if voi > 1e-12 else 0.0,
                DeltaG_share=(VG - VA) / voi if voi > 1e-12 else 0.0, n_safe=len(safe), secs=time.perf_counter() - t0)


if __name__ == "__main__":
    done = [json.loads(l) for l in open(OUT)] if OUT.exists() else []
    keys = [{k: r[k] for k in BASE} for r in done]
    with open(OUT, "a") as fh:
        for p in cells():
            if p in keys:
                continue
            try:
                r = one(p)
            except Exception as e:  # kept
                r = dict(p, status="error", err=repr(e)[:300])
            fh.write(json.dumps(r) + "\n"); fh.flush()
            print({k: (round(x, 4) if isinstance(x, float) else x) for k, x in r.items() if k != "fam"}, flush=True)
