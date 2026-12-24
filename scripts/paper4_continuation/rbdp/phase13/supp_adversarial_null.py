"""Supplement 1: observed first-promotion rates under the worst-case adaptive null, base replay cell (T=32, B=4, alpha=0.1, c=0.01).

On the held-out datasets where the i.i.d.-calibrated filter gate P3 or the myopic gate P4 breaks the adaptive budget (exact worst-case risk
> alpha), each policy runs against the maximising null nu*: at every queried round the challenger wins with probability q = 1/2 if the
policy's continuation risk after Y=1 exceeds that after Y=0, and with probability 0 otherwise (Proposition 2(b)). RB-DP (P7) runs against
the same rule evaluated on its carried risk budgets (w1 > w0). The Monte Carlo first-promotion frequency is reported next to the exact
worst-case risk. Output: results/phase13/supp_adversarial_null.jsonl.
Usage: .venv/bin/python scripts/paper4_continuation/rbdp/phase13/supp_adversarial_null.py [--workers=8] [--nsim=4000]
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import json, math, multiprocessing as mp, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "real_data")); sys.path.insert(0, str(HERE.parent / "iid_failure"))
import run_phase8 as p8  # noqa: E402
OUT = HERE.parents[3] / "docs/paper4_continuation/rbdp/results/phase13/supp_adversarial_null.jsonl"
ALPHA, Q = p8.ALPHA, 0.5


def adv_gate(pol, ch, nsim, rng):
    """MC of an iidlib policy against nu*; also returns the exact causal risk from the same memo."""
    memo = {}
    T = ch.T

    def R(t, n, s):
        if t > T:
            return (0.0, 0.0)
        key = (t, n, s)
        if key in memo:
            return memo[key]
        pi, kap = pol.act(t, n, s)
        ni = nc = 0.0
        if pi >= 1:
            memo[key] = (1.0, 1.0); return memo[key]
        if kap < 1:
            a = R(t + 1, n, pol.step(s, t, n, "n")); ni += (1 - kap) * a[0]; nc += (1 - kap) * a[1]
        if kap > 0:
            r0 = R(t + 1, n - 1, pol.step(s, t, n, 0)); r1 = R(t + 1, n - 1, pol.step(s, t, n, 1))
            ni += kap * 0.5 * (r0[0] + r1[0]); nc += kap * max(r0[1], 0.5 * (r0[1] + r1[1]))
        memo[key] = (pi + (1 - pi) * ni, pi + (1 - pi) * nc)
        return memo[key]

    exact = R(1, ch.B, pol.s0)[1]
    hits = 0
    for _ in range(nsim):
        n, s = ch.B, pol.s0
        for t in range(1, T + 1):
            pi, kap = pol.act(t, n, s)
            if pi >= 1 or (pi > 0 and rng.random() < pi):
                hits += 1; break
            if kap >= 1 or (kap > 0 and rng.random() < kap):
                r0 = R(t + 1, n - 1, pol.step(s, t, n, 0))[1]; r1 = R(t + 1, n - 1, pol.step(s, t, n, 1))[1]
                y = int(rng.random() < (Q if r1 > r0 else 0.0))
                s = pol.step(s, t, n, y); n -= 1
            else:
                s = pol.step(s, t, n, "n")
    return exact, hits / nsim


def adv_solver(S, nm, nsim, rng):
    s, evl, lo = S.sol[nm]
    T, N = S.T, s.N
    hits = 0
    for _ in range(nsim):
        t, n, b, j = 1, S.B, float(s.beta1), lo
        while t <= T:
            dec = evl._decide(t, n, b)
            va, vb = int(dec["pv"][j]), int(dec["nv"][j])
            v = va if va == vb else (vb if rng.random() < (j - va) / (vb - va) else va)
            if v == N and dec["promote_n"]:
                hits += 1; break
            m = dec["mp"]
            if dec["q"] is not None and bool(dec["q"][v]):
                i0 = int(dec["w0"][v]); i1 = min(N, 2 * v - i0)
                y = rng.random() < (Q if i1 > i0 else 0.0)
                n -= 1
                b, j = (float(m.b1[0]), i1) if y else (float(m.b0[0]), i0)
            else:
                b, j = float(m.bn[0]), v
            t += 1
    return hits / nsim


def one(args):
    rec, nsim = args
    t0 = time.perf_counter()
    S = p8.Setup(rec["solver_params"])
    rng = np.random.default_rng(20261224)
    out = dict(id=rec["id"], nsim=nsim)
    for nm in ("P3", "P4"):
        ex, mc = adv_gate(S.pols[nm], S.ch, nsim, rng)
        out[nm] = dict(exact=ex, mc=mc)
    out["P7"] = dict(exact=S.exact["P7"]["risk_causal"], mc=adv_solver(S, "P7", nsim, rng))
    out["secs"] = time.perf_counter() - t0
    return out


if __name__ == "__main__":
    w = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--workers=")), 8))
    nsim = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--nsim=")), 4000))
    lim = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--limit=")), 10**9))
    rp = {r["id"]: r for r in map(json.loads, open(p8.REPLAY)) if r.get("status") == "replayed"}
    cen = [r for r in map(json.loads, open(p8.CENSUS)) if r["id"] in rp]
    brk = [r for r in cen if max(rp[r["id"]]["exact"][k]["risk_causal"] for k in ("P3", "P4")) > ALPHA + 1e-9][:lim]
    print(len(brk), "datasets where P3 or P4 breaks", flush=True)
    done = {json.loads(l)["id"] for l in open(OUT)} if OUT.exists() else set()
    todo = [r for r in brk if r["id"] not in done]
    with mp.Pool(w, maxtasksperchild=1) as pool, open(OUT, "a") as fh:
        for o in pool.imap_unordered(one, [(r, nsim) for r in todo]):
            fh.write(json.dumps(o) + "\n"); fh.flush()
            print(o["id"], {k: (round(o[k]["exact"], 3), round(o[k]["mc"], 3)) for k in ("P3", "P4", "P7")}, "%.0fs" % o["secs"], flush=True)
