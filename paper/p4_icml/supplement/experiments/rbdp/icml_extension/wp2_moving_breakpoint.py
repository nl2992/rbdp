"""WP2.2-2.5, 2.8: a fully specified two-state HMM in which the same-law risk-budget value has a breakpoint at
w = P(Y=1 | beta), which moves with the belief, while the adaptive-null value (q = 1/2) of the same instance has
breakpoints only in D_1 = {0, 1/2, 1}. Exact rational arithmetic throughout.

Instance: states 0 (incumbent better) and 1 (challenger better); T = 2, B = 1, d = 1, c = k = 0. Per-round cost:
running the incumbent costs 1{s = 1}, running the challenger costs 1{s = 0}. Transition t01 = t10 = 1/5;
emissions P(Y=1 | s) = e_s with e0 = 1/5, e1 = 4/5. Promotion is permanent. beta1 = P(s_1 = 1) is varied.
The value W(1, beta1, 1, w) is the lower convex hull over w of min(C_N, C_Q) with f(1) also min'd with promotion
now. The hull is taken over every breakpoint candidate of C_N and C_Q, plus 0 and 1; crossings give only concave
kinks (app:lattice step iv), so these points determine the hull.
"""
import json
from fractions import Fraction as F
from pathlib import Path

T01 = T10 = F(1, 5)
E0, E1 = F(1, 5), F(4, 5)
OUT = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/icml_extension/wp2/moving_breakpoint.json"


def prop(b):
    return b * (1 - T10) + (1 - b) * T01


def post(b, y):
    l1, l0 = (E1, E0) if y else (1 - E1, 1 - E0)
    return b * l1 / (b * l1 + (1 - b) * l0)


def lower_hull(pts):
    pts = sorted(set(pts))
    h = []
    for p in pts:
        while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0:
            h.pop()
        h.append(p)
    return h


def value_vertices(b1, mode):
    b2 = prop(b1)                       # belief at t = 2 without a label
    W2 = lambda b, w: b - w * max(F(0), 2 * b - 1)  # noqa: E731  last round: promote with prob w (risk w)
    p = b1 * E1 + (1 - b1) * E0         # predictive P(Y = 1) at t = 1 under the alternative
    by = {y: prop(post(b1, y)) for y in (0, 1)}
    m = {y: max(F(0), 2 * by[y] - 1) for y in (0, 1)}
    Py = {1: p, 0: 1 - p}

    def CQ(w):  # best split; savings sum_y Py m_y w_y, linear, so the optimum is at a vertex of the feasible polygon
        cands = []
        if mode == "same":   # (1-p) w0 + p w1 <= w
            for w1 in (F(0), min(F(1), w / p)):
                w0 = min(F(1), (w - p * w1) / (1 - p))
                cands.append((w0, w1))
            for w0 in (F(0), min(F(1), w / (1 - p))):
                w1 = min(F(1), (w - (1 - p) * w0) / p)
                cands.append((w0, w1))
        else:                # adaptive, q = 1/2: w0 <= w, (w0 + w1)/2 <= w
            for w0 in (F(0), min(F(1), w)):
                cands.append((w0, min(F(1), 2 * w - w0)))
        best = max(Py[1] * m[1] * w1 + Py[0] * m[0] * w0 for w0, w1 in cands)
        return b1 + sum(Py[y] * by[y] for y in (0, 1)) - best

    CN = lambda w: b1 + W2(b2, w)  # noqa: E731
    promote_now = (1 - b1) + (1 - b2)
    cand = {F(0), F(1), p, 1 - p, F(1, 2)}
    pts = []
    for w in cand:
        f = min(CN(w), CQ(w))
        if w == 1:
            f = min(f, promote_now)
        pts.append((w, f))
    hull = lower_hull(pts)
    return [str(x) for x, _ in hull], str(p)


res = []
betas = [F(k, 20) for k in range(1, 10)]
for b in betas:
    vs, p = value_vertices(b, "same")
    va, _ = value_vertices(b, "adaptive")
    res.append(dict(beta1=str(b), p=p, same_law_vertices=vs, adaptive_vertices=va,
                    p_is_vertex=p in vs, adaptive_in_D1=all(F(v) in (F(0), F(1, 2), F(1)) for v in va)))
    print(res[-1])
OUT.write_text(json.dumps(res, indent=1))
print("p is a same-law vertex for", sum(r["p_is_vertex"] for r in res), "of", len(res), "; adaptive vertices in D_1 for",
      sum(r["adaptive_in_D1"] for r in res), "of", len(res))

# Dense check on the interval derived in the write-up: for beta1 in (1/5, 1/2), m1 > 0 = m0 and C_N is flat, so the
# same-law hull has its middle vertex exactly at p = 1/5 + 3 beta1 / 5, which sweeps (8/25, 1/2).
dense = [F(1, 5) + (F(1, 2) - F(1, 5)) * F(k, 301) for k in range(1, 301)]
ok = sum(value_vertices(b, "same")[0] == ["0", str(F(1, 5) + 3 * b / 5), "1"] for b in dense)
okA = sum(all(F(v) in (F(0), F(1, 2), F(1)) for v in value_vertices(b, "adaptive")[0]) for b in dense)
print("dense interval:", ok, "of", len(dense), "same-law hulls have the vertex at p(beta1);", okA, "adaptive hulls in D_1")
