# WP3.11: complexity bounds (2026-12-20)

Checks `cor:sandwich`'s count against `risk_budget_dp_fast.py`. Status: **the DP bound holds; the exact policy
evaluation that produces U was unbounded in the text. Bound added to the appendix.**

## Backward DP

- States: T (B + 1) G (N + 1), as stated. ✔
- Per belief row (fixed t, n, β): C_N interpolates two rows in β, O(N). C_Q slope-merges two rows of N + 1 points;
  the code sorts slopes (`argsort`, line 341), O(N log N). The adaptive cap is one pass, O(N). The lower hull of N + 1
  sorted points is a monotone-chain pass, O(N). Per row O(N log N), matching the paper; a linear-time merge of two
  already sorted slope lists would give O(N), but the paper's statement is the safe one. ✔
- Total O(T B G N log N), with N = d · 2^B (q = 1/2). For general q = a/b the grid needs b^B | N; exact
  representation on L_n alone needs |L_n| ≤ min(b^n + 1, |L_{n−1}|²) points (appendix "Lattice size").

## Exact evaluation (the U side), previously unbounded in the text

- The evaluator memoises on (t, n, budget index, exact belief) (`_Evaluator` caches). The exact belief at t is a
  function of the query times and released labels, so the number of distinct reachable beliefs is
  R_t ≤ Σ_{k ≤ min(B, t − 1)} C(t − 1, k) 2^k.
- Nodes visited: at most Σ_t (B + 1)(N + 1) R_t. For fixed B this is O(T^{B+1} 2^B N), polynomial in T and
  exponential in B, the same order as the exact strategy tree's information sets.
- Practical sizes are far smaller: only budgets on the policy's hull vertices are reached.

## Text change

Proof of `cor:sandwich` (appendix): one sentence giving the evaluation bound. No main-body change.
