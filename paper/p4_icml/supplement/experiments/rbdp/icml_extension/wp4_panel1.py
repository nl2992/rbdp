"""R06 / WP4.1 Panel 1: correctness of dense, sparse and uniform-grid RB-DP against the sequence-form LP (T <= 16, B <= 4)."""
import itertools, json, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp4_panel1.jsonl"
CHILD = r"""
import json, resource, sys, time
sys.path.insert(0, sys.argv[1])
kind, T, B, a, eta, K = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7])
t0 = time.perf_counter()
if kind == "LP":
    import exact_lp as X
    r = dict(V=float(X.solve_lp(X.Model(T, B, eta, eta, 0.2, 0.8), a, X.ALLOW["U"])))
else:
    from shiftlab.paper4.risk_budget_dp_fast import RBDPConfig, solve as dense
    from shiftlab.paper4.risk_budget_dp_sparse import solve as sparse
    cfg = RBDPConfig(T=T, B=B, t01=eta, t10=eta, e0=0.2, e1=0.8, alpha=a, n_beta=201, mode="causal",
                     lattice_exact=kind in ("dense", "sparse"), w_step_div=K if kind == "grid" else 20)
    s = (sparse if kind == "sparse" else dense)(cfg)
    r = dict(U=float(s["U"]), L=float(s["L"]), risk=float(s["risk_causal"]), n_w=int(s.get("n_w", -1)))
r["secs"] = time.perf_counter() - t0
r["peak_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 * 1024 if sys.platform == "darwin" else 1024)
print(json.dumps(r))
"""
LPDIR = str(ROOT / "scripts/paper4_continuation/rbdp/evidence_gap_v2")
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
cells = [(T, B, a, eta) for T in (4, 8, 12, 16) for B in (1, 2, 3, 4) if B <= T for a in (0.05, 0.1) for eta in (0.1, 0.5, 0.75)]
solvers = [("LP", 0), ("dense", 0), ("sparse", 0), ("grid", 2), ("grid", 10), ("grid", 50)]
done = set()
if OUT.exists():
    done = {(r["T"], r["B"], r["alpha"], r["eta"], r["solver"], r["K"]) for r in map(json.loads, open(OUT))}
with open(OUT, "a") as fh:
    for (T, B, a, eta), (kind, K) in itertools.product(cells, solvers):
        if (T, B, a, eta, kind, K) in done:
            continue
        rec = dict(T=T, B=B, alpha=a, eta=eta, solver=kind, K=K)
        try:
            p = subprocess.run([sys.executable, "-c", CHILD, LPDIR, kind, str(T), str(B), str(a), str(eta), str(K)],
                               capture_output=True, text=True, env=env, timeout=300)
            if p.returncode:
                rec.update(status="error", err=p.stderr[-300:])
            else:
                rec.update(status="ok", **json.loads(p.stdout.strip().splitlines()[-1]))
        except subprocess.TimeoutExpired:
            rec.update(status="timeout")
        fh.write(json.dumps(rec) + "\n"); fh.flush()
        print(rec, flush=True)
