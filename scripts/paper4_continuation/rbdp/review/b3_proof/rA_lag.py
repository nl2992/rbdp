"""i.i.d. Lagrangian: W(lam)=sup_plans [gain - lam*risk_iid]. Same state recursion as slope.py.
Tracks risk of the chosen plan (ties -> larger risk unless flag). Returns (W, risk, gain)."""
import sys
def run(r,e,T,lam):
    rho=-r; g=(1-2*e)**2; r2=r*r
    def F0(m,t):
        N=T-t+1
        if N<=0: return 0.0
        if m>0: return m*(1-r2**((N+1)//2))/(1-r2)
        return -m*r*(1-r2**(N//2))/(1-r2)
    def best(opts):  # opts list of (val,risk)
        return max(opts, key=lambda p:(round(p[0],12),p[1]))
    # W0(z,t)=max(F0-lam,0): promote now or never (F0 decreasing in waiting); prob weights 1/2 per label
    def W0(D,m,t):
        v=F0(m,t)-lam
        return (v,1.0) if v>0 else (0.0,0.0)
    def F1arr(D,m0,t0):
        n=T-t0+2; F=[0.0]*n
        for t in range(T,t0-1,-1):
            i=t-t0; m=m0*rho**i
            fm=F0(rho*(m-g*D),t+1); fp=F0(rho*(m+g*D),t+1)
            F[i]=max(m,0)+max(F[i+1],(fm+fp)/2+0*D)
        return F
    def lev1(D,m0,t0):
        F=F1arr(D,m0,t0); n=len(F); W=[(0.0,0.0)]*n
        for t in range(T,t0-1,-1):
            i=t-t0; m=m0*rho**i
            a=W0(D-m,rho*(m-g*D),t+1); b=W0(D+m,rho*(m+g*D),t+1)
            q=((a[0]+b[0])/2,(a[1]+b[1])/2)
            W[i]=best([(F[i]-lam,1.0),W[i+1],q])
        return F,W
    def lev2(D,m0,t0):
        n=T-t0+2; F=[0.0]*n; W=[(0.0,0.0)]*n
        for t in range(T,t0-1,-1):
            i=t-t0; m=m0*rho**i
            if t+1<=T:
                cm=lev1(D-m,rho*(m-g*D),t+1); cp=lev1(D+m,rho*(m+g*D),t+1)
                fq=(cm[0][0]+cp[0][0])/2; wq=((cm[1][0][0]+cp[1][0][0])/2,(cm[1][0][1]+cp[1][0][1])/2)
            else: fq=0.0; wq=(0.0,0.0)
            F[i]=max(m,0)+max(F[i+1],fq)
            W[i]=best([(F[i]-lam,1.0),W[i+1],wq])
        return F,W
    F3=0.0; W3=(0.0,0.0)
    for t in range(T,0,-1):
        if t+1<=T:
            cm=lev2(1.0,r*g,t+1); cp=lev2(1.0,-r*g,t+1)
            fq=(cm[0][0]+cp[0][0])/2; wq=((cm[1][0][0]+cp[1][0][0])/2,(cm[1][0][1]+cp[1][0][1])/2)
        else: fq=0.0; wq=(0.0,0.0)
        F3=max(F3,fq); W3=best([(F3-lam,1.0),W3,wq])
    return W3[0],W3[1],W3[0]+lam*W3[1]
if __name__=='__main__':
    r=float(sys.argv[1]);e=float(sys.argv[2]);T=int(sys.argv[3])
    for lam in [float(x) for x in sys.argv[4].split(',')]:
        W,R,G=run(r,e,T,lam); print(f"lam={lam:.5f} W={W:.7f} risk={R:.6f} gain={G:.7f} gain/risk={G/R if R else 0:.6f}",flush=True)
