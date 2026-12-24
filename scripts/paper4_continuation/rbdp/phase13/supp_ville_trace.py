"""Supplement 2 (full): path-by-path certificate slack of the e-process gates, cell (T, B) from --T, --B (default the headline 128, 6; alpha=0.1, c=0.01).

For each replayed dataset and each e-process gate at its textbook threshold (HZ, SMT, WSR-aG, WSR-PE, CR-E; schedules front and hmm), the exact
worst-case continuation risk M(t, n, s) (the risk-to-go under the maximising adaptive null, Proposition 2) is computed on every reachable state,
and compared with alpha * E(s), E = exp(z) the gate's evidence (E = 1 before any label). Proposition 2(c) says alpha * E >= M at every state of a valid
gate; the ratio M / (alpha * E) is the share of the certificate that the gate actually uses. RB-DP carries M itself, so its ratio is 1 by construction.
Reported per gate: min over states of alpha*E - M, share of states with ratio < 1/2, occupancy-weighted mean ratio under the maximising null
(exact forward occupancy), root risk M_0 / alpha. Output: results/phase13/supp_ville_trace.jsonl.
Usage: .venv/bin/python scripts/paper4_continuation/rbdp/phase13/supp_ville_trace.py [--workers=8] [--limit=N]
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import json, math, multiprocessing as mp, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "real_data")); sys.path.insert(0, str(HERE.parent / "iid_failure"))
import run_phase8 as p8  # noqa: E402
import comparators as CP  # noqa: E402
from iidlib import Chain  # noqa: E402
TT = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--T=")), 128))
BB = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--B=")), 6))
OUT = HERE.parents[3] / ("docs/paper4_continuation/rbdp/results/phase13/supp_ville_trace_T%d_B%d.jsonl" % (TT, BB))
ALPHA = 0.1
METHODS = ("HZ", "SMT", "WSR-aG", "WSR-PE", "CR-E")


def trace(pol, ch):
    """Exact M on every reachable state, and forward occupancy under the maximising null; returns summary dict."""
    sys.setrecursionlimit(100000)
    memo, T = {}, ch.T

    def R(t, n, s):
        if t > T:
            return 0.0
        key = (t, n, s)
        if key in memo:
            return memo[key][0]
        pi, kap = pol.act(t, n, s)
        if pi >= 1:
            memo[key] = (1.0, None); return 1.0
        nc = 0.0
        if kap < 1:
            nc += (1 - kap) * R(t + 1, n, pol.step(s, t, n, "n"))
        if kap > 0:
            r0 = R(t + 1, n - 1, pol.step(s, t, n, 0)); r1 = R(t + 1, n - 1, pol.step(s, t, n, 1))
            nc += kap * max(r0, 0.5 * (r0 + r1))
        memo[key] = (pi + (1 - pi) * nc, None)
        return memo[key][0]

    m0 = R(1, ch.B, pol.s0)
    # forward occupancy of non-promoted states under nu* (q = 1/2 after Y = 1 iff continuation risk after 1 exceeds after 0)
    occ = {(1, ch.B, pol.s0): 1.0}
    wsum = rsum = 0.0; minslack = math.inf; nst = nlow = 0
    for t in range(1, T + 1):
        nxt = {}
        for (tt, n, s), w in occ.items():
            if tt != t:
                continue
            M = memo[(t, n, s)][0]
            z = pol.z(s); E = math.exp(z) if math.isfinite(z) else 1.0
            E = max(E, 1.0) if not math.isfinite(z) else E
            slack = ALPHA * E - M
            minslack = min(minslack, slack); nst += 1; nlow += (M < 0.5 * ALPHA * E)
            pi, kap = pol.act(t, n, s)
            if pi >= 1:
                continue
            wc = w * (1 - pi)
            ratio = M / (ALPHA * E) if ALPHA * E > 0 else 1.0
            wsum += wc; rsum += wc * min(ratio, 1.0)
            if kap < 1:
                k = (t + 1, n, pol.step(s, t, n, "n")); nxt[k] = nxt.get(k, 0.0) + wc * (1 - kap)
            if kap > 0:
                r0 = R(t + 1, n - 1, pol.step(s, t, n, 0)); r1 = R(t + 1, n - 1, pol.step(s, t, n, 1))
                q = 0.5 if r1 > r0 else 0.0
                for y, py in ((1, q), (0, 1 - q)):
                    if py > 0:
                        k = (t + 1, n - 1, pol.step(s, t, n, y)); nxt[k] = nxt.get(k, 0.0) + wc * kap * py
        occ = {k: v for k, v in occ.items() if k[0] != t}
        occ.update(nxt)
    return dict(root_over_alpha=m0 / ALPHA, min_slack=minslack, states=nst, share_ratio_below_half=nlow / max(nst, 1),
                weighted_mean_ratio=rsum / wsum if wsum > 0 else None)


def one(args):
    rec, = args
    t0 = time.perf_counter()
    sp = rec["solver_params"]
    ch = Chain(sp["t01"], sp["t10"], sp["e0"], sp["e1"], sp["prior1"], TT, BB, 0.01, p8.K_SW)
    out = dict(id=rec["id"])
    for m in METHODS:
        tau, strict = CP.textbook_tau(m, ALPHA)
        for sched in ("front", "hmm"):
            pol = CP.StatGate(ch, m, ALPHA, sched, tau, 1.0, strict=strict)
            out[f"{m}/{sched}"] = trace(pol, ch)
    out["secs"] = time.perf_counter() - t0
    return out


if __name__ == "__main__":
    w = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--workers=")), 8))
    lim = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--limit=")), 10**9))
    rp = {r["id"] for r in map(json.loads, open(p8.REPLAY)) if r.get("status") == "replayed"}
    cen = [r for r in map(json.loads, open(p8.CENSUS)) if r["id"] in rp][:lim]
    done = {json.loads(l)["id"] for l in open(OUT)} if OUT.exists() else set()
    todo = [r for r in cen if r["id"] not in done]
    print(len(todo), "datasets", flush=True)
    with mp.Pool(w, maxtasksperchild=1) as pool, open(OUT, "a") as fh:
        for o in pool.imap_unordered(one, [(r,) for r in todo]):
            fh.write(json.dumps(o) + "\n"); fh.flush()
            print(o["id"], "%.0fs" % o["secs"], {k: round(v["weighted_mean_ratio"] or 0, 3) for k, v in o.items() if "/" in k and k.startswith("HZ")}, flush=True)
