import sys,time
R=__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'../../../../..'))+'/'
sys.path.insert(0,R+'scripts/paper4_continuation/rbdp/iid_failure'); sys.path.insert(0,R+'scripts/paper4_continuation/rbdp/real_data')
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from iidlib import Chain
from runner import solver_policy
from rA_fast import run
T=int(sys.argv[1]); als=[float(x) for x in sys.argv[3].split(',')]
for x in sys.argv[2].split(';'):
    r,e=map(float,x.split(','))
    eta=(1+r)/2; ch=Chain(eta,eta,e,1-e,0.5,T,3,0.0,0.0)
    a,i,_,_=run(r,e,T)
    for al in als:
        t0=time.time()
        A=solver_policy(ch,al,'causal'); I=solver_policy(ch,al,'iid')
        vA=(A['C0']-A['U'])/al; vI=(A['C0']-I['U'])/al
        rho=(A['U']-I['U'])/(A['C0']-I['U'])
        print(f"T={T} r={r} e={e} al={al}: solver rho={rho:.7f} recursion rho={1-a/i:.7f} | solver vA/vI={vA/vI:.7f}; scale vA/SA={vA/a:.6f} vI/SI={vI/i:.6f} ({time.time()-t0:.0f}s)",flush=True)
