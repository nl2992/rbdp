"""WP6 item 6.6: held-out cost of each evidence rule minus unrestricted RB-DP (U), as a % of U's saving over never-promote.

New configurations: wp6_fresh.jsonl (exact averaging, dataset-clustered bootstrap as in wp6_fresh_summary.py).
Seen configurations: results/evidence_ablation/summary.json (single draw per window, as stored). U's saving there is the pooled
mean of never - P7 over the same datasets in the stored Stage 4 / Phase 13 rows (read only, nothing recomputed).
LW equals W1 and is not drawn. No same-rule comparator is drawn: those runs (item 6.3) are not done.
Writes results/evidence_work/wp6_figure.{pdf,png,csv}.
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "paper/p4_icml/figures"))
import matplotlib.pyplot as plt  # noqa: E402
import style  # noqa: E402

DOC = ROOT / "docs/paper4_continuation/rbdp/results"
OUT = DOC / "evidence_work"
RULES = ["E1", "W1", "M2", "G"]
NEW = [(32, 4, 0.05), (32, 6, 0.05), (32, 6, 0.1), (64, 4, 0.05), (64, 4, 0.1), (128, 4, 0.05), (128, 4, 0.1)]
SEEN = [(32, 4, 0.1), (64, 6, 0.05), (64, 6, 0.1), (128, 6, 0.05), (128, 6, 0.1)]


def boot(ids, d):
    s = np.array([v.sum() for v in d])
    m = np.array([len(v) for v in d], float)
    ix = np.random.default_rng(20261119).integers(0, len(s), (4000, len(s)))
    return np.percentile(s[ix].sum(1) / m[ix].sum(1), [2.5, 97.5])


rows = {}  # (cfg, rule) -> (point, lo, hi) in % of U's saving, plus kind
fresh = [r for r in map(json.loads, open(OUT / "wp6_fresh.jsonl")) if r["status"] == "replayed"]
for c in NEW:
    R = [r for r in fresh if (r["T"], r["B"], r["alpha"]) == c]
    cU = [np.array(r["rules"]["U"]["cost_w"]) for r in R]
    S = float(np.concatenate([np.array(r["never"]) for r in R]).mean() - np.concatenate(cU).mean())
    for n in RULES:
        d = [np.array(r["rules"][n]["cost_w"]) - u for r, u in zip(R, cU)]
        lo, hi = boot(None, d)
        rows[(c, n)] = (100 * float(np.concatenate(d).mean()) / S, 100 * lo / S, 100 * hi / S, "new")

summ = json.load(open(DOC / "evidence_ablation/summary.json"))
stored = {}
for f in ("phase13/stage4.jsonl", "phase13/replay.jsonl"):
    for r in map(json.loads, open(DOC / f)):
        if r["status"] == "replayed":
            stored[((r["T"], r["B"], r["alpha"]) if "T" in r else (32, 4, 0.1), r["id"])] = r
ids_a = {}
for r in map(json.loads, open(DOC / "evidence_ablation/stageA.jsonl")):
    if r["status"] == "replayed":
        ids_a.setdefault((r["T"], r["B"], r["alpha"]), []).append(r["id"])
for c in SEEN:
    sv = [stored[(c, i)]["cost"] for i in ids_a[c] if (c, i) in stored]
    S = float(np.concatenate([np.array(x["never"]) - np.array(x["P7"]) for x in sv]).mean())
    for n in RULES:
        p, lo, hi = summ[str(c)]["rules"][n]["diff"]
        rows[(c, n)] = (100 * p / S, 100 * lo / S, 100 * hi / S, "seen")

with open(OUT / "wp6_figure.csv", "w") as fh:
    fh.write("T,B,alpha,kind,rule,pct_of_U_saving,lo,hi\n")
    for (c, n), (p, lo, hi, k) in rows.items():
        fh.write(f"{c[0]},{c[1]},{c[2]},{k},{n},{p:.4f},{lo:.4f},{hi:.4f}\n")

style.apply_style()
col = {"E1": style.PALETTE["teal"], "W1": style.PALETTE["blue_main"], "M2": style.PALETTE["violet"], "G": style.PALETTE["red_strong"]}
order = sorted(NEW + SEEN, key=lambda c: (c[0], c[1], c[2]))
fig, ax = plt.subplots(figsize=(style.WIDTH, 2.7))
for j, c in enumerate(order):
    for k, n in enumerate(RULES):
        p, lo, hi, kind = rows[(c, n)]
        x = j + (k - 1.5) * 0.17
        ax.plot([x, x], [lo, hi], color=col[n], lw=1.1)
        ax.plot(x, p, "o", ms=3.6, color=col[n], mfc=col[n] if kind == "new" else "white", mew=1.0)
ax.axhline(0, color=style.PALETTE["grey"], lw=0.8)
ax.axhline(1, color=style.PALETTE["grey"], lw=0.6, ls=":")
ax.set_xticks(range(len(order)))
ax.set_xticklabels([f"{c[0]}\n{c[1]}\n{c[2]:g}" for c in order])
ax.set_xlabel("T, B, alpha")
ax.set_ylabel("rule $-$ U, % of U's saving")
ax.set_ylim(-2.5, 9)
ax.plot([], [], "o", ms=3.6, color="black", label="new, exact average")
ax.plot([], [], "o", ms=3.6, color="black", mfc="white", label="seen, one draw")
for n in RULES:
    ax.plot([], [], "s", ms=4, color=col[n], label=n)
ax.legend(ncol=3, loc="upper left")
fig.tight_layout()
fig.savefig(OUT / "wp6_figure.pdf")
fig.savefig(OUT / "wp6_figure.png", dpi=300)
clipped = [(c, n, round(h, 1)) for (c, n), (p, lo, h, k) in rows.items() if h > 10 or lo < -3]
print("rows", len(rows), "clipped by the axis:", clipped)
for c in order:
    print(c, {n: round(rows[(c, n)][0], 2) for n in RULES})
