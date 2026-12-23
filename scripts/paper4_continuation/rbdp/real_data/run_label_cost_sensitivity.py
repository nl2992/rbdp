"""Label-cost sensitivity of the base replay (T=32, B=4, alpha=0.1, k=0): c in {0.05, 0.2} (base c = 0.01).
Reuses run_phase12_robust.py unchanged; writes to a separate file so earlier results are untouched.
Usage: run_label_cost_sensitivity.py run c0.05 [--workers=N] [--subset=N] ; time c0.2"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_phase12_robust as r  # noqa: E402
r.CONFIGS["c0.05"] = (32, 4, 0.05, 0.0, None)
r.CONFIGS["c0.2"] = (32, 4, 0.2, 0.0, None)
r.OUT = r.RES / "label_cost_sensitivity.jsonl"
if __name__ == "__main__":
    a = sys.argv
    w = int(next((x.split("=")[1] for x in a if x.startswith("--workers=")), 8))
    sub = next((int(x.split("=")[1]) for x in a if x.startswith("--subset=")), None)
    if a[1] == "run": r.run(a[2], w, sub)
    elif a[1] == "time": r.timeit(a[2])
