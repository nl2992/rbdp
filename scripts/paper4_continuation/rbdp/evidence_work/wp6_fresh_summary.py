"""Question A of PROTOCOL_WP6.md on the 7 new configurations (wp6_fresh.jsonl). Writes results/evidence_work/wp6_fresh.md.

Nearly free for a configuration: W1's pooled increase over U is at most 1% of U's saving over never-promote and the upper
95% bound of the increase is at most 3% of it. Success: at least 6 of the 7. Bootstrap: 4,000 resamples, seed 20261119,
clustered by dataset; by source family (phase14/concentration.py's rule) as a check.
"""
import json
import re
from pathlib import Path

import numpy as np

RES = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/evidence_work"
ROWS = [r for r in map(json.loads, open(RES / "wp6_fresh.jsonl")) if r["status"] == "replayed"]
CFG = [(32, 4, 0.05), (32, 6, 0.05), (32, 6, 0.1), (64, 4, 0.05), (64, 4, 0.1), (128, 4, 0.05), (128, 4, 0.1)]
RULES = ["U", "E1", "W1", "M2", "LW", "G"]


def family(i):
    n = i.split("/")[1]
    return re.match(r"[A-Za-z]+", n)[0] if i.startswith("screen100") else n


def boot(ids, d, key):
    groups = {}
    for i, v in zip(ids, d):
        g = groups.setdefault(key(i), [0.0, 0])
        g[0] += v.sum()
        g[1] += len(v)
    s, m = np.array(list(groups.values())).T
    ix = np.random.default_rng(20261119).integers(0, len(s), (4000, len(s)))
    return np.percentile(s[ix].sum(1) / m[ix].sum(1), [2.5, 97.5])


L = ["# WP6: the seven new configurations (PROTOCOL_WP6.md, Question A)", "",
     "Held-out cost per window, each policy averaged exactly over its randomisation. \"% of saving\" is relative to U's saving",
     "over never-promote. Intervals are 95%, dataset-clustered; the last column is the upper bound clustering by source family.", "",
     "## W1 (primary) minus U", "",
     "| T | B | alpha | datasets | windows | U saving | W1 - U [95% CI] | % of saving | upper, % | equal-weighted | family upper, % | nearly free |",
     "|" + "---|" * 12]
M = ["", "## All rules", "",
     "| T | B | alpha | rule | minus U [95% CI] | upper, % of saving | P(promote) | promotions with no label | with no win | labels before "
     "| round | max U - L | max risk/alpha |", "|" + "---|" * 13]
passed = 0
for c in CFG:
    R = [r for r in ROWS if (r["T"], r["B"], r["alpha"]) == c]
    ids = [r["id"] for r in R]
    cost = {n: [np.array(r["rules"][n]["cost_w"]) for r in R] for n in RULES}
    cat = lambda x: np.concatenate(x)  # noqa: E731
    saving = float(cat([np.array(r["never"]) for r in R]).mean() - cat(cost["U"]).mean())
    for n in RULES:
        d = [a - b for a, b in zip(cost[n], cost["U"])]
        mean, (lo, hi) = float(cat(d).mean()), boot(ids, d, lambda i: i)
        tot = {k: float(sum(sum(r["rules"][n][k]) for r in R)) for k in
               ("promoted_w", "no_label_w", "no_win_w", "labels_w", "round_w")}
        P = tot["promoted_w"]
        br = max(r["rules"][n]["cost_model"] - r["rules"][n]["L"] for r in R)
        rk = max(r["rules"][n]["risk_causal"] for r in R) / c[2]
        M.append(f"| {c[0]} | {c[1]} | {c[2]} | {n} | {mean:+.4f} [{lo:+.4f}, {hi:+.4f}] | {100 * hi / saving:.2f} | "
                 f"{P / sum(r['n_windows'] for r in R):.3f} | {tot['no_label_w'] / P:.3f} | {tot['no_win_w'] / P:.3f} | "
                 f"{tot['labels_w'] / P:.2f} | {tot['round_w'] / P:.1f} | {br:.1e} | {rk:.6f} |")
        if n == "W1":
            fhi = boot(ids, d, family)[1]
            ok = mean <= 0.01 * saving and hi <= 0.03 * saving
            passed += ok
            L.append(f"| {c[0]} | {c[1]} | {c[2]} | {len(R)} | {sum(r['n_windows'] for r in R)} | {saving:.3f} | "
                     f"{mean:+.4f} [{lo:+.4f}, {hi:+.4f}] | {100 * mean / saving:+.3f} | {100 * hi / saving:.3f} | "
                     f"{float(np.mean([v.mean() for v in d])):+.4f} | {100 * fhi / saving:.3f} | {'yes' if ok else 'NO'} |")
L += ["", f"**Nearly free in {passed} of 7 new configurations (success needs 6).**"]
L += M + ["", "Not recorded: labels and switches after promotion. Times and memory: see automaton_cost.md."]
(RES / "wp6_fresh.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
