"""Primary and per-configuration contrast (RB-DP minus best fit-selected comparator, Stage 4 replay) with the bootstrap
resampling whole data FAMILIES (e.g. all FOREX series of one source) instead of single datasets.
Family: for 'screen100/<name>' the leading letters of <name>; otherwise the dataset name (as in phase14/concentration.py).
Writes results/phase13/family_clustered.json."""
import json, re, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from paper_numbers import pick  # noqa: E402
from run_phase13 import RES  # noqa: E402

def family(i):
    n = i.split("/")[1]
    return re.match(r"[A-Za-z]+", n)[0] if i.startswith("screen100") else n

N = 10_000
rng = np.random.default_rng(20261212)
by = defaultdict(list)
for line in open(RES / "stage4.jsonl"):
    r = json.loads(line)
    if r["status"] == "replayed":
        by[(r["T"], r["B"], r["alpha"])].append(r)
out = {}
for cfg, rp in sorted(by.items()):
    try:
        d = [(np.array(r["cost"]["P7"]) - np.array(r["cost"][pick(r["exact"], None, cfg[2])])).sum() for r in rp]
        n = [len(r["cost"]["P7"]) for r in rp]
        c = [np.array(r["cost"][pick(r["exact"], None, cfg[2])]).sum() for r in rp]
    except Exception as e:
        continue
    fam = defaultdict(lambda: [0.0, 0, 0.0])
    for r, di, ni, ci in zip(rp, d, n, c):
        f = fam[family(r["id"])]; f[0] += di; f[1] += ni; f[2] += ci
    F = np.array(list(fam.values()))
    idx = rng.integers(0, len(F), (N, len(F)))
    bd = F[idx, 0].sum(1) / F[idx, 1].sum(1); br = F[idx, 0].sum(1) / F[idx, 2].sum(1)
    p = max(min(1.0, 2 * min((bd >= 0).mean(), (bd <= 0).mean())), 1 / N)
    out[str(cfg)] = dict(n_datasets=len(rp), n_families=len(F), diff=float(F[:, 0].sum() / F[:, 1].sum()),
                         ci=list(map(float, np.percentile(bd, [2.5, 97.5]))), rel=float(F[:, 0].sum() / F[:, 2].sum()),
                         rel_ci=list(map(float, np.percentile(br, [2.5, 97.5]))), p=float(p))
    print(cfg, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in out[str(cfg)].items() if k not in ("ci", "rel_ci")},
          [round(x, 3) for x in out[str(cfg)]["ci"]], [round(x, 4) for x in out[str(cfg)]["rel_ci"]])
(RES / "family_clustered.json").write_text(json.dumps(out, indent=1))

# Pooled test across configurations, one cluster per family (a family's datasets and configurations move together).
dsum, csum = defaultdict(float), defaultdict(float)
for cfg, rp in by.items():
    for r in rp:
        q, v = np.array(r["cost"]["P7"]), np.array(r["cost"][pick(r["exact"], None, cfg[2])])
        dsum[family(r["id"])] += (q - v).sum(); csum[family(r["id"])] += v.sum()
fs = sorted(dsum); D = np.array([dsum[f] for f in fs]); C = np.array([csum[f] for f in fs])
idx = rng.integers(0, len(fs), (N, len(fs))); br = D[idx].sum(1) / C[idx].sum(1)
pool = dict(n_families=len(fs), rel=float(D.sum() / C.sum()), rel_ci=list(map(float, np.percentile(br, [2.5, 97.5]))),
            p=float(max(min(1.0, 2 * min((br >= 0).mean(), (br <= 0).mean())), 1 / N)))
print("pooled", pool)
out["pooled"] = pool
(RES / "family_clustered.json").write_text(json.dumps(out, indent=1))
