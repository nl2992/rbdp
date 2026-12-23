"""EVIDENCE_TODO 2.2: the RB-DP vs stake-1 gate gap under four post-promotion rules, on the symmetric cells.

original      as in stake1_sweep.py: the deployment can be revised and labels bought after promotion
irreversible  once promoted, the challenger stays deployed to the end
no_query      no labels after the promotion round; the deployment can still be revised from the filtered belief
switching     every change of deployment, the first promotion included, costs k = 0.1

Both policies get the same rule. RB-DP: sparse lattice-exact solver with its post-promotion step restricted; bracket
[C0 - U, C0 - L]. Stake-1: exact recursion on a belief grid, as in stake1_sweep.py. The `original` rows are checked
against stake1_sweep.jsonl. Usage: python post_ablation.py
"""
from __future__ import annotations

import json

import numpy as np

import stake1_sweep as SW

SP, F = SW.SP, __import__("shiftlab.paper4.risk_budget_dp_fast", fromlist=["x"])
RULES, K, BLOCKED = ("original", "irreversible", "no_query", "switching"), 0.1, 1e9
RULE = "original"

_branch, _choice = F._Solver._branch_values, F._Evaluator._post_choice


def branch(self, n, mp, Jnext):
    out = _branch(self, n, mp, Jnext)
    if RULE == "no_query":
        out = [[row[0], None] for row in out]
    elif RULE == "irreversible":  # reverting is priced out; row a_prev = 1 then equals "stay deployed"
        out = [[np.full_like(v, BLOCKED) if v is not None else None for v in out[0]], out[1]]
    return out


def choice(self, t, a, n, mp):
    if RULE == "irreversible" and t == self.cfg.T and a == 1:
        return 1, 0
    return _choice(self, t, a, n, mp)


F._Solver._branch_values, F._Evaluator._post_choice = branch, choice


def stake1(eta, T, B, rule, e=SW.E, alpha=SW.ALPHA):
    b = np.linspace(0.0, 1.0, SW.GRID)
    prop = lambda x: eta * (1 - x) + (1 - eta) * x  # noqa: E731
    pos = e + (1 - 2 * e) * b
    nxt, b1, b0 = prop(b), prop(b * (1 - e) / pos), prop(b * e / (1 - pos))
    at = lambda f: np.interp(nxt, b, f)  # noqa: E731
    k = K if rule == "switching" else 0.0
    zero = np.zeros(SW.GRID)
    # G[a][n][t]: post-promotion gain over never promoting, previous deployment a, n labels left
    G = [[[zero] * (T + 2) for _ in range(B + 1)] for _ in range(2)]
    First = [[zero] * (T + 2) for _ in range(B + 1)]
    for t in range(T, 0, -1):
        for n in range(B + 1):
            cont = []
            for a2 in (0, 1):
                v = at(G[a2][n][t + 1])
                if n and rule != "no_query":
                    q = pos * np.interp(b1, b, G[a2][n - 1][t + 1]) + (1 - pos) * np.interp(b0, b, G[a2][n - 1][t + 1])
                    v = np.maximum(v, q)
                cont.append(v)
            run = 2 * pos - 1
            First[n][t] = run + cont[1] - k
            for a in (0, 1):
                stay_out, deploy = cont[0] - k * a, run + cont[1] - k * (1 - a)
                G[a][n][t] = deploy if (rule == "irreversible" and a == 1) else np.maximum(stay_out, deploy)
    start = prop(0.5)
    pts = [(0.0, 0.0)]
    for j_max in range(1, B + 1):
        H = [zero] * (j_max + 1)
        for t in range(T, 0, -1):
            new = [np.maximum(First[B - j_max][t], at(H[0]))]
            for j in range(1, j_max + 1):
                new.append(np.maximum(at(H[j]), pos * np.interp(b1, b, H[j - 1])))
            H = new
        pts.append((2.0**-j_max, float(np.interp(start, b, H[j_max]))))
    best = max(g for x, g in pts if x <= alpha)
    for x1, g1 in pts:
        for x2, g2 in pts:
            if x1 < alpha < x2:
                w = (alpha - x1) / (x2 - x1)
                best = max(best, (1 - w) * g1 + w * g2)
    return best


if __name__ == "__main__":
    out = SW.RES / "evidence_gap/post_ablation.jsonl"
    stored = {(r["eta"], r["B"], r["T"]): r for r in map(json.loads, open(SW.RES / "evidence_gap/stake1_sweep.jsonl"))}
    done = {(r["rule"], r["eta"], r["B"], r["T"]) for r in map(json.loads, open(out))} if out.exists() else set()
    with open(out, "a") as fh:
        for T in (32, 64):
            for B in (2, 4, 6):
                for name, eta in SW.ETAS.items():
                    for rule in RULES:
                        if (rule, name, B, T) in done:
                            continue
                        RULE = rule
                        r = SP.solve(SW.RBDPConfig(T=T, B=B, t01=eta, t10=eta, e0=SW.E, e1=1 - SW.E, alpha=SW.ALPHA,
                                                   n_beta=401, mode="causal", lattice_exact=True,
                                                   k=K if rule == "switching" else 0.0))
                        lo, hi = r["C0"] - r["U"], r["C0"] - r["L"]
                        s = stake1(eta, T, B, rule)
                        rec = dict(rule=rule, eta=name, T=T, B=B, voi_rbdp=lo, voi_rbdp_upper=hi, voi_stake1=s,
                                   gap=lo - s, gap_upper=hi - s, share_lost=(lo - s) / lo if lo > 1e-12 else None,
                                   risk_rbdp=r["risk_causal"])
                        assert r["risk_causal"] <= SW.ALPHA + 1e-9 and hi - lo > -1e-9 and s <= hi + 1e-6, rec
                        if rule == "original" and (name, B, T) in stored:
                            ref = stored[name, B, T]
                            assert abs(ref["voi_rbdp"] - lo) < 1e-8 and abs(ref["voi_stake1"] - s) < 1e-8, (rec, ref)
                        fh.write(json.dumps(rec) + "\n")
                        fh.flush()
                        print(f"{rule:12s} T={T} eta={name} B={B} voi={lo:.5f} stake1={s:.5f} "
                              f"share={rec['share_lost']} L-U={hi - lo:.1e}", flush=True)
