"""R21: structural counts of the sparse solver on the R07 and solved R16 cells."""
import json, os, subprocess, sys, time
from pathlib import Path
import psutil

ROOT = Path(__file__).resolve().parents[4]
D = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension"
OUT = D / "wp4_structure.jsonl"
CHILD = r"""
import json, resource, sys, time
from shiftlab.paper4.risk_budget_dp_fast import RBDPConfig
from shiftlab.paper4.risk_budget_dp_sparse import solve
T, B, eta, G = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
t0 = time.perf_counter()
s = solve(RBDPConfig(T=T, B=B, t01=eta, t10=eta, e0=0.2, e1=0.8, alpha=0.1, n_beta=G, mode="causal", lattice_exact=True))
print(json.dumps(dict(U=float(s["U"]), L=float(s["L"]), n_w=int(s["n_w"]), max_vertices=int(s["max_vertices"]),
                      n_pre_nodes=int(s["n_pre_nodes"]), n_post_nodes=int(s["n_post_nodes"]), secs=time.perf_counter() - t0,
                      ru_maxrss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20)))
"""
ENV = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")


def run(T, B, eta, G):
    p = subprocess.Popen([sys.executable, "-c", CHILD, str(T), str(B), str(eta), str(G)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=ENV)
    ps, peak, t0 = psutil.Process(p.pid), 0.0, time.time()
    while p.poll() is None:
        try:
            peak = max(peak, ps.memory_info().rss / 2**20)
        except psutil.Error:
            pass
        st = "memory" if peak > 3072 else "timeout" if time.time() - t0 > 600 else None
        if st:
            p.kill(); p.wait(); return dict(status=st, peak_mb=peak)
        time.sleep(0.1)
    out, err = p.communicate()
    if p.returncode:
        return dict(status="error", err=err[-300:])
    r = json.loads(out.strip().splitlines()[-1]); r.update(status="ok", peak_mb=max(peak, r["ru_maxrss_mb"]))
    return r


ref = {}
for l in open(D / "wp4_panel2.jsonl"):
    r = json.loads(l)
    if r["solver"] == "sparse" and r["status"] == "ok":
        ref[(r["T"], r["B"], r["eta"], 201)] = (r["U"], r["L"], "R07")
for l in open(D / "wp4_panel3.jsonl"):
    r = json.loads(l)
    if r["status"] == "ok":
        ref[(r["T"], r["B"], r["eta"], r["G"])] = (r["U"], r["L"], "R16")
done = {(r["T"], r["B"], r["eta"], r["G"]) for r in map(json.loads, open(OUT))} if OUT.exists() else set()
with open(OUT, "a") as fh:
    for key in sorted(ref, key=lambda k: (k[1], k[0])):
        if key in done:
            continue
        T, B, eta, G = key
        r = dict(T=T, B=B, eta=eta, G=G, source=ref[key][2], **run(T, B, eta, G))
        if r["status"] == "ok":
            r.update(dU=abs(r["U"] - ref[key][0]), dL=abs(r["L"] - ref[key][1]))
        fh.write(json.dumps(r) + "\n"); fh.flush()
