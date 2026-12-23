"""Conjecture scan: B=3, d=1, c=k=0, symmetric chain with r=2*eta-1. Compares rho_Gamma at T=150 with (1-r)/(4+2r).
Output: results/b3_limit_scan_v1.txt"""
import sys
sys.path.insert(0,'scripts/paper4_continuation/rbdp/iid_failure'); sys.path.insert(0,'scripts/paper4_continuation/rbdp/real_data')
from iidlib import Chain
from runner import solver_policy
B=3;T=150
for r in [0.05,0.1,0.2,0.3,0.4,0.5,0.55,0.6,0.65,0.7,0.8]:
  for (e,al) in [(0.1,0.1),(0.2,0.1),(0.1,0.05)]:
    eta=(1+r)/2
    ch=Chain(eta,eta,e,1-e,0.5,T,B,0.0,0.0)
    A=solver_policy(ch,al,'causal'); I=solver_policy(ch,al,'iid')
    rho=(A['U']-I['U'])/(A['C0']-I['U']); f=(1-r)/(4+2*r)
    print(f"r={r:.2f} e={e} a={al} rho={rho:.5f} (1-r)/(4+2r)={f:.5f} diff={rho-f:+.5f}",flush=True)
