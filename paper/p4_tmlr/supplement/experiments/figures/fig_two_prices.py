"""Figure: the two prices. (a) fitted-model, 528 cross-domain settings by (B, T): mean price of safety (V_A - V_I) and mean price of
restriction (V_G - V_A). (b) held-out replay at (T, B, alpha) = (128, 6, 0.1): mean realised safety price and gain over best comparator
with dataset-clustered 95% bootstrap intervals. Sources: results/phase13/two_price.json, heldout_two_price.json."""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from style import PALETTE as P, RBDP, apply_style, panel_label, save

tp = json.load(open(RBDP / "results/phase13/two_price.json"))
ho = json.load(open(RBDP / "results/phase13/heldout_two_price.json"))
apply_style(8.0, axes_linewidth=1.0)
fig, (a, b) = plt.subplots(1, 2, figsize=(3.25, 1.5), gridspec_kw=dict(width_ratios=[1.75, 1], wspace=0.45))
keys = sorted(tp["by_B_T"], key=lambda k: tuple(int(x.split("=")[1]) for x in k.split(",")))
x = np.arange(len(keys)); w = 0.38
s = [tp["by_B_T"][k]["mean_safety"] for k in keys]; r = [tp["by_B_T"][k]["mean_restriction"] for k in keys]
a.bar(x - w / 2, s, w, color=P["red_2"], label="safety $V_A-V_I$")
a.bar(x + w / 2, r, w, color=P["blue_main"], label="restriction $V_G-V_A$")
a.set_xticks(x); a.set_xticklabels([k.replace("B=", "").replace("T=", "").replace(",", "\n") for k in keys], fontsize=7.5)
a.set_xlabel("$B$ / $T$"); a.set_ylabel("mean price (rounds' loss)")
a.set_yticks([0, 0.03, 0.06, 0.09])
a.set_title("fitted, 528 settings", loc="left", fontsize=8); a.legend(fontsize=7.5, loc="upper left", handlelength=1, borderaxespad=0.1)
S, R = ho["safety_price"], ho["restriction_gain"]
for i, (d, col) in enumerate(((S, P["red_2"]), (R, P["blue_main"]))):
    b.bar(i, d["mean"], 0.6, color=col, yerr=[[d["mean"] - d["ci"][0]], [d["ci"][1] - d["mean"]]], capsize=2, error_kw=dict(lw=0.8))
b.axhline(0, color="black", lw=0.6)
b.set_yticks([0, 0.5, 1.0])
b.set_xticks([0, 1]); b.set_xticklabels(["safety", "restr."], fontsize=7.5)
b.set_title("held-out", loc="left", fontsize=8)
panel_label(a, "a", dx=-0.33, dy=1.06); panel_label(b, "b", dx=-0.45, dy=1.06)
save(fig, "two_prices")
