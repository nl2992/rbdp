import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from rA_fast import run
def closed(r,e):
    g=(1-2*e)**2; u=g*r/(1-r*r); v1=g*r/(2*(1-r))
    sm=max(u+2*v1, r*u*(1+r)+v1*(1+g*r)); sp=max(r*u+2*v1, r*u*(1+r*r)+v1*(1+g*r*r))
    SA=(sm+sp)/2; V2=u*(1+r)+v1*(1+g*r); SI=max((2+r)*u,V2)
    return g,u,v1,sm,sp,SA,SI
cells=[(float(a),float(b)) for a,b in (x.split(',') for x in sys.argv[2].split(';'))]
for (r,e) in cells:
    g,u,v1,sm,sp,SA,SI=closed(r,e)
    for T in [int(x) for x in sys.argv[1].split(',')]:
        a,i,smT,spT=run(r,e,T)
        print(f"r={r} e={e} T={T}: SA {a:.7f} (lim {SA:.7f}, gap {SA-a:.1e}) SI {i:.7f} (lim {SI:.7f}, gap {SI-i:.1e}) s- {smT:.6f}/{sm:.6f} s+ {spT:.6f}/{sp:.6f} rho {1-a/i:.6f} -> {1-SA/SI:.6f}  SA/3v1={a/(3*v1):.5f}->{SA/(3*v1):.5f}",flush=True)
