"""EVIDENCE_TODO 3.3: time, memory, |Z| and U - L of the evidence-constrained solver, one process per run.

Fixed before the first run: rules U, E1, W1, M2, LW, G and L3 (8 states: the last three labels; promote when at least two
of them are wins and three labels are out); chains of atlas_v2/elec2, screen100/FOREX_eurusd-hour-Close and
sprint_fresh/metro; (T, B) = (64, 6) and (128, 6); alpha = 0.1; c = 0.01, k = 0, n_beta = 201. Stops at memory pressure 2.
Usage: python automaton_cost.py    (resumes; results/evidence_work/automaton_cost.{jsonl,md})
"""
import json
import os
import resource
import subprocess
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
RES = ROOT / "docs/paper4_continuation/rbdp/results/evidence_work"
OUT = RES / "automaton_cost.jsonl"
IDS = ["atlas_v2/elec2", "screen100/FOREX_eurusd-hour-Close", "sprint_fresh/metro"]
CELLS, RULES, ALPHA = [(64, 6), (128, 6)], ["U", "E1", "W1", "M2", "LW", "G", "L3"], 0.1


def child(cid, T, B, name):
    sys.path[:0] = [str(HERE.parent / "real_data"), str(ROOT / "src")]
    import run_phase9 as p9
    from shiftlab.paper4 import risk_budget_dp_evidence as E
    from shiftlab.paper4.risk_budget_dp_fast import RBDPConfig

    sp = next(r for r in p9.census_ok() if r["id"] == cid)["solver_params"]
    rule = E.RULES[name]() if name != "L3" else E.EvidenceRule(
        "L3", 0, lambda z, y: (2 * z + y) % 8, lambda z, used: used >= 3 and bin(z).count("1") >= 2)
    cfg = RBDPConfig(T=T, B=B, t01=sp["t01"], t10=sp["t10"], e0=sp["e0"], e1=sp["e1"], prior1=sp["prior1"], c=0.01, k=0.0,
                     alpha=ALPHA, n_beta=201, mode="causal", lattice_exact=True, compute_lower=False)
    r = E.solve(cfg, rule)
    r.update(id=cid, T=T, B=B, peak_gb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**30)  # bytes on macOS
    print(json.dumps(r))


def summarize(rows):
    key = {(r["id"], r["T"], r["B"], r["rule"]): r for r in rows}
    L = ["# Cost of the evidence automaton (EVIDENCE_TODO 3.3)", "",
         "Ratios are to rule U on the same chain and cell; median (max) over the three chains. One run each, one thread.", "",
         "| T | B | rule | largest \\|Z\\| | time s | time / U | peak GB | memory / U | max U - L |", "|" + "---|" * 9]
    med = lambda x: sorted(x)[len(x) // 2]  # noqa: E731
    for T, B in CELLS:
        for name in RULES:
            rs = [key[(i, T, B, name)] for i in IDS if (i, T, B, name) in key]
            if len(rs) < len(IDS):
                continue
            tr = [r["time_total"] / key[(r["id"], T, B, "U")]["time_total"] for r in rs]
            mr = [r["peak_gb"] / key[(r["id"], T, B, "U")]["peak_gb"] for r in rs]
            L.append(f"| {T} | {B} | {name} | {max(max(r['n_states_z']) for r in rs)} | {med([r['time_total'] for r in rs]):.1f} | "
                     f"{med(tr):.2f} ({max(tr):.2f}) | {med([r['peak_gb'] for r in rs]):.2f} | {med(mr):.2f} ({max(mr):.2f}) | "
                     f"{max(r['U'] - r['L'] for r in rs):.1e} |")
    (RES / "automaton_cost.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        child(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
        sys.exit()
    rows = [json.loads(x) for x in open(OUT)] if OUT.exists() else []
    done = {(r["id"], r["T"], r["B"], r["rule"]) for r in rows}
    for T, B in CELLS:
        for cid in IDS:
            for name in RULES:
                if (cid, T, B, name) in done:
                    continue
                if subprocess.check_output(["sysctl", "-n", "kern.memorystatus_vm_pressure_level"]).strip() != b"1":
                    sys.exit("stopped: memory pressure")
                p = subprocess.run([sys.executable, __file__, cid, str(T), str(B), name], capture_output=True, text=True)
                if p.returncode:
                    sys.exit(p.stderr[-2000:])
                r = json.loads(p.stdout.splitlines()[-1])
                rows.append(r)
                with open(OUT, "a") as fh:
                    fh.write(json.dumps(r) + "\n")
                print(T, B, cid, name, f"{r['time_total']:.1f}s {r['peak_gb']:.2f}GB", flush=True)
    summarize(rows)
