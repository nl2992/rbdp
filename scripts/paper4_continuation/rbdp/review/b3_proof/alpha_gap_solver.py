"""Compare the closed-form limit for alpha in (1/4,1/2] with the dense RB-DP solver (lattice mode), B=3, d=1, c=k=0.
Run from the repo root: python scripts/paper4_continuation/rbdp/review/b3_proof/alpha_gap_solver.py T"""
import sys, os
sys.path.insert(0, 'scripts/paper4_continuation/rbdp/iid_failure'); sys.path.insert(0, 'scripts/paper4_continuation/rbdp/real_data')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iidlib import Chain
from runner import solver_policy
from alpha_gap import lim_rho, regime, items
T = int(sys.argv[1])
if len(sys.argv) > 2 and sys.argv[2] == 'control':
    # proved alpha<=1/4 branch: lim rho = g r/(3+g r); shows the finite-T error at large r
    for (r, e) in [(0.9, 0.25), (0.87, 0.2)]:
        g = (1 - 2 * e) ** 2; eta = (1 + r) / 2; ch = Chain(eta, eta, e, 1 - e, 0.5, T, 3, 0.0, 0.0)
        A = solver_policy(ch, 0.1, 'causal'); Ii = solver_policy(ch, 0.1, 'iid')
        rho = (A['U'] - Ii['U']) / (A['C0'] - Ii['U'])
        print(f"control r={r} e={e} alpha=0.1 T={T}: rho={rho:.6f} gr/(3+gr)={g*r/(3+g*r):.6f} "
              f"VOI_A={A['C0']-A['U']:.5f} VOI_I={A['C0']-Ii['U']:.5f}")
    sys.exit()
cells = [(0.55, 0.1), (0.7, 0.1), (0.7, 0.2), (0.8, 0.2), (0.7, 0.05), (0.75, 0.1), (0.788, 0.15),
         (0.745, 0.05), (0.79, 0.1), (0.81, 0.15), (0.85, 0.2), (0.87, 0.2), (0.9, 0.25)]
for (r, e) in cells:
    g = (1 - 2 * e) ** 2; I = items(r, g)
    for al in (0.3, 0.4, 0.5):
        eta = (1 + r) / 2; ch = Chain(eta, eta, e, 1 - e, 0.5, T, 3, 0.0, 0.0)
        A = solver_policy(ch, al, 'causal'); Ii = solver_policy(ch, al, 'iid')
        rho = (A['U'] - Ii['U']) / (A['C0'] - Ii['U'])
        naive = 1 - 1.5 * (1 + r) * al / (I['N10'] / 4 + (al - 0.25) * I['P0'])
        print(f"r={r:.3f} e={e:.2f} {regime(r, g)} alpha={al}: solver rho(T={T})={rho:.6f}  limit={lim_rho(r, e, al):.6f}  "
              f"diff={rho - lim_rho(r, e, al):+.2e}   [(c)+(b) only: {naive:.6f}]", flush=True)
