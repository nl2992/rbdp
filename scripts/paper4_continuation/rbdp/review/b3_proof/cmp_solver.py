import sys
sys.path.insert(0,'scripts/paper4_continuation/rbdp/iid_failure'); sys.path.insert(0,'scripts/paper4_continuation/rbdp/real_data')
sys.path.insert(0,'scripts/paper4_continuation/rbdp/review/b3_proof')
from iidlib import Chain
from runner import solver_policy
from slope import make
T=24
for B in (2,3):
 for (r,e,al) in [(0.5,0.1,0.1),(0.6,0.1,0.1),(0.3,0.2,0.1),(0.8,0.1,0.05),(0.2,0.1,0.3)]:
  eta=(1+r)/2; ch=Chain(eta,eta,e,1-e,0.5,T,B,0.0,0.0)
  A=solver_policy(ch,al,'causal'); I=solver_policy(ch,al,'iid')
  F,S,g=make(r,e,T)
  sa=S(1.0,0.0,1,B,'causal'); si=S(1.0,0.0,1,B,'iid')
  # VOI in cost units: solver VOI = C0-U ; compare VOI/alpha with slope*scale
  print(B,r,e,al,'solverVOI/a A,I',(A['C0']-A['U'])/al,(A['C0']-I['U'])/al,'slope',sa,si,'ratios',(A['C0']-A['U'])/al/sa,(A['C0']-I['U'])/al/si)
