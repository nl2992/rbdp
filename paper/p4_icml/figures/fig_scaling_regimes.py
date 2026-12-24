"""Appendix figures for WP9.6 (solver scaling) and WP9.7 (regime map), from committed result files only.

fig_scaling: results/icml_extension/wp4_panel2.jsonl (R07, B <= 8), wp4_panel3.jsonl (R16, B = 12, 16, G = 201),
wp4_structure.jsonl (R21, retained breakpoints); T = 128 throughout.
fig_regimes: results/icml_extension/wp5_sweeps.jsonl (R08), wp5_both_large.jsonl (R20), wp5_restriction_b.jsonl (R09b).
The script prints every number quoted in the captions."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from style import PALETTE as P, RBDP, apply_style, grid, panel_label, save, read_jsonl

D = RBDP / "results/icml_extension"
CHAINS = [(0.1, "persistent", P["blue_main"]), (0.75, "anti-persistent", P["red_strong"])]


def scaling():
    p2, p3, st = (read_jsonl(D / f) for f in ("wp4_panel2.jsonl", "wp4_panel3.jsonl", "wp4_structure.jsonl"))
    apply_style(8.0, axes_linewidth=1.0)
    fig, axes = plt.subplots(1, 3, figsize=(6.5, 2.0), gridspec_kw=dict(wspace=0.45))
    fails = []
    for eta, name, col in CHAINS:
        rows = {s: {r["B"]: r for r in p2 if r["solver"] == s and r["eta"] == eta and r["T"] == 128} for s in ("sparse", "dense")}
        rows["sparse"].update({r["B"]: r for r in p3 if r["eta"] == eta and r["T"] == 128 and r["G"] == 201 and r["B"] > 8})
        for solver, ls, mk in (("sparse", "-", "o"), ("dense", "--", "s")):
            ok = sorted((b, r) for b, r in rows[solver].items() if r["status"] == "ok")
            fails += [(solver, eta, b, r["status"]) for b, r in rows[solver].items() if r["status"] != "ok"]
            for ax, key, scale in ((axes[0], "secs", 1.0), (axes[1], "peak_mb", 1 / 1024)):
                ax.plot([b for b, _ in ok], [r[key] * scale for _, r in ok], ls=ls, marker=mk, ms=3.5, color=col,
                        lw=1.3, label=f"{solver}, {name}")
            print("scaling", solver, eta, [(b, round(r["secs"], 1), round(r["peak_mb"])) for b, r in ok])
        v = sorted({(r["B"], r["max_vertices"]) for r in st if r["eta"] == eta and r["T"] == 128 and r["G"] == 201
                    and r["status"] == "ok"})
        axes[2].plot([b for b, _ in v], [m for _, m in v], marker="o", ms=3.5, color=col, lw=1.3, label=name)
        print("vertices", eta, v)
    bs = [2, 4, 6, 8, 12, 16]
    axes[2].plot(bs, [10 * 2 ** b + 1 for b in bs], color=P["grey"], ls=":", lw=1.3, label="lattice points")
    print("failures at T=128", fails)
    for ax, title, lab in zip(axes, ("solve time", "peak memory", "breakpoints per belief row"),
                              ("seconds", "GB", "count")):
        ax.set_yscale("log"); ax.set_xlabel("label budget $B$"); ax.set_title(title, loc="left", fontsize=8)
        ax.set_ylabel(lab); ax.set_xticks(bs); grid(ax)
    axes[0].legend(fontsize=6.5, handlelength=3.2, loc="upper center", bbox_to_anchor=(1.3, -0.27), ncol=4)
    axes[2].text(11.5, 10 * 2 ** 11.5 * 0.18, "lattice points", fontsize=6.5, color="0.35", ha="right", va="top")
    for ax, s in zip(axes, "abc"):
        panel_label(ax, s, dx=-0.3)
    save(fig, "scaling")


def regimes():
    pts = []
    for f in ("wp5_sweeps.jsonl", "wp5_both_large.jsonl", "wp5_restriction_b.jsonl"):
        for r in read_jsonl(D / f):
            if r.get("status", "ok") != "ok" or "VA" not in r:
                continue
            d = r.get("DeltaG_share", r.get("DeltaG_all_share"))
            pts.append((r["eta"], r["Gamma_share"], d, f, r["VA"] - r["LA"]))
    apply_style(8.0, axes_linewidth=1.0)
    fig, ax = plt.subplots(figsize=(3.4, 2.5))
    groups = [(lambda e: e < 0.5, r"$\eta<1/2$ (persistent)", P["blue_main"], "o"),
              (lambda e: e == 0.5, r"$\eta=1/2$", P["grey"], "D"),
              (lambda e: 0.5 < e < 0.85, r"$\eta\in\{2/3,\,3/4\}$", P["red_2"], "s"),
              (lambda e: e >= 0.85, r"$\eta\geq 0.85$", P["red_strong"], "^")]
    for sel, lab, col, mk in groups:
        g = [p for p in pts if sel(p[0])]
        ax.scatter([p[1] for p in g], [p[2] for p in g], s=22, color=col, marker=mk, label=f"{lab} ({len(g)})",
                   zorder=3, linewidths=0.4, edgecolors="white", alpha=0.8)
    for v, ls in ((0.01, ":"), (0.05, "--")):
        ax.axvline(v, color="black", ls=ls, lw=0.7); ax.axhline(v, color="black", ls=ls, lw=0.7)
    ax.set_xlabel(r"price of safety, share of VOI ($\Gamma/\mathrm{VOI}_{\mathrm{IID}}$)")
    ax.set_ylabel("price of restriction, share of VOI")
    ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1.0, 1.0), handletextpad=0.3)
    save(fig, "regimes")
    T = 0.01
    print("regimes: cells", len(pts), {f: sum(p[3] == f for p in pts) for f in {p[3] for p in pts}})
    print(" both vanish", sum(g < T and d < T for _, g, d, *_ in pts), "safety only", sum(g >= T and d < T for _, g, d, *_ in pts),
          "restriction>safety", sum(d >= T and d > g for _, g, d, *_ in pts), "both large", sum(g >= 5 * T and d >= 5 * T for _, g, d, *_ in pts),
          "both >= tau, safety larger, not both large", sum(g >= T and d >= T and g >= d and not (g >= 5 * T and d >= 5 * T) for _, g, d, *_ in pts))
    print(" max Gamma share", max(p[1] for p in pts), "max Delta share", max(p[2] for p in pts), "max U-L", max(p[4] for p in pts))
    print(" both large:", [(p[0], round(p[1], 3), round(p[2], 3), p[3]) for p in pts if p[1] >= .05 and p[2] >= .05])
    print(" smallest nonzero gap vs bracket:", min((max(p[1], p[2]) for p in pts if max(p[1], p[2]) > 1e-9), default=None))


if __name__ == "__main__":
    scaling()
    regimes()
