"""EVIDENCE_TODO 6.2: RB-DP under the six evidence rules on the 7 configurations not run before (PROTOCOL_WP6.md).

Same datasets, windows, fitted chains, c = 0.01, k = 0, grid 201 as the ablation; each policy is averaged exactly over its
private randomisation on every window (no draws). One dataset-configuration at a time, waiting while memory pressure is above
normal or under 3 GB is available; resumes from the output file. New file only: stageA/stageB are not touched.
Usage: python wp6_fresh.py [--check]     output: results/evidence_work/wp6_fresh.jsonl
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import json
import multiprocessing as mp
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import psutil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(HERE.parent / "evidence_ablation"), str(HERE.parent / "real_data"), str(ROOT / "src")]
import ablation as A  # noqa: E402

DOC = ROOT / "docs/paper4_continuation/rbdp/results"
OUT = DOC / "evidence_work/wp6_fresh.jsonl"
NEW = [(32, 4, 0.05), (32, 6, 0.05), (32, 6, 0.1), (64, 4, 0.05), (64, 4, 0.1), (128, 4, 0.05), (128, 4, 0.1)]


def average(R, sol, xs):
    """(expected cost, P(promote), P(promote with no label), P(promote with no win), expected labels before, expected round)."""
    s, ev, lo = sol
    B, T = R.B, R.T
    live = {(B, float(s.beta1), lo, s.rule.init, False): [float(s.beta1), 1.0, 0.0]}  # -> [belief, prob, prob * cost]
    tot = prom = free = nowin = labels = rounds = 0.0
    for t in range(1, T + 1):
        new, x = {}, xs[t - 1]
        for (n, _, j, z, won), (b, p, pc) in live.items():
            d = ev._decide_z(t, n, b, z)
            va, vb = int(d["pv"][j]), int(d["nv"][j])
            for v, q in [(va, 1.0)] if va == vb else [(va, (vb - j) / (vb - va)), (vb, (j - va) / (vb - va))]:
                if q == 0:
                    continue
                if v == s.N and d["promote_n"]:
                    assert s.rule.allow(z, B - n), "rule violated"
                    tot += q * (pc + p * R.promote(ev, t, n, b, xs))
                    prom += q * p
                    free += q * p * (n == B)
                    nowin += q * p * (not won)
                    labels += q * p * (B - n)
                    rounds += q * p * t
                    continue
                m = d["mp"]
                if d["q"] is not None and bool(d["q"][v]):
                    i0 = int(d["w0"][v])
                    n2, b2 = n - 1, float(m.b1[0] if x else m.b0[0])
                    j2 = min(s.N, 2 * v - i0) if x else i0
                    z2, won2, c = s.rule.step(z, x), won or bool(x), x + R.c
                else:
                    n2, b2, j2, z2, won2, c = n, float(m.bn[0]), v, z, won, x
                a = new.setdefault((n2, round(b2, 12), j2, z2, won2), [b2, 0.0, 0.0])
                a[1] += q * p
                a[2] += q * (pc + p * c)
        live = new
    tot += sum(pc for _, _, pc in live.values())
    return tot, prom, free, nowin, labels, rounds


def one(task):
    rec, (T, B, alpha) = task
    t0 = time.perf_counter()
    W = [[int(v) for v in w] for w in A.windows(rec["id"], T)]
    out = dict(id=rec["id"], T=T, B=B, alpha=alpha, n_windows=len(W), status="replayed" if W else "no full window")
    if not W:
        return out
    R = A.Runner(rec["solver_params"], T, B, alpha)
    out.update(never=[sum(w) for w in W], C0=R.C0, rules={})
    for name in A.E.RULES:
        t1 = time.perf_counter()
        sol, ex = R.solve(A.E.RULES[name](), alpha, "causal")
        ex["solve_secs"] = time.perf_counter() - t1
        cols = list(zip(*(average(R, sol, xs) for xs in W)))
        ex.update(zip(("cost_w", "promoted_w", "no_label_w", "no_win_w", "labels_w", "round_w"),
                      ([float(v) for v in c] for c in cols)))
        ex["cost_model"], ex["cost_w"] = float(ex["cost"]), ex["cost_w"]
        out["rules"][name] = {k: (v if isinstance(v, list) else float(v)) for k, v in ex.items()}
        del sol
        R._pc, R._pm = {}, {}
    out.update(secs=time.perf_counter() - t0)
    return out


def records():
    ids = {json.loads(line)["id"] for line in open(A.p8.REPLAY)}
    return [r for r in A.p9.census_ok() if r["id"] in ids]


def wait():
    while (subprocess.check_output(["sysctl", "-n", "kern.memorystatus_vm_pressure_level"]).strip() != b"1"
           or psutil.virtual_memory().available < 3e9):
        print(time.strftime("%H:%M:%S"), "waiting for memory", flush=True)
        time.sleep(60)


if __name__ == "__main__":
    recs = records()
    if "--check" in sys.argv:  # (32, 4, 0.1) rule U against the exact averages of base_row.jsonl
        ref = {r["id"]: r for r in map(json.loads, open(DOC / "evidence_work/base_row.jsonl"))}
        for rec in recs[:3]:
            r = one((rec, (32, 4, 0.1)))
            d = np.abs(np.array(r["rules"]["U"]["cost_w"]) - ref[rec["id"]]["sparse"]["mean"]).max()
            print(rec["id"], r["n_windows"], "max difference", d, f"{r['secs']:.1f}s",
                  {k: round(float(np.mean(v["cost_w"])), 4) for k, v in r["rules"].items()})
        sys.exit()
    done = {(r["id"], r["T"], r["B"], r["alpha"]) for r in map(json.loads, open(OUT))} if OUT.exists() else set()
    tasks = [(r, c) for c in NEW for r in recs if (r["id"], *c) not in done]
    print(len(tasks), "tasks", flush=True)
    with mp.get_context("spawn").Pool(1, maxtasksperchild=4) as pool, open(OUT, "a") as fh:
        for task in tasks:
            wait()
            r = pool.apply(one, (task,))
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            print(time.strftime("%H:%M:%S"), r["id"], *task[1], r["status"], r["n_windows"], "%.0fs" % r.get("secs", 0), flush=True)
