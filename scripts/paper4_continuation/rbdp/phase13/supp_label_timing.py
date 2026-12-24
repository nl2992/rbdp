"""Supplement 3: where labels are bought and when promotion happens, T = 128, B = 6, alpha = 0.1 (fitted-model expectations).

For each dataset of the Stage 4 headline configuration, RB-DP (P7) is solved with the sparse lattice-exact solver and executed on
N_SIM windows simulated from the fitted chain; each published method is its fit-selected variant (paper_numbers.pick) with the exact
fitted-model labels, promotion probability and mean promotion round already stored in stage4.jsonl. Per-dataset results are written to
results/phase13/supp_label_timing.jsonl; summarise with supp_label_timing_summary.py.
Usage: .venv/bin/python scripts/paper4_continuation/rbdp/phase13/supp_label_timing.py [--workers=8] [--nsim=300]
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import json, multiprocessing as mp, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stage4 as S4  # noqa: E402
from paper_numbers import GROUPS, pick  # noqa: E402
R, p8 = S4.R, S4.p8
CFG = (128, 6, 0.1)
OUT = R.RES / "supp_label_timing.jsonl"


def run_p7(S, xs, rng):
    """Instrumented copy of Setup.run_solver: (labels used before promotion or by the end, promotion round or None, labels before promotion)."""
    s, evl, lo = S.sol["P7"]
    T, N = S.T, s.N
    t, n, b, j, used = 1, S.B, float(s.beta1), lo, 0
    while t <= T:
        dec = evl._decide(t, n, b)
        va, vb = int(dec["pv"][j]), int(dec["nv"][j])
        v = va if va == vb else (vb if rng.random() < (j - va) / (vb - va) else va)
        x = int(xs[t - 1])
        if v == N and dec["promote_n"]:
            return used, t, used
        m = dec["mp"]
        if dec["q"] is not None and bool(dec["q"][v]):
            i0 = int(dec["w0"][v]); i1 = min(N, 2 * v - i0)
            n -= 1; used += 1
            b, j = (float(m.b1[0]), i1) if x else (float(m.b0[0]), i0)
        else:
            b, j = float(m.bn[0]), v
        t += 1
    return used, None, used


def one(args):
    rec, nsim = args
    t0 = time.perf_counter()
    sp = rec["solver_params"]
    S = S4.Setup4(sp, *CFG)

    W = p8.simulate_windows(S.ch.__dict__, S.T, nsim, R.SEED)
    rng = np.random.default_rng(R.SEED + 7)
    labs, rounds, pre = [], [], []
    for xs in W:
        l, rd, u = run_p7(S, xs, rng)
        labs.append(l); rounds.append(rd); pre.append(u)
    prom = [r for r in rounds if r is not None]
    return dict(id=rec["id"], nsim=nsim, p7_labels=float(np.mean(labs)), p7_promote=len(prom) / nsim,
                p7_mean_round=float(np.mean(prom)) if prom else None,
                p7_prom_before_label=float(np.mean([1.0 if (r is not None and u == 0) else 0.0 for r, u in zip(rounds, pre)])),
                secs=time.perf_counter() - t0)


if __name__ == "__main__":
    w = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--workers=")), 8))
    nsim = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--nsim=")), 300))
    lim = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--limit=")), 10**9))
    ids = {r["id"] for r in map(json.loads, open(R.RES / "stage4.jsonl")) if (r["T"], r["B"], r["alpha"]) == CFG and r["status"] == "replayed"}
    recs = [r for r in S4.p11.census_ok() if r["id"] in ids][:lim]
    done = {json.loads(l)["id"] for l in open(OUT)} if OUT.exists() else set()
    recs = [r for r in recs if r["id"] not in done]
    print(len(recs), "datasets", flush=True)
    with mp.Pool(w, maxtasksperchild=1) as pool, open(OUT, "a") as fh:
        for o in pool.imap_unordered(one, [(r, nsim) for r in recs]):
            fh.write(json.dumps(o) + "\n"); fh.flush()
            print(o["id"], "%.1fs" % o["secs"], "labels %.2f promote %.3f" % (o["p7_labels"], o["p7_promote"]), flush=True)
