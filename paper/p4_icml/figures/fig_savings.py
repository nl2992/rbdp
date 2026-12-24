"""Figure: realised savings over never promoting, RB-DP against current sequential tests (held-out replay).

(a) T=128, B=6, alpha=0.1 (98 datasets): pooled savings as a share of the cost of never promoting, RB-DP and each
    test's fit-selected variant; labels give RB-DP's extra savings relative to each test's own savings.
(b) RB-DP and the best fit-selected comparator in the eight longer-horizon configurations.
Source: docs/paper4_continuation/rbdp/results/phase13/stage4.jsonl (windows pooled over datasets).
"""
import sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from style import grid, PALETTE as P, RBDP, WIDTH, apply_style, panel_label, read_jsonl, save

GR = {"CR": ("CR-EB", "CR-EB2", "CR-E"), "HZ": ("HZ",), "SMT": ("SMT",), "WSR": ("WSR-aG", "WSR-PE"), "best": None}

def pick(ex, grp, a):
    c = {k: v["cost"] for k, v in ex.items() if "/" in k and v["risk_causal"] <= a + 1e-12 and (grp is None or k.split("/")[0] in grp)}
    return min(c, key=c.get)

by = defaultdict(list)
for r in read_jsonl(RBDP / "results/phase13/stage4.jsonl"):
    if r["status"] == "replayed":
        by[(r["T"], r["B"], r["alpha"])].append(r)

def save_pct(rows, name):
    nv = sum(np.sum(r["cost"]["never"]) for r in rows)
    c = sum(np.sum(r["cost"]["P7" if name == "P7" else pick(r["exact"], GR[name], rows[0]["alpha"])]) for r in rows)
    return 100 * (nv - c) / nv

apply_style()
fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.4), gridspec_kw=dict(width_ratios=[1.05, 1.0]))
rows = by[(128, 6, 0.1)]
order = ["CR", "HZ", "SMT", "WSR"]
vals = {n: save_pct(rows, n) for n in order}; rb = save_pct(rows, "P7")
ys = np.arange(len(order) + 1)
a.barh(ys[0], rb, color=P["blue_main"], edgecolor="black", lw=0.8, zorder=3)
a.text(rb + 0.4, ys[0], f"{rb:.1f}%", va="center", fontsize=7.5, fontweight="bold")
for i, n in enumerate(order, 1):
    a.barh(ys[i], vals[n], color="#CFCECE", edgecolor="black", lw=0.8, zorder=3)
    a.text(vals[n] + 0.3, ys[i], f"{vals[n]:.1f}%", va="center", fontsize=7.5)
    a.text(41, ys[i], f"+{100 * (rb / vals[n] - 1):.1f}%", va="center", ha="right", fontsize=7.5, color=P["red_strong"], fontweight="bold")
a.text(41, ys[0], "extra savings\nof RB-DP", va="center", ha="right", fontsize=6.5, color=P["red_strong"])
a.set_yticks(ys); a.set_yticklabels(["RB-DP"] + order); a.invert_yaxis()
a.set_xlim(0, 41); a.set_xticks([0, 10, 20, 30]); a.set_xlabel("savings over never promoting (%)"); grid(a, "x")
a.set_title("$T=128$, $B=6$, $\\alpha=0.1$", fontsize=8.5)
panel_label(a, "a", dx=-0.28)
cfgs = [(64, 6, 0.05), (64, 6, 0.1), (64, 8, 0.05), (64, 8, 0.1), (128, 6, 0.05), (128, 6, 0.1), (128, 8, 0.05), (128, 8, 0.1)]
x = np.arange(len(cfgs)); w = 0.38
r1 = [save_pct(by[c], "P7") for c in cfgs]; r2 = [save_pct(by[c], "best") for c in cfgs]
b.bar(x - w / 2, r1, w, color=P["blue_main"], edgecolor="black", lw=0.6, label="RB-DP", zorder=3)
b.bar(x + w / 2, r2, w, color="#CFCECE", edgecolor="black", lw=0.6, label="best fit-selected test", zorder=3)
b.set_xticks(x); b.set_xticklabels([f"{t}\n{B}\n{al:g}" for t, B, al in cfgs], fontsize=7.5)
b.annotate("$T$\n$B$\n$\\alpha$", xy=(-0.78, 0), xycoords=("data", "axes fraction"), xytext=(0, -7.5), textcoords="offset points", fontsize=7.5, ha="center", va="top", color="#4D4D4D")
b.set_ylabel("savings (%)"); b.set_ylim(0, 36); grid(b, "y")
b.legend(frameon=False, fontsize=7, loc="upper center", ncol=2)
panel_label(b, "b", dx=-0.24)
fig.tight_layout(pad=0.6)
save(fig, "savings")
print({n: round(v, 2) for n, v in vals.items()}, round(rb, 2)); print([round(v, 1) for v in r1]); print([round(v, 1) for v in r2])
