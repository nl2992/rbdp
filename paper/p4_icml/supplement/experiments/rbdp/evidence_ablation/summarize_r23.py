"""R23: RB-DP minus each comparator under E1 at (T, B) = (128, 8). Writes SUMMARY_R23.md and summary_R23.json only.

Comparator rows: the R23 stageB row (part T) where one exists, else the stored Phase 13 Stage 4 row, HZ removed in both.
The fallback is summarize.py's E1 construction (stored CR / WSR / SMT rows); R23's second amendment adopts it.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "phase13"))
from paper_numbers import pick  # noqa: E402
from summarize import boot  # noqa: E402  (phase13; the local summarize.py has no main guard, so do not import it)

assert Path(sys.modules["summarize"].__file__).parent.name == "phase13"
DOC = HERE.parents[3] / "docs/paper4_continuation/rbdp/results"
RES = DOC / "evidence_ablation"
load = lambda p: [json.loads(line) for line in open(p)]  # noqa: E731
fmt = lambda d: f"{d[0]:+.4f} [{d[1]:+.4f}, {d[2]:+.4f}]"  # noqa: E731


def paired(x, y):
    """mean of x - y over windows, dataset-clustered interval."""
    d = [np.array(a) - np.array(b) for a, b in zip(x, y)]
    ci = boot(d)
    return float(np.concatenate(d).mean()), float(ci[0]), float(ci[1])


OTHER = ("CR-EB", "CR-EB2", "CR-E", "WSR-aG", "WSR-PE", "SMT")
GRP = {"CR": ("CR-EB", "CR-EB2", "CR-E"), "WSR": ("WSR-aG", "WSR-PE"), "SMT": ("SMT",), "best (no HZ)": OTHER}
ok = lambda p, c: {r["id"]: r for r in load(p) if r["status"] == "replayed" and (r["T"], r["B"], r["alpha"]) == c}  # noqa: E731

L = ["# R23: label rule (E1), T = 128, B = 8", "",
     "RB-DP minus comparator, held-out cost per window; negative favours RB-DP. 95% dataset-clustered intervals.",
     "HZ is excluded (not run), also from \"best\". Datasets with stored rows only, not the 98-dataset panel.",
     "Comparator rows not re-run under R23 come from stored Phase 13 rows (R23, amendment 2).", ""]
J = {}
for cfg in ((128, 8, 0.1), (128, 8, 0.05)):
    st = ok(DOC / "phase13/stage4.jsonl", cfg)
    a = ok(RES / "stageA.jsonl", cfg)
    new = {i: r for i, r in ok(RES / "stageB.jsonl", cfg).items() if r["rule"] == "E1" and r.get("part") == "T"}
    ids = sorted(set(st) & set(a))
    rows = {}
    for i in ids:
        r = new.get(i, st[i])
        rows[i] = {k: {m: v for m, v in r[k].items() if m.split("/")[0] in OTHER} for k in ("exact", "cost")}
    mine = [a[i]["cost"]["RBDP-E1"] for i in ids]
    cells = {g: paired(mine, [rows[i]["cost"][pick(rows[i]["exact"], grp, cfg[2])] for i in ids]) for g, grp in GRP.items()}
    cells["mSPRT"] = paired(mine, [a[i]["cost"]["P8c-E1"] for i in ids])
    nw = sum(a[i]["n_windows"] for i in ids)
    n_new = len(set(new) & set(ids))
    J[str(cfg)] = dict(n=len(ids), windows=nw, from_r23=n_new, cells=cells)
    L += [f"## alpha = {cfg[2]}", "", f"datasets {len(ids)}, windows {nw}; comparator rows from R23: {n_new}, stored: {len(ids) - n_new}", "",
          "| comparator | RB-DP minus comparator [95% CI] |", "|---|---|"] + [f"| {g} | {fmt(d)} |" for g, d in cells.items()] + [""]
(RES / "SUMMARY_R23.md").write_text("\n".join(L) + "\n")
json.dump(J, open(RES / "summary_R23.json", "w"), indent=1)
print("\n".join(L))
