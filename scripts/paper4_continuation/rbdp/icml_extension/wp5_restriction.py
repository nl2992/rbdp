"""R09: restriction price at larger B, T, split by comparator schedule (all / fixed front+hmm / opt)."""
import json, os, subprocess, sys, time
from pathlib import Path
import psutil

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension" / os.environ.get("R09_OUT", "wp5_restriction.jsonl")
CAP_MB, CAP_S = float(os.environ.get("R09_CAP_MB", 2048)), float(os.environ.get("R09_CAP_S", 3600))
CHILD = r"""
import os, sys, json, time
sys.path.insert(0, sys.argv[1])
import comparators as C, run_phase13 as R
from shiftlab.paper4.risk_budget_dp_sparse import solve
from shiftlab.paper4.risk_budget_dp_fast import RBDPConfig
eta, T, B = float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
t0 = time.perf_counter()
kw = dict(T=T, B=B, t01=eta, t10=eta, e0=0.1, e1=0.9, prior1=0.5, c=0.01, k=0.0, alpha=0.1, n_beta=401, lattice_exact=True)
rA, rI = solve(RBDPConfig(mode="causal", **kw)), solve(RBDPConfig(mode="iid", **kw))
ch = C.Chain(eta, eta, 0.1, 0.9, 0.5, T, B, 0.01, 0.0)
v = R.variants(ch, C.Post(ch), 0.1)
print(json.dumps(dict(C0=ch.C0(), VA=rA["U"], LA=rA["L"], riskA=rA["risk_causal"], VI=rI["U"],
                      variants={n: dict(cost=x["cost"], risk=x["risk_causal"]) for n, x in v.items()}, secs=time.perf_counter() - t0)))
"""
ENV = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
P13 = str(ROOT / "scripts/paper4_continuation/rbdp/phase13")


def run(eta, T, B):
    p = subprocess.Popen([sys.executable, "-c", CHILD, P13, str(eta), str(T), str(B)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=ENV)
    ps, peak, t0 = psutil.Process(p.pid), 0.0, time.time()
    while p.poll() is None:
        try:
            peak = max(peak, ps.memory_info().rss / 2**20)
        except psutil.Error:
            pass
        st = "memory" if peak > CAP_MB else "timeout" if time.time() - t0 > CAP_S else None
        if st:
            p.kill(); p.wait(); return dict(status=st, peak_mb=peak)
        time.sleep(0.5)
    out, err = p.communicate()
    if p.returncode:
        return dict(status="error", err=err[-300:], peak_mb=peak)
    r = json.loads(out.strip().splitlines()[-1]); r.update(status="ok", peak_mb=peak)
    safe = {n: x["cost"] for n, x in r["variants"].items() if x["risk"] <= 0.1 + 1e-12}
    voi = r["C0"] - r["VI"]
    for tag, f in (("all", lambda n: True), ("fixed", lambda n: n.split("/")[1] in ("front", "hmm")), ("opt", lambda n: n.split("/")[1] == "opt")):
        m = min((c for n, c in safe.items() if f(n)), default=None)
        r[f"DeltaG_{tag}"] = None if m is None else m - r["VA"]
        r[f"DeltaG_{tag}_share"] = None if m is None or voi <= 1e-12 else (m - r["VA"]) / voi
    r["Gamma_share"] = (r["VA"] - r["VI"]) / voi if voi > 1e-12 else 0.0
    return r


done = {(r["eta"], r["T"], r["B"]) for r in map(json.loads, open(OUT))} if OUT.exists() else set()
with open(OUT, "a") as fh:
    for T, B in ((64, 6), (64, 8), (128, 4), (128, 6), (128, 8)):
        for eta in (0.75, 0.9):
            if (eta, T, B) in done:
                continue
            r = dict(eta=eta, T=T, B=B, **run(eta, T, B))
            fh.write(json.dumps(r) + "\n"); fh.flush()
            print({k: (round(x, 4) if isinstance(x, float) else x) for k, x in r.items() if k != "variants"}, flush=True)
