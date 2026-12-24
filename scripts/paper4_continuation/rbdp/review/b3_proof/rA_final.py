"""B=3 above r_A: closed form vs finite-T recursion (upper bound, Lemma 1) vs explicit plans (lower bound).
usage: rA_final.py "r,e,T;r,e,T;..." """
import sys, math
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from rA_fast import run
def roots(g):
    rs=(math.sqrt(1+6*g+g*g)-1-g)/(2*g); rA=(math.sqrt((1+g)**2+12*(2+g))-1-g)/(2*(2+g))
    f=lambda r:(2+g)*r**3+g*r*r-r-1; lo,hi=0.0,1.0
    for _ in range(200):
        mid=(lo+hi)/2; (lo,hi)=(mid,hi) if f(mid)<0 else (lo,mid)
    return rs,rA,lo
def closed(r,e):
    g=(1-2*e)**2; u=g*r/(1-r*r); v1=g*r/(2*(1-r))
    sm=max(u+2*v1, r*u*(1+r)+v1*(1+g*r)); sp=max(r*u+2*v1, r*u*(1+r*r)+v1*(1+g*r*r))
    SA=(sm+sp)/2; V2=u*(1+r)+v1*(1+g*r); SI=max((2+r)*u,V2)
    return g,u,v1,SA,SI
def rho_formula(r,g):
    rs,rA,rB=roots(g)
    if r<=rs: return (1-r)/(2*(2+r))
    if r<=rA: return g*r/(3+g*r)
    if r<=rB: return (3-(1-g)*r-(2-g)*r*r)/(2*(1+r)*(3+g*r))
    return (4+g*r-2*r*r-(2+g)*r**3)/(2*(1+r)*(3+g*r))
def plans(r,e,T):
    """finite-T ratios of the explicit risk-1/2 adaptive plans (promotion only at rounds with m>=0)."""
    rho=-r; g=(1-2*e)**2; r2=r*r
    def F0(m,t):
        N=T-t+1
        if N<=0: return 0.0
        return m*(1-r2**((N+1)//2))/(1-r2) if m>0 else -m*r*(1-r2**(N//2))/(1-r2)
    def F1(D,m0,t0):   # promoted at t0 with state (D,m0), one free label, value from t0 (m0>=0 assumed)
        n=T-t0+2; F=[0.0]*n
        for t in range(T,t0-1,-1):
            i=t-t0; m=m0*rho**i
            F[i]=max(m,0)+max(F[i+1],(F0(rho*(m-g*D),t+1)+F0(rho*(m+g*D),t+1))/2)
        return F[0]
    def F2(D,m0,t0):
        n=T-t0+2; F=[0.0]*n
        for t in range(T,t0-1,-1):
            i=t-t0; m=m0*rho**i
            q=(F1(D-m,rho*rho*(m-g*D),t+2)+F1(D+m,rho*rho*(m+g*D),t+2))/2 if t+2<=T else 0.0  # child waits one round if m<0
            # exact: child at t+1 with m'=rho(m+gsD); if m'<0 its round-(t+1) payoff is 0 under 1{w>0}, then continues
            cm=rho*(m-g*D); cp=rho*(m+g*D)
            def val(Dc,mc,tc):
                if tc>T: return 0.0
                return F1(Dc,mc,tc) if mc>=0 else F1(Dc,rho*mc,tc+1)
            q=(val(D-m,cm,t+1)+val(D+m,cp,t+1))/2 if t+1<=T else 0.0
            F[i]=max(m,0)+max(F[i+1],q)
        return F[0]
    # branch -: z_- = (1, rg) at 2; query at 2, unforced child (1+gr, -gr(1+r)) at 3; promote at 4 (m>0 there)
    gm=F1(1+g*r, r*g*r*(1+r), 4)
    # branch +, plan I: z_+=(1,-rg) at 2; promote at 3 where m=r^2 g >0, with 2 free labels, mass 1/2
    gpI=F2(1.0, r*r*g, 3)
    # branch +, plan II: wait to 3 (m=r^2 g), query at 3, unforced child (1+r^2 g, -r g(1+r^2)) at 4; promote at 5
    gpII=F1(1+r*r*g, r*r*g*(1+r*r), 5)
    return (gm+gpI)/2, (gm+gpII)/2
for x in sys.argv[1].split(';'):
    r,e,T=x.split(','); r=float(r); e=float(e); T=int(T)
    g,u,v1,SA,SI=closed(r,e); rs,rA,rB=roots(g)
    a,i,_,_=run(r,e,T); pI,pII=plans(r,e,T)
    print(f"r={r} e={e} T={T} [r*={rs:.5f} rA={rA:.5f} rB={rB:.5f}] SA_lim={SA:.7f} recur={a:.7f} planI={pI:.7f} planII={pII:.7f} "
          f"ok(plan<=recur<=lim)={max(pI,pII)<=a+1e-12 and a<=SA+1e-12} | SI_lim={SI:.7f} recur={i:.7f} | rho_lim={1-SA/SI:.6f} formula={rho_formula(r,g):.6f} rho_T={1-a/i:.6f} SA/3v1={SA/(3*v1):.5f}",flush=True)
