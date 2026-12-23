import sys; sys.path.insert(0,__import__('os').path.dirname(__file__)); sys.setrecursionlimit(100000)
from slope import make
def trace_free(F, rho, g, D, m, t, k, T):
    """query times chosen by the free continuation (first branch v=-1 path shown)"""
    out=[]
    while t<=T and k:
        wait=F(D,rho*m,t+1,k); q=(F(D-m,rho*(m-g*D),t+1,k-1)+F(D+m,rho*(m+g*D),t+1,k-1))/2
        if q>=wait-1e-15: out.append(t); D,m,k=D-m,rho*(m-g*D),k-1
        else: m=rho*m
        t+=1
    return out
for (r,e,T) in [(1/3,0.1,60),(0.5,0.1,60),(0.6,0.1,60)]:
    F,S,g=make(r,e,T); rho=-r; u=g*r/(1-r*r); v1=g*r/(2*(1-r))
    si=S(1.,0.,1,3,'iid'); sa=S(1.,0.,1,3,'causal')
    fm=F(1.,r*g,2,2); fp=F(1.,-r*g,2,2); node=F(1+g*r,g*r*(1+r),3,1)
    print(f"r={r} e={e} T={T}: SI={si:.10f} F2(z-)={fm:.10f} node(Y1=1,Y2=0)={node:.10f} | SA={sa:.10f} (F2(z-)+F2(z+))/2={(fm+fp)/2:.10f}")
    print("   free label times after {Y1=0} (along v=-1 path):", trace_free(F,rho,g,1.,r*g,2,2,T),
          " after {Y1=1,Y2=0}:", trace_free(F,rho,g,1+g*r,g*r*(1+r),3,1,T))
