"""WP6.1: symbolic and numeric checks of the algebra in drafts/app_evidence_v2.tex (independent of evidence_gap_v2/)."""
import random

import sympy as sp

r, g, B, n = sp.symbols("r g B n", positive=True)
v1 = g * r / (2 * (1 - r)); kap = 2 * v1; G0 = g * r / (1 - r**2); G1 = r * G0  # noqa: E702
chk = {}
chk["G0+G1=2v1"] = sp.simplify(G0 + G1 - 2 * v1) == 0
chk["v1-G1"] = sp.simplify(v1 - G1 - g * r / (2 * (1 + r))) == 0
A1 = (B - 1) * v1 + G1
A = lambda m: (1 + kap) ** (m - 2) * ((1 + kap) * (B - m) * v1 + G1 + kap * r**2 / (1 - r**2))  # noqa: E731
h = (2 * r / (1 - r**2)) / (1 + kap)
chk["A_n factorisation"] = sp.simplify(sp.expand((A(n) - (1 + kap) ** (n - 1) * v1 * (B - n + h)) / (1 + kap) ** (n - 2))) == 0
chk["A2<=A1 <=> kap(B-2)v1+kap r^2/(1-r^2)<=v1"] = sp.simplify((A1 - A(2)) - (v1 - kap * (B - 2) * v1 - kap * r**2 / (1 - r**2))) == 0
chk["(E.8)/(1-r^2) == 2(B-2)v1 <= 1-2r^2/(1-r^2)"] = sp.simplify((B - 2) * g * r * (1 + r) / (1 - r**2) - 2 * (B - 2) * v1) == 0 and sp.simplify((1 - 3 * r**2) / (1 - r**2) - (1 - 2 * r**2 / (1 - r**2))) == 0
s_ = sp.symbols("s"); a = sp.sqrt(g)
rng = random.Random(1)
fA1 = sp.lambdify((r, g, B), A1)
fA = sp.lambdify((r, g, B, n), A(n))
bad = {"E8=>E9": 0, "kap h<=2r^2/(1-r^2)": 0, "A monotone under E8": 0, "log growth>=lam^2/2": 0, "pstar form": 0}
for _ in range(20000):
    rv, gv = rng.uniform(0.01, 0.99), rng.uniform(0.01, 0.99)
    av = gv ** 0.5
    v = gv * rv / (2 * (1 - rv)); k = 2 * v
    Bmax = 2 + (1 - 3 * rv**2) / (gv * rv * (1 + rv))
    if Bmax >= 2:
        Bv = rng.randint(2, max(2, int(Bmax)))
        if (Bv - 2) * gv * rv * (1 + rv) <= 1 - 3 * rv**2:
            if not (Bv - 2) * v <= 1 + (1 - rv) / (2 * (1 + rv)) + 1e-12:
                bad["E8=>E9"] += 1
            seq = [fA1(rv, gv, Bv)] + [fA(rv, gv, Bv, m) for m in range(2, Bv + 1)]
            if any(seq[i + 1] > seq[i] + 1e-12 for i in range(len(seq) - 1)):
                bad["A monotone under E8"] += 1
    hv = (2 * rv / (1 - rv**2)) / (1 + k)
    if k * hv > 2 * rv**2 / (1 - rv**2) + 1e-12:
        bad["kap h<=2r^2/(1-r^2)"] += 1
    lam = gv * rv**2
    import math
    if (1 + lam) / 2 * math.log(1 + lam) + (1 - lam) / 2 * math.log(1 - lam) < lam**2 / 2 - 1e-15:
        bad["log growth>=lam^2/2"] += 1
    sv = 1 - math.log2(1 + av * rv**2)
    for kk in range(1, 12):
        if abs(2**-kk * (1 + av * rv**2) ** (kk - 1) - 2 ** (sv - 1) * (2**-kk) ** sv) > 1e-12:
            bad["pstar form"] += 1
print(chk)
print(bad)
