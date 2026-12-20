# R06: WP4.1 Panel 1 (correctness), registered 2026-12-20 before any run

## Grid
- T ∈ {4, 8, 12, 16} and B ∈ {1, 2, 3, 4} with B ≤ T: 16 (T, B) pairs.
- α ∈ {0.05, 0.1}.
- K = 2 states, symmetric chains t01 = t10 = η with η ∈ {0.1 persistent, 0.5 independent, 0.75 anti-persistent}.
- Emissions e0 = 0.2, e1 = 0.8; prior 1/2; c = k = 0; d = 1; adaptive (causal) null.
- 96 cells.

## Solvers (each solve in a fresh subprocess, one BLAS thread)
1. LP: `evidence_gap_v2/exact_lp.solve_lp` with no evidence rule. This is the sequence-form LP over the full strategy
   tree with exact beliefs; it is the reference V*.
2. dense: `risk_budget_dp_fast.solve`, lattice_exact, G = 201.
3. sparse: `risk_budget_dp_sparse.solve`, lattice_exact, G = 201.
4. grid-K: uniform risk grid, `risk_budget_dp_fast.solve` with lattice_exact False and w_step_div K ∈ {2, 10, 50}
   (N = round(K/α) cells), G = 201.

Not run in Panel 1:
- K ∈ {3, 4} states: the K-state solver is separate and is left to Panel 2.
- An adaptively refined risk grid and a generic parametric risk-split LP: neither has an implementation in the repo.
  Building them is Panel 2 work.

## Caps
300 s per solve; a timeout is recorded as such and kept. Peak RSS comes from the child's ru_maxrss. R05 runs at the
same time on one core, so wall times carry that load. They are compared only within this panel.

## Metrics and pass rule (fixed now)
Recorded per solve: wall time, peak RSS, U, L, U − L, risk_causal − α, and |U − LP|.

The panel passes for a DP solver on a cell when all of these hold:
- L − 1e-9 ≤ LP ≤ U + 1e-9;
- risk_causal ≤ α + 1e-9;
- for dense and sparse, U − L ≤ 1e-9.

The grid-K solvers are scored on U − L, |U − LP| and time, with no pass rule.

Output: `results/icml_extension/wp4_panel1.jsonl`.
