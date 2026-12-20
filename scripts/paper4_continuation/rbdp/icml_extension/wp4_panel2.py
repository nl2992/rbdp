"""R07 / WP4.2 Panel 2: matched accuracy at T <= 128, B <= 8 (dense, sparse, uniform grids, refine-until-certified, LP at T = 16)."""
import itertools, json, os, subprocess, sys, time
from pathlib import Path
import psutil

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp4_panel2.jsonl"
CHILD = r"""
import json, resource, sys, time
sys.path.insert(0, sys.argv[1])
kind, T, B, eta, K = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
t0 = time.perf_counter()
if kind == "LP":
    import exact_lp as X
    r = dict(U=float(X.solve_lp(X.Model(T, B, eta, eta, 0.2, 0.8), 0.1, X.ALLOW["U"])))
else:
    from shiftlab.paper4.risk_budget_dp_fast import RBDPConfig, solve as dense
    from shiftlab.paper4.risk_budget_dp_sparse import solve as sparse
    lat = kind in ("dense", "sparse", "B0")
    cfg = RBDPConfig(T=T, B=0 if kind == "B0" else B, t01=eta, t10=eta, e0=0.2, e1=0.8, alpha=0.1, n_beta=201, mode="causal",
                     lattice_exact=lat, w_step_div=K if not lat else 20)
    s = (sparse if kind == "sparse" else dense)(cfg)
    r = dict(U=float(s["U"]), L=float(s["L"]), risk=float(s["risk_causal"]), n_w=int(s.get("n_w", -1)))
r["secs"] = time.perf_counter() - t0
r["ru_maxrss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 * 1024 if sys.platform == "darwin" else 1024)
print(json.dumps(r))
"""
LPDIR = str(ROOT / "scripts/paper4_continuation/rbdp/evidence_gap_v2")
ENV = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
CAP_S, CAP_MB = 600, 2048


def run(kind, T, B, eta, K=0):
    p = subprocess.Popen([sys.executable, "-c", CHILD, LPDIR, kind, str(T), str(B), str(eta), str(K)],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=ENV)
    ps, peak, t0, status = psutil.Process(p.pid), 0.0, time.time(), None
    while p.poll() is None:
        try:
            peak = max(peak, ps.memory_info().rss / 2**20)
        except psutil.Error:
            pass
        if peak > CAP_MB:
            status = "memory"
        elif time.time() - t0 > CAP_S:
            status = "timeout"
        if status:
            p.kill(); p.wait()
            return dict(status=status, peak_mb=peak, secs=time.time() - t0)
        time.sleep(0.2)
    out, err = p.communicate()
    if p.returncode:
        return dict(status="error", err=err[-300:], peak_mb=peak)
    r = json.loads(out.strip().splitlines()[-1])
    r.update(status="ok", peak_mb=max(peak, r["ru_maxrss_mb"]))
    return r


cells = [(T, B, eta) for T in (16, 32, 64, 128) for B in (2, 4, 6, 8) for eta in (0.1, 0.5, 0.75)]
done = {(r["T"], r["B"], r["eta"], r["solver"], r["K"]) for r in map(json.loads, open(OUT))} if OUT.exists() else set()
with open(OUT, "a") as fh:
    def emit(rec):
        fh.write(json.dumps(rec) + "\n"); fh.flush(); print(rec, flush=True)
    for T, B, eta in cells:
        jobs = [("B0", 0), ("sparse", 0), ("dense", 0), ("grid", 10), ("grid", 50)] + ([("LP", 0)] if T == 16 else [])
        for kind, K in jobs:
            if (T, B, eta, kind, K) not in done:
                emit(dict(T=T, B=B, eta=eta, solver=kind, K=K, **run(kind, T, B, eta, K)))
        if (T, B, eta, "refine", 0) not in done:
            seq, K = [], 2
            while K <= 64:
                r = run("grid", T, B, eta, K); r["K"] = K; seq.append(r)
                if r["status"] != "ok" or r["U"] - r["L"] <= 1e-3:
                    break
                K *= 2
            last = seq[-1]
            emit(dict(T=T, B=B, eta=eta, solver="refine", K=last["K"], seq=seq, status=last["status"],
                      secs=sum(x.get("secs", 0) for x in seq), peak_mb=max(x.get("peak_mb", 0) for x in seq),
                      U=last.get("U"), L=last.get("L"), risk=last.get("risk")))
