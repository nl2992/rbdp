"""R11 / WP7.6-7.10: kinks of the one-step value under a rational polytope null lie in the null-determined set C(S, N)."""
import itertools, json, random
from fractions import Fraction as F
from pathlib import Path

OUT = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/icml_extension/wp7_polytope.json"
rng = random.Random(20261225)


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


def ev(f, x):
    pts, v = f
    for i in range(len(pts) - 1):
        if pts[i] <= x <= pts[i + 1]:
            return v[i] + (v[i + 1] - v[i]) * (x - pts[i]) / (pts[i + 1] - pts[i])


def G(inst, wp):
    K, mus, fs, mbar = inst["K"], inst["mus"], inst["fs"], inst["mbar"]
    hyp = [([F(int(i == y)) for i in range(K)], s) for y in range(K) for s in sorted(set(fs[y][0]))]
    hyp += [(list(mu), wp) for mu in mus]
    best = None
    for S in itertools.combinations(hyp, K):
        x = solve([h[0] for h in S], [h[1] for h in S])
        if x is None or any(not 0 <= xi <= 1 for xi in x) or any(sum(m * xi for m, xi in zip(mu, x)) > wp for mu in mus):
            continue
        v = sum(mb * ev(fs[y], x[y]) for y, mb in enumerate(mbar))
        best = v if best is None or v < best else best
    return best


def candidates(inst):
    K, mus, fs = inst["K"], inst["mus"], inst["fs"]
    pts = [sorted(set(fs[y][0])) for y in range(K)]
    C = set()
    for a in range(1, min(len(mus), K + 1) + 1):
        for Aset in itertools.combinations(mus, a):
            for Fset in itertools.combinations(range(K), K + 1 - a):
                for vals in itertools.product(*[pts[y] for y in Fset]):
                    rows = [list(mu) + [F(-1)] for mu in Aset] + [[F(int(i == y)) for i in range(K)] + [F(0)] for y in Fset]
                    sol = solve(rows, [F(0)] * a + list(vals))
                    if sol is not None and 0 <= sol[-1] <= 1:
                        C.add(sol[-1])
    return C


def kinks(inst, N=240):
    """Kinks pinned exactly: candidate points are intersections of the lines of segments near each slope change; a
    candidate x is a kink iff the one-sided slopes at x differ (eps = 1/(N*10^4)) and G(x) matches both neighbouring lines."""
    ws = [F(j, N) for j in range(N + 1)]
    g = [G(inst, w) for w in ws]
    s = [(g[i + 1] - g[i]) * N for i in range(N)]
    line = lambda i: (s[i], g[i] - s[i] * ws[i])  # noqa: E731
    eps = F(1, N * 10 ** 4)
    found, unresolved = set(), 0
    for i in range(1, N):
        if s[i] == s[i - 1]:
            continue
        hit = False
        cands = [ws[i]] + [(l2[1] - l1[1]) / (l1[0] - l2[0]) for j1, j2 in ((i - 2, i), (i - 1, i + 1), (i - 2, i + 1))
                           if 0 <= j1 and j2 < N for l1, l2 in [(line(j1), line(j2))] if l1[0] != l2[0]]
        for x in cands:
            if not ws[i - 1] <= x <= ws[i + 1] or x - eps < 0 or x + eps > 1:
                continue
            gx, gl, gr = G(inst, x), G(inst, x - eps), G(inst, x + eps)
            if (gx - gl) / eps != (gr - gx) / eps:
                found.add(x); hit = True
        unresolved += not hit
    return sorted(found), unresolved, None


def rand_inst(K, M):
    d = rng.choice([2, 3, 4])
    S = sorted({F(0), F(1)} | {F(rng.randint(1, d - 1), d) for _ in range(rng.randint(1, 3))} if d > 1 else {F(0), F(1)})
    mus = []
    for _ in range(M):
        dd = rng.choice([2, 3, 4]); cuts = sorted(rng.choices(range(dd + 1), k=K - 1))
        mus.append([F(b - a, dd) for a, b in zip([0] + cuts, cuts + [dd])])
    fs = []
    for _ in range(K):
        pts = S
        sl = sorted(F(rng.randint(-30, 10), rng.randint(1, 4)) for _ in range(len(pts) - 1))
        v = [F(rng.randint(0, 10))]
        for i, s_ in enumerate(sl):
            v.append(v[-1] + s_ * (pts[i + 1] - pts[i]))
        fs.append((pts, v))
    mbar = [F(rng.randint(1, 9)) for _ in range(K)]
    tot = sum(mbar)
    return dict(K=K, mus=mus, fs=fs, mbar=[m / tot for m in mbar])


res = dict(instances=0, kinks=0, in_C=0, not_in_C=[], unresolved=0)
named = {
    "H3": dict(K=3, mus=[[F(1, 2), F(1, 4), F(1, 4)], [F(1, 4), F(0), F(3, 4)]],
               fs=[([F(0), F(1)], [F(0), F(-1)]), ([F(0), F(1)], [F(0), F(-1, 10)]), ([F(0), F(1)], [F(0), F(-1)])], mbar=[F(1, 3)] * 3),
    "qcap_q=1/3": dict(K=2, mus=[[F(1), F(0)], [F(2, 3), F(1, 3)]],
                       fs=[([F(0), F(1, 2), F(1)], [F(0), F(-1), F(-3, 2)]), ([F(0), F(1, 2), F(1)], [F(0), F(-2), F(-5, 2)])], mbar=[F(1, 2), F(1, 2)]),
}
for nm, inst in named.items():
    k, u, _ = kinks(inst); C = candidates(inst)
    res[nm] = dict(kinks=list(map(str, k)), all_in_C=all(x in C for x in k), unresolved=u)
    print(nm, res[nm], flush=True)
for K, M in itertools.product((2, 3), (1, 2, 3)):
    for _ in range(10):
        inst = rand_inst(K, M)
        k, u, first = kinks(inst); C = candidates(inst)
        res["instances"] += 1; res["kinks"] += len(k); res["unresolved"] += u
        for x in k:
            if x in C:
                res["in_C"] += 1
            else:
                res["not_in_C"].append(dict(K=K, M=M, kink=str(x), mus=[list(map(str, m)) for m in inst["mus"]]))
    print(K, M, {a: (len(b) if isinstance(b, list) else b) for a, b in res.items() if a not in named}, flush=True)
res["n_not_in_C"] = len(res["not_in_C"])
OUT.write_text(json.dumps(res, indent=1))
