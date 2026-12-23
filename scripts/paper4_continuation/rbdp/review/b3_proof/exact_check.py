"""Exact rational checks (Fractions) of the slope recursion at B=3: T-uniform upper bounds and node values."""
import sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
sys.setrecursionlimit(100000)
from fractions import Fraction as Fr
from slope import make

T = int(sys.argv[1])
for (r, e) in [(Fr(1, 3), Fr(1, 10)), (Fr(1, 2), Fr(1, 10)), (Fr(3, 5), Fr(1, 5)), (Fr(1, 10), Fr(3, 10)), (Fr(11, 20), Fr(1, 10))]:
    F, S, g = make(r, e, T, exact=True)
    u = g * r / (1 - r * r); v1 = g * r / (2 * (1 - r))
    sa = S(Fr(1), Fr(0), 1, 3, 'causal'); si = S(Fr(1), Fr(0), 1, 3, 'iid')
    V2 = u * (1 + r) + v1 * (1 + g * r)
    node = F(1 + g * r, g * r * (1 + r), 3, 1)     # cylinder {Y1=1 at 1, Y2=0 at 2}, promote at 3, one free label
    fm = F(Fr(1), r * g, 2, 2); fp = F(Fr(1), -r * g, 2, 2)
    print(f"r={r} e={e} T={T}: SA<=3v1 {sa <= 3*v1} (3v1-SA={float(3*v1-sa):.3e}); SI<=(2+r)u {si <= (2+r)*u} "
          f"(gap {float((2+r)*u-si):+.3e}); SI==F2(z-) {si == fm}; SA==(F2(z-)+F2(z+))/2 {sa == (fm+fp)/2}; "
          f"node {{1,0}} value={float(node):.6f} vs V2*={float(V2):.6f}, (2+r)u={float((2+r)*u):.6f}")
