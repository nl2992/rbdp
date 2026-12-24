"""Figure: real-data scaling of RB-DP's held-out advantage with the horizon, one curve per label budget.

Held-out relative cost reduction (%) of RB-DP against the best fit-selected calibrated comparator, alpha = 0.1, against
the horizon T (log2 axis), B in {2, 4, 6}, on the complete sub-grid B <= 6 x T in {32, 64, 128, 256}.
(a) full complete inventory (81 datasets); (b) fitted-headroom >= 1% subset (51), complement (30) in grey.
Shaded: dataset-clustered 95% bootstrap intervals (2,000 draws, seed 20261222, one resample shared by all cells).
Same datasets in every curve of a panel. Source (read, not recomputed): docs/paper4_continuation/rbdp/results/phase15/
realscale.json, written by scripts/paper4_continuation/rbdp/phase15/realscale.py (which asserts agreement with
headroom_subset.json).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullLocator
from style import PALETTE as P, RBDP, apply_style, grid, panel_label, save

R = json.loads((RBDP / "results/phase15/realscale.json").read_text())["a"]
Ts, Bs = R["Ts"], R["Bs"]
assert (R["full"]["n"], R["headroom"]["n"], R["complement"]["n"]) == (81, 51, 30)
COL = {2: "#8FB3DD", 4: P["blue_main"], 6: P["teal"]}
MK = {2: "s", 4: "o", 6: "^"}

apply_style(7)
fig, axes = plt.subplots(1, 2, figsize=(3.3, 1.3), gridspec_kw=dict(wspace=0.42))
for ax, part, title in [(axes[0], "full", "Full inventory (81)"), (axes[1], "headroom", "Headroom $\\geq$1% (51)")]:
    c = R[part]["cells"]
    ax.axhline(0, color="black", lw=0.6, ls=(0, (2, 2)), zorder=1)
    if part == "headroom":
        cc = R["complement"]["cells"]
        ax.plot(Ts, [cc[f"T{T}_B4"]["rel"] for T in Ts], color="#222222", lw=1.3, ls=(0, (4, 1.5, 1, 1.5)), zorder=6)
    for B in Bs:
        y = [c[f"T{T}_B{B}"]["rel"] for T in Ts]
        lo = [c[f"T{T}_B{B}"]["ci"][0] for T in Ts]
        hi = [c[f"T{T}_B{B}"]["ci"][1] for T in Ts]
        if B != 2:
            ax.fill_between(Ts, lo, hi, color=COL[B], alpha=0.10, lw=0, zorder=2)
        ax.plot(Ts, y, color=COL[B], marker=MK[B], ms=3, lw=1.4, zorder=3, label=f"$B={B}$")
    ax.set_xscale("log", base=2)
    ax.xaxis.set_major_locator(FixedLocator(Ts)); ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticklabels([str(T) for T in Ts])
    ax.set_xlim(27, 300)
    ax.set_xlabel("horizon $T$")
    ax.set_title(title, fontsize=7, pad=2)
    grid(ax)
axes[0].set_ylabel("gain vs best (%)")
axes[0].set_ylim(-1.2, 4.5)
axes[0].set_yticks([0, 2, 4])
axes[1].set_ylim(-3.5, 12)
from matplotlib.lines import Line2D
h, l = axes[0].get_legend_handles_labels()
h.append(Line2D([0], [0], color="#555555", lw=1.1, ls=(0, (4, 1.5, 1, 1.5)))); l.append("other 30 ($B=4$)")
fig.legend(h, l, loc="upper center", ncol=4, fontsize=6.5, handlelength=1.5, columnspacing=1.0, handletextpad=0.4, bbox_to_anchor=(0.5, 1.04), frameon=False)
panel_label(axes[0], "a", dx=-0.34, dy=1.0)
panel_label(axes[1], "b", dx=-0.30, dy=1.0)
for ax in axes:
    ax.tick_params(length=2.5, pad=1.5)
fig.subplots_adjust(top=0.72)
save(fig, "realscale")
