"""R12 / WP7.9: hull(min(f, g) with promotion at 1) keeps breakpoints in S (exact rationals)."""
import json, random
from fractions import Fraction as F
from pathlib import Path

OUT = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/icml_extension/wp7_closure.json"
rng = random.Random(20261226)


def convex(S):
    inner = sorted(set(rng.sample(S[1:-1], min(len(S) - 2, rng.randint(1, 6))))) if len(S) > 2 else []
    pts = [F(0)] + inner + [F(1)]
    sl = sorted(F(rng.randint(-60, 30), rng.randint(1, 7)) for _ in range(len(pts) - 1))
    v = [F(rng.randint(0, 30), rng.randint(1, 3))]
    for i, s in enumerate(sl):
        v.append(v[-1] + s * (pts[i + 1] - pts[i]))
    return pts, v


def ev(f, x):
    pts, v = f
    for i in range(len(pts) - 1):
        if pts[i] <= x <= pts[i + 1]:
            return v[i] + (v[i + 1] - v[i]) * (x - pts[i]) / (pts[i + 1] - pts[i])


def crossings(f, g):
    xs = sorted(set(f[0]) | set(g[0])); out = []
    for a, b in zip(xs, xs[1:]):
        da, db = ev(f, a) - ev(g, a), ev(f, b) - ev(g, b)
        if da * db < 0:
            out.append(a + (b - a) * da / (da - db))
    return out


def hull(pts):
    h = []
    for p in sorted(pts):
        while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0:
            h.pop()
        h.append(p)
    return h


def L_q(q, n):
    L = {F(0), F(1)}
    for _ in range(n):
        L = {max(a, (1 - q) * a + q * b) for a in L for b in L}
    return sorted(L)


named = [L_q(F(1, 3), 3), sorted({F(0), F(1), F(5, 8), F(1, 2), F(1, 4), F(3, 4), F(3, 8)})]
res = dict(trials=0, off_S=0, crossing_vertices_of_min=0, crossing_vertices_of_hull=0, examples=[])
for i in range(2000):
    if i % 10 == 0:
        S = named[(i // 10) % 2]
    else:
        S = sorted({F(0), F(1)} | {F(rng.randint(1, d - 1), d) for d in [rng.randint(2, 12)] for _ in range(rng.randint(1, 10))})
    f, g = convex(S), convex(S)
    P = F(rng.randint(-40, 40), rng.randint(1, 4))
    cr = crossings(f, g)
    xs = sorted(set(S) | set(cr))
    pts = [(x, min(ev(f, x), ev(g, x)) if x != 1 else min(ev(f, x), ev(g, x), P)) for x in xs]
    # vertices of h itself (slope changes) that are crossings
    for c in cr:
        e = F(1, 10 ** 6)
        l, m, r = (min(ev(f, c - e), ev(g, c - e)), min(ev(f, c), ev(g, c)), min(ev(f, c + e), ev(g, c + e)))
        res["crossing_vertices_of_min"] += (m - l) != (r - m)
    H = hull(pts)
    res["trials"] += 1
    bad = [x for x, _ in H if x not in S]
    res["crossing_vertices_of_hull"] += sum(x in cr and x not in S for x, _ in H)
    if bad:
        res["off_S"] += 1
        res["examples"].append(dict(S=list(map(str, S)), bad=list(map(str, bad))))
print({k: v for k, v in res.items() if k != "examples"})
OUT.write_text(json.dumps(res, indent=1))
