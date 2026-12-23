# WP3.6–3.8: off-grid budgets, belief-interpolation lower bound, extracted-policy upper bound (2026-12-20)

Self-audit of `cor:finite`, `cor:sandwich` and their appendix proofs, checked against
`src/shiftlab/paper4/risk_budget_dp_fast.py`. Status: **proofs hold; one implementation point needs a stated
tolerance (F1) and one code path needs a comment in the paper (F2).** Independent review (3.15) is still required.

## 3.6 Off-grid risk budget (`cor:finite`)

- Breakpoints of W_X(t, β, n, ·) are in D_n ⊂ {j/N} when 2^B divides N, so W_X is linear between consecutive grid
  points, and its value at an off-grid α is the linear interpolation of its neighbours. ✔
- Restricted controls lose nothing. The hull vertices are in D_n, on the grid. For w' = j/N the query-branch sum
  2w' is on the grid, and a staircase minimiser has one coordinate at a corner in D_{n−1}, so the other coordinate
  is on the grid too. This includes the piece with w_1 pinned at 1, where w_0 = 2w' − 1 is on the grid. Capped
  case: w_0 = w_1 = w' is on the grid. ✔
- Realisation at an off-grid root budget: a root coin mixes the two neighbouring grid budgets, which is a hull
  point. ✔
- Code: `lattice_exact` sets N = d · 2^B with d the denominator of α (`risk_budget_dp_fast.py:90–101`), which
  satisfies the divisibility and puts α on the grid. ✔ The paper's Algorithm text says N = 10 · 2^B, the same
  thing at α = 1/10.

## 3.7 Belief-interpolation lower bound (`cor:sandwich`, L)

- Interpolated rows are convex combinations, at the same n, of rows that are convex, nonincreasing and piecewise
  linear with breakpoints in L_n. The lattice induction (WP3.4 hypothesis) uses only these properties, so the w
  lattice solves the interpolated programme exactly. ✔
- W is concave in β (`thm:reduction`(e)). The belief grid contains 0 and 1 (in general, the simplex vertices), so
  each interpolated row lies below the true row. pos(β) and P(y | β) are evaluated exactly (linear), and only the
  continuation rows are interpolated. ✔
- Monotone Bellman operator plus backward induction, with P itself bounded below by the same argument, gives
  L ≤ V*. ✔
- **F2 (code path):** with `lattice_exact`, the code reports `L = dp_upper_value`, the value of the DP whose
  w-rounding is upward (`:692–693`). This is a valid lower bound only because the lattice makes w-rounding exact
  (docstring `:662–672` gives the induction). That is correct under `cor:finite`, but the paper's Algorithm
  description should say that L and the policy table come from the same DP in lattice mode.

## 3.8 Extracted-policy upper bound (U)

- The policy is run on exact reachable beliefs, and both its cost and its worst-case risk are computed by forward
  enumeration (`evaluate_policy`) using `lem:risk`. Its risk is computed, not assumed. ✔
- U ≥ V* holds whenever the computed risk is ≤ α. ✔
- **F1 (tolerance):** evaluation is in double precision. R01 found risk − α up to 2.8e-17 > 0, rounding noise. For
  a strict certificate, either (a) mix with never-promote at the root with weight 1 − α/risk when risk > α (cost
  change O(1e-16)), or (b) state the tolerance. Proposed text: "U is certified to floating-point precision; any
  excess risk is removed by a root mixture with never-promoting, at a cost change below 1e-15."

## Actions

1. F1 added to the proof of `cor:sandwich` (double precision, max excess 3e-17, root-mixture repair). F2 needs no edit: Algorithm 1 already takes L from the same table as the policy.
2. No change to statements.
