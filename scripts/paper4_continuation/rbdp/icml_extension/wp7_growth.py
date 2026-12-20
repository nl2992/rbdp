"""R13 / WP7.10-7.13: |C_n| and denominators of the null-determined candidate sets."""
import itertools, json, math
from fractions import Fraction as F
from pathlib import Path

OUT = Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/icml_extension/wp7_growth.json"
LIMIT = 3_000_000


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


def step(C, mus):
    K, pts, out = len(mus[0]), sorted(C), set(C)
    for mu in mus:  # a = 1: w' = mu . w, all coordinates in C (sumset)
        S = {F(0)}
        for m in mu:
            S = {s + m * x for s in S for x in pts}
        out |= {x for x in S if 0 <= x <= 1}
    for a in range(2, min(len(mus), K + 1) + 1):
        for Aset in itertools.combinations(mus, a):
            for Fset in itertools.combinations(range(K), K + 1 - a):
                if len(pts) ** len(Fset) > LIMIT:
                    return None
                for vals in itertools.product(pts, repeat=len(Fset)):
                    rows = [list(mu) + [F(-1)] for mu in Aset] + [[F(int(i == y)) for i in range(K)] + [F(0)] for y in Fset]
                    sol = solve(rows, [F(0)] * a + list(vals))
                    if sol is not None and all(0 <= x <= 1 for x in sol):
                        out.add(sol[-1])
    return out


if __name__ == "__main__":
    NULLS = {
        "cap q=1/2": [[F(1), F(0)], [F(1, 2), F(1, 2)]],
        "cap q=1/3": [[F(1), F(0)], [F(2, 3), F(1, 3)]],
        "categorical (1/3,1/3,1/3)": [[F(1, 3)] * 3],
        "H3": [[F(1, 2), F(1, 4), F(1, 4)], [F(1, 4), F(0), F(3, 4)]],
        "3-vertex K=3": [[F(1, 2), F(1, 4), F(1, 4)], [F(1, 4), F(1, 2), F(1, 4)], [F(1, 3)] * 3],
    }
    res = {}
    for nm, mus in NULLS.items():
        C, rows = {F(0), F(1)}, []
        for n in range(1, 5):
            C2 = step(C, mus)
            if C2 is None:
                rows.append(dict(n=n, status="not computed (enumeration limit)")); break
            C = C2
            rows.append(dict(n=n, size=len(C), max_den=max(x.denominator for x in C)))
            print(nm, rows[-1], flush=True)
        res[nm] = rows
    res["check_cap_half_is_dyadic"] = all(r.get("size") == 2 ** r["n"] + 1 for r in res["cap q=1/2"] if "size" in r)
    print(res["check_cap_half_is_dyadic"])
    OUT.write_text(json.dumps(res, indent=1))
