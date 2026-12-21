"""WP6 item 6.3 (Question B): the Phase 13 comparators under the same evidence rule as RB-DP, on the 7 new configurations.

Reuses evidence_ablation/masked_comparators.py (same methods, calibration and fitted-cost selection) and writes only to
results/evidence_work/wp6_b.jsonl (append-only, resumable, one row per dataset, rule part and configuration).
Usage: wp6_b.py --pilot=RULE@PART:T,B,alpha:N     time N datasets (one process, prints seconds and peak memory)
       wp6_b.py --run=RULE@PART:T,B,alpha[;...]   run all datasets of those configurations, ONE worker, memory check
"""
import json
import resource
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "evidence_ablation"))
import numpy as np  # noqa: E402
import masked_comparators as mc  # noqa: E402

A = mc.A
OUT = A.RES.parent / "evidence_work" / "wp6_b.jsonl"
opt = lambda k: next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{k}=")), None)  # noqa: E731


def parse(spec):
    rule, cfg = spec.split(":")[:2]
    T, B, al = cfg.split(",")
    return rule, (int(T), int(B), float(al))


def pressure():
    return int(subprocess.check_output(["sysctl", "-n", "kern.memorystatus_vm_pressure_level"]).strip())


NSEED = 20  # PROTOCOL_WP6.md: 20 seeds for comparators that cannot be averaged exactly; window w, seed s uses SEED + w + 1000 * s


def one20(task):
    """masked_comparators.one with the realised cost averaged over NSEED randomisation seeds; part X = P5r and mSPRT under the rule."""
    rec, rname, (T, B, alpha) = task
    rname, _, part = rname.partition("@")
    if part != "X":
        return mc.one(task) if NSEED == 1 else one_seeds(rec, rname, part, T, B, alpha)
    return one_x(rec, rname, T, B, alpha)


def one_seeds(rec, rname, part, T, B, alpha):
    t0 = time.perf_counter()
    W = A.windows(rec["id"], T)
    out = dict(id=rec["id"], rule=rname, part=part, T=T, B=B, alpha=alpha, n_windows=len(W), nseed=NSEED)
    if not W:
        out["status"] = "no full window"
        return out
    R = A.Runner(rec["solver_params"], T, B, alpha)
    R.post = mc.C.Post(R.ch)
    rule = mc.E.RULES[rname]()
    methods = {"H": ("HZ",), "T": tuple(m for m in mc.C.METHODS if m != "HZ")}[part]
    exact, cost = {}, {}
    for nm, pol, a, ex in mc.variants(R.ch, R.post, alpha, rule, methods):
        exact[nm] = ex
        if ex["risk_causal"] <= alpha + mc.TOL:
            cost[nm] = [float(np.mean([mc.run13(R, pol, a, xs, np.random.default_rng(mc.SEED + w + 1000 * s)) for s in range(NSEED)]))
                        for w, xs in enumerate(W)]
    out.update(status="replayed", exact=exact, cost=cost, secs=time.perf_counter() - t0)
    return out


def one_x(rec, rname, T, B, alpha):
    t0 = time.perf_counter()
    W = A.windows(rec["id"], T)
    out = dict(id=rec["id"], rule=rname, part="X", T=T, B=B, alpha=alpha, n_windows=len(W), nseed=NSEED)
    if not W:
        out["status"] = "no full window"
        return out
    R = A.Runner(rec["solver_params"], T, B, alpha)
    cost = {}
    for add, name in ((R.add_p5r, rname), (R.add_msprt, rname)):
        before = set(R.run_of)
        add(name)
        (nm,) = set(R.run_of) - before
        cost[nm] = [float(np.mean([R.run_of[nm]([int(v) for v in xs], mc.SEED + w + 1000 * s)[0] for s in range(NSEED)])) for w, xs in enumerate(W)]
        R.run_of[nm] = None
        R._pc, R._pm = {}, {}
    out.update(status="replayed", C0=R.C0, exact=R.exact, cost=cost, secs=time.perf_counter() - t0)
    return out


ids = {json.loads(line)["id"] for line in open(A.p8.REPLAY)}
recs = [r for r in A.p9.census_ok() if r["id"] in ids]
if opt("pilot"):
    rule, cfg = parse(opt("pilot"))
    n = int(opt("pilot").split(":")[2])
    for rec in recs[10:10 + n]:
        r = one20((rec, rule, cfg))
        print(rule, cfg, rec["id"], r["n_windows"], "%.0fs" % r.get("secs", 0),
              "peak %.0f MB" % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20), flush=True)
elif opt("run"):
    done = {(r["id"], r["rule"], r["part"], r["T"], r["B"], r["alpha"]) for r in map(json.loads, open(OUT))} if OUT.exists() else set()
    with open(OUT, "a") as fh:
        for spec in opt("run").split(";"):
            rule, cfg = parse(spec)
            nm, _, part = rule.partition("@")
            todo = [r for r in recs if (r["id"], nm, part, *cfg) not in done]
            print(spec, len(todo), "todo", flush=True)
            for rec in todo:
                while pressure() > 1:
                    time.sleep(60)
                r = one20((rec, rule, cfg))
                fh.write(json.dumps(r) + "\n")
                fh.flush()
                print(time.strftime("%H:%M:%S"), rec["id"], rule, *cfg, r["status"], "%.0fs" % r.get("secs", 0), flush=True)
