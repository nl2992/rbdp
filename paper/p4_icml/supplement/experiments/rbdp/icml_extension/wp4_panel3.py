"""R16 / WP4.3 Panel 3: sparse lattice envelope at T in {128, 256}, B in {8, 12, 16}; G = 401 at B = 8."""
import json, os, subprocess, sys, time
from pathlib import Path
import psutil

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp4_panel3.jsonl"
CHILD = r"""
import json, resource, sys, time
from shiftlab.paper4.risk_budget_dp_fast import RBDPConfig
from shiftlab.paper4.risk_budget_dp_sparse import solve
T, B, eta, G = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
t0 = time.perf_counter()
s = solve(RBDPConfig(T=T, B=B, t01=eta, t10=eta, e0=0.2, e1=0.8, alpha=0.1, n_beta=G, mode="causal", lattice_exact=True))
print(json.dumps(dict(U=float(s["U"]), L=float(s["L"]), risk=float(s["risk_causal"]), n_w=int(s.get("n_w", -1)),
                      secs=time.perf_counter() - t0, ru_maxrss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20)))
"""
ENV = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")


def run(T, B, eta, G):
    p = subprocess.Popen([sys.executable, "-c", CHILD, str(T), str(B), str(eta), str(G)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=ENV)
    ps, peak, t0 = psutil.Process(p.pid), 0.0, time.time()
    while p.poll() is None:
        try:
            peak = max(peak, ps.memory_info().rss / 2**20)
        except psutil.Error:
            pass
        st = "memory" if peak > 3072 else "timeout" if time.time() - t0 > 3600 else None
        if st:
            p.kill(); p.wait(); return dict(status=st, peak_mb=peak, secs=time.time() - t0)
        time.sleep(0.2)
    out, err = p.communicate()
    if p.returncode:
        return dict(status="error", err=err[-300:], peak_mb=peak)
    r = json.loads(out.strip().splitlines()[-1]); r.update(status="ok", peak_mb=max(peak, r["ru_maxrss_mb"]))
    return r


jobs = [(T, B, eta, 201) for B in (8, 12, 16) for T in (128, 256) for eta in (0.1, 0.75)] + [(T, 8, eta, 401) for T in (128, 256) for eta in (0.1, 0.75)]
done = {(r["T"], r["B"], r["eta"], r["G"]) for r in map(json.loads, open(OUT))} if OUT.exists() else set()
with open(OUT, "a") as fh:
    for T, B, eta, G in jobs:
        if (T, B, eta, G) in done:
            continue
        r = dict(T=T, B=B, eta=eta, G=G, **run(T, B, eta, G))
        fh.write(json.dumps(r) + "\n"); fh.flush(); print(r, flush=True)
