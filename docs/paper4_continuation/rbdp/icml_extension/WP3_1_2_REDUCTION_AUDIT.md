# WP3.1–3.2: audit of `lem:risk` and `thm:reduction` (2026-12-20)

Self-audit of the branch paper's `app:proofs`. Status: **no gap that breaks either result; two presentation gaps
closed; one credit sentence added (WP1.11 O1).** Independent review (3.15) is still required.

## 3.1 Risk recursion (`lem:risk`)

- R_σ(h) is a supremum over ν in a product class, with ν defined on every public history, reachable or not. Given
  the learner's action at h, the null's choice of p at h and its choices in the subtrees of h·0, h·1 and h·∅ range
  over independent factors. So sup over (p, subtree strategies) of (1 − p)R^ν(h·0) + p R^ν(h·1) equals
  sup over p of [(1 − p) sup R(h·0) + p sup R(h·1)], because the weights are nonnegative. ✔
- The expression is linear in p, so the maximum is at an endpoint, which gives m = max{a, (1 − q)a + qb}. ✔
- The learner's coins at h are independent of everything the null controls (assumption i), so the promote / query /
  wait mixture enters as a convex combination. ✔ The 5/8 counterexample for pre-drawn plans checks out as stated:
  T = 2, promotion probability 1/2 after either label.
- Public histories include the realised actions, so the null can condition on past coin outcomes as revealed by
  actions, and the recursion already allows it. ✔
- i.i.d. null: p = q forced, so m is the average. ✔

## 3.2 State sufficiency and behavioural strategies (`thm:reduction` a–e)

- (a) Kuhn: the learner has perfect recall and the null's strategy depends on public histories, so mixed and
  behavioural strategies induce the same law over public histories against every null. ✔
- (b) Fix a continuation, identified across histories by suffix. Its expected cost depends on the history only
  through the forward filter, and its risk-to-go does not depend on the belief. Histories with the same (t, n)
  have the same continuation set. ✔
- (c) **Gap G5 (presentation):** decomposing into independent successor problems with risk targets w_∅, w_0, w_1
  uses the fact that m is nondecreasing in both arguments. Replacing a successor continuation with one of no larger
  risk-to-go then keeps the parent feasible, so each successor can be solved at its target. The proof says only
  "successors are distinct histories". Add the monotonicity of m.
- (d) Hull: in one dimension every point of the lower convex hull of f is a mixture of at most two points of f. Two
  points on the same convex branch are beaten by one point at the mean abscissa, so mixtures with at most one
  point per branch attain the hull. The behavioural strategy realises exactly such a mixture
  (π, (1 − π)(1 − κ), (1 − π)κ). ✔
- (e) The feasible set does not depend on β and the cost is linear in the initial distribution. ✔
- Attainment: finite tree and compact controls. W(t + 1, ·) is convex and finite on [0, 1], hence continuous on
  (0, 1) and lower semicontinuous at the endpoints after taking the hull closure. **Gap G6 (presentation):** say
  that the hull is taken as the closed lower convex envelope, so the infimum is attained at w = 0 as well.
- Credit (O1): steps (b)–(c) are the threshold-state recursion of Chow & Pavone (Thm IV.1) carried to partial
  observability, a label budget, private randomisation (the hull) and the one-round delay. Add one sentence.

## Numerical corroboration

R01: 152 cell-modes match the exact strategy-tree reference, which has no belief or risk state, to 1.5e-14.
