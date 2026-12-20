"""R10 / WP7.1-7.5: lattice for a fixed categorical null, one query step, exact rationals (slope merge vs vertex-enumeration LP)."""
import itertools, json, random
from fractions import Fraction as F
from pathlib import Path

OUT = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/icml_extension/wp7_categorical.json"
rng = random.Random(20261224)


def lattice(p, n):
    L = {F(0), F(1)}
    for _ in range(n):
        L = {sum(pi * x for pi, x in zip(p, xs)) for xs in itertools.product(sorted(L), repeat=len(p))}
    return L


def rand_p(K, d):
    cuts = sorted(rng.sample(range(1, d), K - 1))
    return [F(b - a, d) for a, b in zip([0] + cuts, cuts + [d])]


def rand_convex(Lprev):
    pts = sorted({F(0), F(1)} | set(rng.sample(sorted(Lprev - {F(0), F(1)}), min(rng.randint(1, 4), max(len(Lprev) - 2, 0)))))
    slopes = sorted(F(rng.randint(-40, 40), rng.randint(1, 6)) for _ in range(len(pts) - 1))
    v = [F(rng.randint(0, 20), rng.randint(1, 5))]
    for i, s in enumerate(slopes):
        v.append(v[-1] + s * (pts[i + 1] - pts[i]))
    return pts, v


def ev(f, x):
    pts, v = f
    for i in range(len(pts) - 1):
        if pts[i] <= x <= pts[i + 1]:
            return v[i] + (v[i + 1] - v[i]) * (x - pts[i]) / (pts[i + 1] - pts[i])
    raise ValueError


def merge(p, fs):  # breakpoints and values of G via slope-ordered segment merge
    segs = []
    for pi, (pts, v) in zip(p, fs):
        for i in range(len(pts) - 1):
            segs.append(((v[i + 1] - v[i]) / (pts[i + 1] - pts[i]), pi * (pts[i + 1] - pts[i])))
    segs.sort()
    x, y = F(0), sum(pi * f[1][0] for pi, f in zip(p, fs))
    bp, val = [x], [y]
    for s, ln in segs:
        x, y = x + ln, y + s * ln
        bp.append(x); val.append(y)
    return bp, val


def solve(A, b):
    n = len(A); M = [list(r) + [v] for r, v in zip(A, b)]
    for c in range(n):
        q = next((r for r in range(c, n) if M[r][c] != 0), None)
        if q is None:
            return None
        M[c], M[q] = M[q], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]; M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def lp_G(p, fs, w):
    """min sum_y p_y t_y s.t. t_y >= piece_j(w_y) for each linear piece, sum p_y w_y = w, 0 <= w_y <= 1; vertices."""
    K = len(p); nv = 2 * K  # variables w_1..w_K, t_1..t_K
    A, b = [], []  # rows a.x <= b
    for y, (pts, v) in enumerate(fs):
        for i in range(len(pts) - 1):
            s = (v[i + 1] - v[i]) / (pts[i + 1] - pts[i]); c0 = v[i] - s * pts[i]
            r = [F(0)] * nv; r[y] = s; r[K + y] = F(-1); A.append(r); b.append(-c0)  # s w - t <= -c0
        r = [F(0)] * nv; r[y] = F(1); A.append(r); b.append(F(1))
        r = [F(0)] * nv; r[y] = F(-1); A.append(r); b.append(F(0))
    eq = [pi for pi in p] + [F(0)] * K
    best = None
    for S in itertools.combinations(range(len(A)), nv - 1):
        x = solve([A[i] for i in S] + [eq], [b[i] for i in S] + [w])
        if x is None or any(sum(a * xi for a, xi in zip(A[i], x)) > b[i] for i in range(len(A))):
            continue
        val = sum(pi * x[K + y] for y, pi in enumerate(p))
        best = val if best is None or val < best else best
    return best


res = dict(instances=0, skipped_K_gt_d=0, value_mismatch=[], off_lattice=[], points=0)
for K, d, n in itertools.product((3, 4, 5), (2, 3, 4, 8), (1, 2, 3)):
    if K > d:
        res["skipped_K_gt_d"] += 20; continue
    for _ in range(20):
        p = rand_p(K, d)
        Lp, Ln = lattice(p, n - 1), lattice(p, n)
        fs = [rand_convex(Lp) for _ in range(K)]
        bp, val = merge(p, fs)
        res["instances"] += 1
        bad = [str(x) for x in bp if x not in Ln]
        if bad:
            res["off_lattice"].append(dict(K=K, d=d, n=n, p=list(map(str, p)), bad=bad[:5]))
        Gm = lambda w: ev((bp, val), w)  # noqa: E731
        ws = [F(j, d ** n) for j in range(d ** n + 1)] if K * d ** n <= 300 else [F(j, d ** n) for j in rng.sample(range(d ** n + 1), 25)]
        ws += [F(rng.randint(1, 997), 997) for _ in range(3)]
        if K >= 5:
            ws = ws[:12]
        for w in ws:
            res["points"] += 1
            g = lp_G(p, fs, w)
            if g != Gm(w):
                res["value_mismatch"].append(dict(K=K, d=d, n=n, w=str(w), lp=str(g), merge=str(Gm(w))))
    print(K, d, n, res["instances"], len(res["value_mismatch"]), len(res["off_lattice"]), flush=True)
res["n_value_mismatch"], res["n_off_lattice"] = len(res["value_mismatch"]), len(res["off_lattice"])
OUT.write_text(json.dumps(res, indent=1))
print({k: v for k, v in res.items() if not isinstance(v, list)})
