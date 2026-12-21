"""WP6.3: check the finite-L conditional win-probability bound and the log-growth bound for the pair betting gate.

Claim: if the spin mean before the first label of a pair satisfies |x0| <= eps = r^L a/(1-r), the bet label wins with
conditional probability at least p_L = (1 + lam_L)/2, lam_L = g r^2 (1 - r^L/(1-r)), whatever the earlier history, provided r^L <= 1 - r (so eps <= a); and
f(p_L) >= lam^2/2 - (g r^(L+2)/(2(1-r))) log((1+lam)/(1-lam)), lam = g r^2, f(p) = p log(1+lam) + (1-p) log(1-lam).
"""
import math
import random

rng = random.Random(20261222)
viol_p = viol_f = n = 0  # first run without the r^L <= 1-r condition: 15,609 violations (kept in the log)
worst = 1.0
for _ in range(20000):
    r, g, L = rng.uniform(0.02, 0.98), rng.uniform(0.02, 0.98), rng.choice(range(2, 41, 2))
    a = math.sqrt(g)
    if r**L > 1 - r:
        continue
    eps = min(1.0, r**L * a / (1 - r))
    lam = g * r * r
    lamL = g * r * r * (1 - r**L / (1 - r))
    for x0 in [-eps + 2 * eps * i / 200 for i in range(201)]:
        n += 1
        pw = (x0 + a) / (1 + a * x0)          # posterior spin mean after a win
        pl = (x0 - a) / (1 - a * x0)          # after a loss
        x_after_win = r * r * pw              # second label two rounds later
        x_after_loss = -r * pl                # one round later
        for x2 in (x_after_win, x_after_loss):
            p = (1 + a * x2) / 2
            worst = min(worst, p - (1 + lamL) / 2)
            if p < (1 + lamL) / 2 - 1e-12:
                viol_p += 1
    pL = (1 + lamL) / 2
    f = pL * math.log(1 + lam) + (1 - pL) * math.log(1 - lam)
    if f < lam**2 / 2 - g * r ** (L + 2) / (2 * (1 - r)) * math.log((1 + lam) / (1 - lam)) - 1e-12:
        viol_f += 1
print({"points": n, "win_prob_violations": viol_p, "min_slack": worst, "log_growth_violations": viol_f})
