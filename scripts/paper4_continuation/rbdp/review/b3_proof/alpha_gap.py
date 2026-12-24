"""B=3 iid side for alpha in (1/4,1/2], r in (r*, r_A]: closed-form items, regimes, predicted limit, and
independent checks (exact state enumeration with gaps {1,2}; dual certificate inequalities on a grid).
Usage: python alpha_gap.py check   |   python alpha_gap.py predict r e alpha"""
import sys, itertools, math

def consts(r, e):
    a = 1 - 2 * e; g = a * a; return g, g * r / (1 - r * r), g * r / (2 * (1 - r))

def rstar(g): return (math.sqrt(1 + 6 * g + g * g) - 1 - g) / (2 * g)
def rA(g): return (math.sqrt((1 + g) ** 2 + 12 * (2 + g)) - 1 - g) / (2 * (2 + g))

def items(r, g):
    """gain/u of every promotion item. P*: promote after Y1 (root risk 1/2, two free labels);
    N*: promote after two labels (risk 1/4, one free label); L*: best leaf below node * (risk 1/8, no free label).
    Labels: first digit Y1, '.' = one idle round before the next query, last digit Y2."""
    h = (1 + r) / 2
    return {'P0': 2 + r, 'P1': 1 + 2 * r,
            'N00': (1 - r) + h * (1 - g * r), 'L00': 1 - r * g + r ** 2 - r ** 3,
            'N01': r * (1 + r) + h * (1 + g * r), 'L01': 1 + r + r ** 2 + g * r,
            'N0.0': 1 + r ** 2 + h * (1 + g * r ** 2), 'L0.0': 1 + r ** 2 + r ** 4 + g * r ** 2,
            'N0.1': r * (1 - r ** 2) + h * (1 - g * r ** 2), 'L0.1': 1 + r - r ** 3 - g * r ** 2,
            'N10': (1 + r) + h * (1 + g * r), 'L10': 1 + g * r + r ** 2 + r ** 3,
            'N11': r * (1 - r) + h * (1 - g * r), 'L11': 1 + r - r ** 2 - g * r,
            'N1.0': (1 - r ** 2) + h * (1 - g * r ** 2), 'L1.0': 1 - r ** 2 * g + r ** 2 - r ** 4,
            'N1.1': r * (1 + r ** 2) + h * (1 + g * r ** 2), 'L1.1': 1 + r + r ** 3 + g * r ** 2}

def regime(r, g):
    I = items(r, g); Z, W, P = I['L01'], I['N0.0'], I['P0']
    if Z <= P: return 'R4' if W > P else 'R1'
    if 3 * W <= Z + 2 * P: return 'R2'
    return 'R3' if Z > W else 'R4'

def H(r, g, b):
    """least concave majorant on [0,1/4] of (0,0),(1/8,Z/8),(1/4,W/4),(1/2,P/2), in units of u"""
    I = items(r, g); Z, W, P = I['L01'], I['N0.0'], I['P0']; R = regime(r, g)
    if R == 'R1': return P * b
    if R == 'R4': return W * b
    if b <= 1 / 8: return Z * b
    return Z / 8 + (b - 1 / 8) * ((4 * P - Z) / 3 if R == 'R2' else 2 * W - Z)

def lim_voi_iid_over_u(r, e, al):
    g, u, v1 = consts(r, e); V2 = items(r, g)['N10']
    return V2 * al if al <= 0.25 else V2 / 4 + H(r, g, al - 0.25)

def lim_rho(r, e, al):
    return 1 - 1.5 * (1 + r) * al / lim_voi_iid_over_u(r, e, al)

# ---------- independent check 1: exact enumeration on the state space (gaps {1,2}), upper concave hull ----------
def hull(pts):
    P = []
    for p in sorted(pts, key=lambda p: (p[0], -p[1])):
        if P and abs(P[-1][0] - p[0]) < 1e-15: continue
        P.append(p)
    Hh = []
    for p in P:
        while len(Hh) >= 2 and (Hh[-1][1] - Hh[-2][1]) * (p[0] - Hh[-2][0]) <= (p[1] - Hh[-2][1]) * (Hh[-1][0] - Hh[-2][0]) + 1e-15:
            Hh.pop()
        Hh.append(p)
    out = [Hh[0]]
    for p in Hh[1:]:
        if p[1] > out[-1][1] + 1e-15: out.append(p)
    return out

