"""Evidence rules where they bind: symmetric anti-persistent chains of Theorem 4 (emissions (e, 1-e), e = 1/10, prior 1/2, c = k = 0).
Reports Theta = V_rule - V_U (adaptive null, exact lattice) for rules E1, W1, LW, M2 against alpha*g*r*m/2 (m = labels required).
Run from repo root: .venv/bin/python scripts/paper4_continuation/rbdp/evidence_work/bar_cost_antipersistent.py"""
import json, sys
sys.path.insert(0, "src")
from shiftlab.paper4 import risk_budget_dp_evidence as E
from shiftlab.paper4.risk_budget_dp_fast import RBDPConfig
out = []
for eta in (2 / 3, 3 / 4, 9 / 10):
    for B in (2, 3, 4):
        for T in (16, 32):
            for alpha in (0.1, 0.05):
                cfg = RBDPConfig(T=T, B=B, t01=eta, t10=eta, e0=0.1, e1=0.9, prior1=0.5, c=0.0, k=0.0, alpha=alpha, n_beta=201,
                                 mode="causal", lattice_exact=True, compute_lower=False)
                v = {nm: E.solve(cfg, E.RULES[nm]())["U"] for nm in ("U", "E1", "W1", "LW", "M2")}
                r = 2 * eta - 1; g = (1 - 2 * 0.1) ** 2
                rec = dict(eta=eta, B=B, T=T, alpha=alpha, r=r, g=g, ref_m1=alpha * g * r / 2, ref_m2=alpha * g * r,
                           **{"V_" + k: x for k, x in v.items()}, **{"Th_" + k: v[k] - v["U"] for k in ("E1", "W1", "LW", "M2")})
                out.append(rec); print(json.dumps(rec), flush=True)
json.dump(out, open("docs/paper4_continuation/rbdp/results/evidence_bar_antipersistent_v1.json", "w"), indent=1)
