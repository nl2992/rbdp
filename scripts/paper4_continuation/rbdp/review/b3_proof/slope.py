"""Slope recursion on the unnormalised (D,m) system. d=1, c=k=0, symmetric chain rho=-r, g=(1-2e)^2.
State at time t: (D,m) with m = a*E[X_t prod(1+a s_i X_{u_i})]; payoff of a promoted round = m^+.
Query at t with sign v: child at t+1 = (D+v m, rho*(m+g v D)), weight 1/2.
F_k: free value (promoted). Sig^X_k: sup gain/risk ratio. Ratios are in units where VOI/alpha = Sig."""
import sys
from functools import lru_cache

def make(r, e, T, exact=False):
    if exact:
        from fractions import Fraction as Fr
        r = Fr(r); e = Fr(e)
    rho = -r; a = 1 - 2 * e; g = a * a
    pos = lambda x: x if x > 0 else 0 * x

    @lru_cache(maxsize=None)
    def F(D, m, t, k):
        if t > T:
            return 0 * D
        best = F(D, rho * m, t + 1, k)
        if k:
            q = (F(D - m, rho * (m - g * D), t + 1, k - 1) + F(D + m, rho * (m + g * D), t + 1, k - 1)) / 2
            best = max(best, q)
        return pos(m) + best

    @lru_cache(maxsize=None)
    def S(D, m, t, k, mode):
        if t > T:
            return 0 * D
        best = max(F(D, m, t, k), S(D, rho * m, t + 1, k, mode))
        if k:
            sm = S(D - m, rho * (m - g * D), t + 1, k - 1, mode)
            sp = S(D + m, rho * (m + g * D), t + 1, k - 1, mode)
            q = max(sm, sp) if mode == 'iid' else max(sp, (sm + sp) / 2)
            best = max(best, q)
        return best
    return F, S, g

if __name__ == '__main__':
    r = float(sys.argv[1]); e = float(sys.argv[2]); T = int(sys.argv[3]); B = int(sys.argv[4])
    F, S, g = make(r, e, T)
    sa = S(1.0, 0.0, 1, B, 'causal'); si = S(1.0, 0.0, 1, B, 'iid')
    u = g * r / (1 - r * r)
    print(f"SA={sa:.10f} SI={si:.10f} rho={1-sa/si:.10f}  SA/u={sa/u:.6f} SI/u={si/u:.6f} conj rho={(1-r)/(2+(B-1)*(1+r)):.10f}")
