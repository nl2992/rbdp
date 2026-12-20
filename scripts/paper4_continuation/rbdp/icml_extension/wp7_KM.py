"""R14: |C_n| (n = 1, 2) against K and M for random rational polytope nulls."""
import itertools, json, random, statistics as st, sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from wp7_growth import step  # noqa: E402

OUT = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/icml_extension/wp7_KM.json"
rng = random.Random(20261227)


def rand_mu(K):
    while True:
        d = rng.choice([2, 3, 4]); cuts = sorted(rng.choices(range(d + 1), k=K - 1))
        mu = [F(b - a, d) for a, b in zip([0] + cuts, cuts + [d])]
        if any(m > 0 for m in mu[1:]):
            return mu


res = {}
for K, M in itertools.product((2, 3, 4), (1, 2, 3)):
    rows = []
    for _ in range(8):
        mus = [rand_mu(K) for _ in range(M)]
        C, r = {F(0), F(1)}, dict(mus=[list(map(str, m)) for m in mus])
        for n in (1, 2):
            C2 = step(C, mus)
            if C2 is None:
                r[f"C{n}"] = None; break
            C = C2; r[f"C{n}"] = len(C); r[f"den{n}"] = max(x.denominator for x in C)
        rows.append(r)
    ok = [r for r in rows if r.get("C2")]
    res[f"K={K},M={M}"] = dict(rows=rows, n_ok=len(ok), C2_median=st.median([r["C2"] for r in ok]) if ok else None,
                               C2_max=max((r["C2"] for r in ok), default=None), den2_median=st.median([r["den2"] for r in ok]) if ok else None,
                               den2_max=max((r["den2"] for r in ok), default=None))
    print(K, M, {k: v for k, v in res[f"K={K},M={M}"].items() if k != "rows"}, flush=True)
OUT.write_text(json.dumps(res, indent=1))