def hval(Hh, x):
    for a, b in zip(Hh, Hh[1:]):
        if a[0] <= x <= b[0]: return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])
    return Hh[-1][1]

def state_frontier(r, e, gaps=(0, 1)):
    rho = -r; g, u, v1 = consts(r, e); ce, co = 1 / (1 - r * r), r / (1 - r * r)
    F0 = lambda D, m: ce * max(m, 0) + co * max(-m, 0)
    def node(D, m, k, root=False):
        pts = [(0.0, 0.0), (1.0, F0(D, m) + k * v1 * D)]
        if k:
            for j in ((0,) if root else gaps):
                mm = m * rho ** j
                A, B = [node(D + s * mm, rho * (mm + g * s * D), k - 1) for s in (-1, 1)]
                pts += hull([(0.5 * (a[0] + b[0]), 0.5 * (a[1] + b[1])) for a in A for b in B])
        return hull(pts)
    return node(1.0, 0.0, 3, root=True), u

def certificate_ok(r, g):
    """Check the dual certificate of the write-up at the regime's multipliers (all quantities in units of u)."""
    I = items(r, g); R = regime(r, g); Z, W, P, V2 = I['L01'], I['N0.0'], I['P0'], I['N10']
    lams = {'R1': [P], 'R2': [Z, (4 * P - Z) / 3], 'R3': [Z, 2 * W - Z], 'R4': [W]}[R]
    ok = True
    for lam in lams:
        n = lambda w: max(0.0, (I['L' + w] - lam) / 8, (I['N' + w] - lam) / 4)
        L0 = max(0.0, (P - lam) / 2, n('00') + n('01'), n('0.0') + n('0.1'))
        L1 = max(0.0, (I['P1'] - lam) / 2, n('10') + n('11'), n('1.0') + n('1.1'))
        Hstar = max(0.0, (Z - lam) / 8, (W - lam) / 4, (P - lam) / 2)
        ok &= L0 <= Hstar + 1e-12 and abs(L1 - (V2 - lam) / 4) <= 1e-12
    return ok

if __name__ == '__main__':
    if sys.argv[1] == 'predict':
        r, e, al = map(float, sys.argv[2:5]); g = (1 - 2 * e) ** 2
        print(f"regime={regime(r, g)} lim rho={lim_rho(r, e, al):.6f} lim VOI_I/(alpha u)={lim_voi_iid_over_u(r, e, al) / al:.6f}")
    else:
        worst = 0.0; bad = 0; n = 0
        for i in range(1, 99):
            e = i / 200; g = (1 - 2 * e) ** 2; rs, ra = rstar(g), rA(g)
            for k in range(1, 41):
                r = rs + (ra - rs) * k / 40; n += 1
                bad += not certificate_ok(r, g)
                if k % 8 == 0:
                    Hh, u = state_frontier(r, e)
                    for al in (0.26, 0.3, 0.35, 0.375, 0.4, 0.45, 0.5):
                        worst = max(worst, abs(hval(Hh, al) / u - lim_voi_iid_over_u(r, e, al)))
        print(f"{n} cells: certificate failures={bad}; max |state-enumeration frontier - closed form| = {worst:.2e}")
        # also: allowing gaps up to 40 (j=0..39) changes nothing
        for (r, e) in [(0.6, 0.1), (0.75, 0.1), (0.79, 0.1), (0.86, 0.2)]:
            H2, u = state_frontier(r, e, gaps=tuple(range(40))); H1, _ = state_frontier(r, e)
            print(f"  r={r} e={e}: max diff gaps{{1..40}} vs gaps{{1,2}} over alpha grid =",
                  max(abs(hval(H2, a) - hval(H1, a)) / u for a in [i / 100 for i in range(1, 101)]))
