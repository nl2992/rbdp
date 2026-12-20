# WP3.3: convexification with private randomisation (2026-12-20)

Claim: the lower convex hull in `thm:reduction` is attained by a behavioural strategy that uses fresh private coins,
and no strategy does better. Self-audit; independent review (3.15) is still required.

- Attainability. A hull point at w is a mixture λ·(w_a, f(w_a)) + (1 − λ)·(w_b, f(w_b)) of at most two points of
  f, and by `thm:reduction`(d) they can be taken on different branches (promote, wait or query). The behavioural
  strategy realises it with one fresh coin at h: (π, (1 − π)(1 − κ), (1 − π)κ) set to the two weights. Its
  risk-to-go is the same mixture of the branch risks by `lem:risk`, because the null does not see the coin
  (assumption i). ✔
- Within a branch, the continuation budget is a single number. Mixing two budgets on one branch would need a coin
  whose outcome changes only the continuation. That is a convex combination on a convex branch value, so it never
  helps (`thm:reduction`(d)). ✔
- Optimality. Any behavioural strategy at h induces such a three-point mixture with mean abscissa equal to its
  risk-to-go, so its cost is at least the hull value. Mixed strategies reduce to behavioural ones by Kuhn's
  theorem. ✔
- Necessity of privacy: if the null sees the coin before choosing p, the mixture is replaced by a maximum over
  realised branches. The appendix's T = 2 example (5/8 against 1/2) shows the recursion then fails. ✔
- Deterministic strategies: risk in L_B (appendix "Deterministic strategies"); for α < 2^{-B} they never promote.
  This is the measured cost of dropping the coin (Table `tab:derand`).

No gap found. No text change needed.
