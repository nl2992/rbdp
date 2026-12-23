"""Numerical checks for the B=3 proof. Uses slope.make (validated against the dense solver)."""
import sys, math
sys.path.insert(0, __import__('os').path.dirname(__file__))
sys.setrecursionlimit(100000)
from slope import make

def consts(r, e):
    a = 1 - 2 * e; g = a * a; u = g * r / (1 - r * r); v1 = g * r / (2 * (1 - r)); return g, u, v1

def rI(g): return (math.sqrt((1 + g) ** 2 + 4 * g) - 1 - g) / (2 * g)
def rA(g): return (math.sqrt((1 + g) ** 2 + 12 * (2 + g)) - 1 - g) / (2 * (2 + g))

mode = sys.argv[1]
if mode == 'grid':
    T = int(sys.argv[2])
    for e in (0.05, 0.1, 0.2, 0.3):
        g = (1 - 2 * e) ** 2
        print(f"e={e} g={g:.4f} r_I={rI(g):.5f} r_A={rA(g):.5f}")
        for r in (0.1, 0.3, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.8, 0.9, 0.95):
            F, S, _ = make(r, e, T); g, u, v1 = consts(r, e)
            sa = S(1.0, 0.0, 1, 3, 'causal'); si = S(1.0, 0.0, 1, 3, 'iid')
            V2 = u * (1 + r) + v1 * (1 + g * r)
            print(f"  r={r:.2f} SA/3v1={sa/(3*v1):.6f} SI/(2+r)u={si/((2+r)*u):.6f} SI/max((2+r)u,V2*)={si/max((2+r)*u,V2):.6f}"
                  f" rho={1-sa/si:.6f} formula={(1-r)/(4+2*r):.6f}")
elif mode == 'phi':
    # check F_k <= Phi_k and Sig^A_k <= Phi_k at all states reachable from root (B=3), finite T
    T = int(sys.argv[2])
    for e in (0.1, 0.2):
        for r in (0.2, 0.5, 0.6, 0.7, 0.75, 0.8, 0.9):
            F, S, _ = make(r, e, T); g, u, v1 = consts(r, e); rho = -r
            ce, co = 1 / (1 - r * r), r / (1 - r * r)
            F0 = lambda D, m: ce * max(m, 0) + co * max(-m, 0)
            Phi = lambda D, m, k: F0(D, m) + k * v1 * D
            worstF = -1e9; worstS = {3: -1e9, 2: -1e9, 1: -1e9}
            # enumerate states: label times relative; states at query/decision times t
            def walk(D, m, t, k):
                global worstF
                if t > T or k == 0: return
                worstF = max(worstF, F(D, m, t, k) - Phi(D, m, k))
                worstS[k] = max(worstS[k], S(D, m, t, k, 'causal') - Phi(D, m, k))
                for v in (-1, 1):
                    walk(D + v * m, rho * (m + g * v * D), t + 1, k - 1)
                if k < 3:
                    walk(D, rho * m, t + 1, k)
            walk(1.0, 0.0, 1, 3)
            print(f"e={e} r={r} rA={rA(g):.4f} max(F-Phi)={worstF:.2e} max(SigA_k-Phi_k): k3={worstS[3]:.2e} k2={worstS[2]:.2e} k1={worstS[1]:.2e}")
elif mode == 'conv':
    e = float(sys.argv[2])
    for r in (1/3, 0.5):
        g, u, v1 = consts(r, e)
        for T in (20, 40, 60, 80, 100):
            F, S, _ = make(r, e, T)
            sa = S(1.0, 0.0, 1, 3, 'causal'); si = S(1.0, 0.0, 1, 3, 'iid')
            fm = F(1.0, r * g, 2, 2); fp = F(1.0, -r * g, 2, 2)
            print(f"r={r:.4f} T={T} SA={sa:.12f} (F2- + F2+)/2={(fm+fp)/2:.12f} 3v1={3*v1:.12f} SI={si:.12f} F2-={fm:.12f} (2+r)u={(2+r)*u:.12f} rho={1-sa/si:.12f}")
elif mode == 'thresh':
    T = int(sys.argv[2])
    for e in (0.1, 0.2):
        g = (1 - 2 * e) ** 2
        def gap(r):
            F, S, _ = make(r, e, T); _, u, v1 = consts(r, e)
            return S(1.0, 0.0, 1, 3, 'iid') - F(1.0, r * g, 2, 2)  # > 0 iff another cylinder beats the {Y1=0} cylinder
        lo, hi = rI(g) - 0.05, rI(g) + 0.05
        for r in (lo, rI(g) - 0.01, rI(g) - 0.002, rI(g) + 0.002, rI(g) + 0.01, hi):
            print(f"e={e} r={r:.5f} SI - F2(z-) = {gap(r):+.3e}   (r_I={rI(g):.6f})")
