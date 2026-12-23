"""WP6.6-6.8: explicit finite-horizon lower bound on Delta_1 against the exact certified gaps of the existing sweep.

Bound (from (E.10) and thm:evidence2(1), under (E.8)): for even L with r^L <= 1-r and T >= B L + 1,
    Delta_1(T) >= alpha [B v1 (1 - r^L)^2 - A_1],  A_1 = (B-1) v1 + G1.
T*(B, r, g) is the smallest B L + 1 at which this bound is positive. The sweep is development evidence (not fresh).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
rows = [json.loads(l) for l in open(ROOT / "scripts/paper4_continuation/rbdp/evidence_gap_v2/results/sweep.jsonl")]


def fb(T, B, r, g, alpha):
    v1 = g * r / (2 * (1 - r)); G1 = r * g * r / (1 - r * r); A1 = (B - 1) * v1 + G1  # noqa: E702
    best, L = None, 2
    while B * L + 1 <= T:
        if r**L <= 1 - r:
            b = alpha * (B * v1 * (1 - r**L) ** 2 - A1)
            best = b if best is None else max(best, b)
        L += 2
    return best


def tstar(B, r, g):
    v1 = g * r / (2 * (1 - r)); G1 = r * g * r / (1 - r * r); A1 = (B - 1) * v1 + G1  # noqa: E702
    L = 2
    while L < 400:
        if r**L <= 1 - r and B * v1 * (1 - r**L) ** 2 - A1 > 0:
            return B * L + 1
        L += 2
    return None


out = {"cells_in_E8": 0, "with_bound": 0, "violations": [], "ratio_bound_to_gap": [], "tstar": {}}
for x in rows:
    B, r, g, al, T = x["B"], x["r"], x["g"], x["alpha"], x["T"]
    if not (B == 1 or (B - 2) * g * r * (1 + r) <= 1 - 3 * r * r) or "BAR1" not in x["ev"]:
        continue
    out["cells_in_E8"] += 1
    b = fb(T, B, r, g, al)
    if b is None:
        continue
    out["with_bound"] += 1
    lo = x["ev"]["BAR1"]["gap_lo"]
    if lo < b - 1e-9:
        out["violations"].append(dict(B=B, r=r, g=g, alpha=al, T=T, bound=b, gap_lo=lo))
    lim = al * g * r / (2 * (1 + r))
    if b > 0:
        out["ratio_bound_to_gap"].append(b / max(lo, 1e-300))
    out["tstar"][f"B{B}_r{r}_g{g}"] = tstar(B, r, g)
rb = sorted(out["ratio_bound_to_gap"])
print({"cells_in_E8": out["cells_in_E8"], "with_bound": out["with_bound"], "violations": len(out["violations"]),
       "positive_bounds": len(rb), "ratio_min_med_max": (rb[0], rb[len(rb) // 2], rb[-1]) if rb else None})
for B in (2, 4, 8):
    for r in (0.05, 0.2, 0.4):
        print("T* B=%d r=%.2f g=0.5:" % (B, r), tstar(B, r, 0.5))
json.dump(out, open(ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp6_finiteT.json", "w"), indent=1)
