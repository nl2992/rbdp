"""Held-out price of safety vs held-out gain over the best fit-selected comparator at the primary configuration
(T, B, alpha) = (128, 6, 0.1), dataset-clustered bootstrap (10,000 draws), plus savings accounting.
Realised differences are estimates, not terms of the fitted-model identity V_I <= V_A <= V_G. -> results/phase13/heldout_two_price.json"""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from paper_numbers import pick  # noqa: E402
from run_phase13 import RES  # noqa: E402
PRIMARY, NB = (128, 6, 0.1), 10_000
rng = np.random.default_rng(20261218)
s4 = {r["id"]: r for r in map(json.loads, open(RES / "stage4.jsonl")) if (r["T"], r["B"], r["alpha"]) == PRIMARY and r["status"] == "replayed"}
p14 = {r["id"]: r for r in map(json.loads, open(RES.parent / "phase14/wp1_p5r.jsonl")) if (r["T"], r["B"], r["alpha"]) == PRIMARY and r["status"] == "replayed"}
ids = sorted(set(s4) & set(p14)); k = len(ids)
S, R, N, NEV = [], [], [], []   # per-dataset sums: safety price, restriction gain, windows, never-promote cost
for i in ids:
    p7 = np.array(s4[i]["cost"]["P7"]); best = np.array(s4[i]["cost"][pick(s4[i]["exact"], None, PRIMARY[2])])
    a7 = np.array(p14[i]["res"]["P7"]["cost"]); a5 = np.array(p14[i]["res"]["P5"]["cost"])
    S.append((a7 - a5).sum()); R.append((best - p7).sum()); N.append(len(p7)); NEV.append(np.array(s4[i]["cost"]["never"]).sum())
S, R, N, NEV = map(np.array, (S, R, N, NEV))
idx = rng.integers(0, k, (NB, k))
bs, br = S[idx].sum(1) / N[idx].sum(1), R[idx].sum(1) / N[idx].sum(1)
ci = lambda x: list(map(float, np.percentile(x, [2.5, 97.5])))
out = dict(config=PRIMARY, n_datasets=k, n_windows=int(N.sum()),
           safety_price=dict(mean=float(S.sum() / N.sum()), ci=ci(bs)),
           restriction_gain=dict(mean=float(R.sum() / N.sum()), ci=ci(br)),
           difference=dict(mean=float((R.sum() - S.sum()) / N.sum()), ci=ci(br - bs)),
           share_datasets_restriction_gt_safety=float((R > S).mean()),
           savings_vs_never=dict(never=float(NEV.sum() / N.sum()), rbdp_pct=None))
(RES / "heldout_two_price.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))

# dataset-level distribution of RB-DP's extra savings over the best fit-selected comparator (primary configuration)
ds = []
for i in ids:
    p7 = np.array(s4[i]["cost"]["P7"]); best = np.array(s4[i]["cost"][pick(s4[i]["exact"], None, PRIMARY[2])]); nev = np.array(s4[i]["cost"]["never"])
    ds.append(((best - p7).mean(), (nev - best).mean()))
d = np.array(ds); gain = d[:, 0]
out["dataset_level"] = dict(n=len(d), rbdp_cheaper=int((gain > 1e-9).sum()), tied=int((abs(gain) <= 1e-9).sum()), rbdp_costlier=int((gain < -1e-9).sum()),
                            mean_gain=float(gain.mean()), median_gain=float(np.median(gain)), p10=float(np.percentile(gain, 10)), p90=float(np.percentile(gain, 90)),
                            top5_share_of_total_gain=float(np.sort(gain)[-5:].sum() / gain[gain > 0].sum()))
(RES / "heldout_two_price.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out["dataset_level"], indent=1))
