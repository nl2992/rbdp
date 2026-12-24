"""Fast finite-T B=3 slope recursion (same recursion as slope.py, k=0 layer in closed form).
Returns Sigma^A_3, Sigma^I_3 at root and Sigma^A_2 at z_-=(1,rg), z_+=(1,-rg) at time 2."""
import sys, math
def run(r, e, T):
    rho=-r; g=(1-2*e)**2; r2=r*r
    def F0(D,m,t):
        N=T-t+1
        if N<=0: return 0.0
        if m>0: return m*(1-r2**((N+1)//2))/(1-r2)
        return -m*r*(1-r2**(N//2))/(1-r2)
    def lev1(D,m0,t0):
        # arrays indexed t-t0 for t in t0..T+1 : F1, SA1, SI1
        n=T-t0+2; F=[0.0]*n; A=[0.0]*n; I=[0.0]*n
        for t in range(T,t0-1,-1):
            i=t-t0; m=m0*rho**i
            fm=F0(D-m,rho*(m-g*D),t+1); fp=F0(D+m,rho*(m+g*D),t+1)
            F[i]=max(m,0)+max(F[i+1],(fm+fp)/2)
            A[i]=max(F[i],A[i+1],fp,(fm+fp)/2)
            I[i]=max(F[i],I[i+1],fm,fp)
        return F,A,I
    def lev2(D,m0,t0):
        n=T-t0+2; F=[0.0]*n; A=[0.0]*n; I=[0.0]*n
        for t in range(T,t0-1,-1):
            i=t-t0; m=m0*rho**i
            if t+1<=T:
                cm=lev1(D-m,rho*(m-g*D),t+1); cp=lev1(D+m,rho*(m+g*D),t+1)
                fm,am,im=cm[0][0],cm[1][0],cm[2][0]; fp,ap,ip=cp[0][0],cp[1][0],cp[2][0]
            else: fm=am=im=fp=ap=ip=0.0
            F[i]=max(m,0)+max(F[i+1],(fm+fp)/2)
            A[i]=max(F[i],A[i+1],ap,(am+ap)/2)
            I[i]=max(F[i],I[i+1],im,ip)
        return F,A,I
    # root: only query at time 1 or promote at 1 (root invariant; later starts are dominated by shorter horizon)
    SA=SI=0.0; best=None
    F3=0.0;A3=0.0;I3=0.0
    for t in range(T,0,-1):
        if t+1<=T:
            cm=lev2(1.0,-rho*g,t+1) if False else lev2(1.0,rho*(0-g),t+1); cp=lev2(1.0,rho*g,t+1)
            fm,am,im=cm[0][0],cm[1][0],cm[2][0]; fp,ap,ip=cp[0][0],cp[1][0],cp[2][0]
        else: fm=am=im=fp=ap=ip=0.0
        F3=max(F3,(fm+fp)/2)  # m=0 at root
        A3=max(F3,A3,ap,(am+ap)/2); I3=max(F3,I3,im,ip)
        if t==1: sm,sp=am,ap
        if t<T-2 and t>3: break_ok=True
    return A3,I3,sm,sp
if __name__=='__main__':
    r=float(sys.argv[1]);e=float(sys.argv[2]);T=int(sys.argv[3])
    print(run(r,e,T))
