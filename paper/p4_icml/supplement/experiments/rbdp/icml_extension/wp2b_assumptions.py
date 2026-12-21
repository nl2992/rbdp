"""WP2B (2.6-2.10): the (H2)-(H4) one-query programmes of prop:needed, in exact rational arithmetic.
G(w) = max savings over splits; LP solved exactly by vertex enumeration (all d-subsets of constraints as equalities).
G is an LP value, hence concave and piecewise linear in w: it already is its own randomised/convexified value (2.8).
Breakpoints are found from exact slopes on the grid w = k/N and confirmed at the claimed point."""
import itertools, json
from fractions import Fraction as F
from pathlib import Path

OUT = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/icml_extension/wp2/assumptions.json"


def solve(A, b):  # exact Gaussian elimination; None if singular
    n = len(A); M = [list(map(F, r)) + [F(v)] for r, v in zip(A, b)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return None
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def lp_max(c, A, b):  # max c.x s.t. A x <= b
    d, best = len(c), None
    for S in itertools.combinations(range(len(A)), d):
        x = solve([A[i] for i in S], [b[i] for i in S])
        if x is None or any(sum(a * xi for a, xi in zip(A[i], x)) > b[i] for i in range(len(A))):
            continue
        v = sum(ci * xi for ci, xi in zip(c, x))
        best = v if best is None or v > best else best
    return best


def box(d):  # 0 <= x_i <= 1 for the first d coordinates
    A, b = [], []
    for i in range(d):
        e = [0] * d; e[i] = 1; A.append(e); b.append(1)
        e = [0] * d; e[i] = -1; A.append(e); b.append(0)
    return A, b


def H2(w):  # robust objective: max t, t <= w1, t <= 3 w0; w0 <= w, (w0 + w1)/2 <= w   (x = w0, w1, t)
    A, b = box(2); A = [r + [0] for r in A]
    A += [[0, -1, 1], [-3, 0, 1], [1, 0, 0], [F(1, 2), F(1, 2), 0], [0, 0, -1]]; b += [0, 0, w, w, 0]
    return lp_max([0, 0, 1], A, b)


def H3(w):  # three outcomes, null spanned by mu = (1/2, 1/4, 1/4), nu = (1/4, 0, 3/4); savings w0 + w1/10 + w2
    A, b = box(3)
    A += [[F(1, 2), F(1, 4), F(1, 4)], [F(1, 4), 0, F(3, 4)]]; b += [w, w]
    return lp_max([1, F(1, 10), 1], A, b)


def H4(w, kappa, eps=F(1, 2)):  # promotion uses kappa units: kappa w0 <= w, kappa (w0 + w1)/2 <= w; savings eps w0 + w1
    A, b = box(2)
    A += [[kappa, 0], [kappa / 2, kappa / 2]]; b += [w, w]
    return lp_max([eps, 1], A, b)


def kinks(G, N=240):
    ws = [F(k, N) for k in range(N + 1)]; v = [G(w) for w in ws]
    s = [(v[i + 1] - v[i]) * N for i in range(N)]
    return [(str(ws[i]), str(s[i - 1]), str(s[i])) for i in range(1, N) if s[i] != s[i - 1]]


def lattice_D1(x):
    return F(x) in (F(0), F(1, 2), F(1))


res = {}
res["H2"] = kinks(H2)
res["H3"] = kinks(H3)
res["H4"] = {str(k): kinks(lambda w, k=k: H4(w, k)) for k in (F(3, 5), F(7, 10), F(4, 5), F(9, 10))}
# identical programmes with the intended assumption restored (2.7): H2 with one law, H4 with kappa = 1
res["H2_restored_single_law"] = kinks(lambda w: lp_max([0, 1], *(lambda A, b: (A + [[1, 0], [F(1, 2), F(1, 2)]], b + [w, w]))(*box(2))))
res["H4_restored_kappa1"] = kinks(lambda w: H4(w, F(1)))
for k, v in res.items():
    print(k, v)
checks = {
    "H2 kink at 2/3, slope 3/2 -> 0": any(x[0] == "2/3" and x[1] == "3/2" and x[2] == "0" for x in res["H2"]),
    "H3 kink at 5/8, slope 12/5 -> 8/5": any(x[0] == "5/8" and x[1] == "12/5" and x[2] == "8/5" for x in res["H3"]),
    "H4 kink at kappa/2 for each kappa": all(any(F(x[0]) == F(k) / 2 for x in v) for k, v in res["H4"].items()),
    "restored H2 kinks in D_1": all(lattice_D1(x[0]) for x in res["H2_restored_single_law"]),
    "restored H4 kinks in D_1": all(lattice_D1(x[0]) for x in res["H4_restored_kappa1"]),
}
print(checks)
OUT.write_text(json.dumps(dict(kinks=res, checks=checks), indent=1))
