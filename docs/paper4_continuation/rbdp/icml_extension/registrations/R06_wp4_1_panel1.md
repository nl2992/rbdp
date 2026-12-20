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

## Outcome (2026-12-20)
All 576 solves finished, with no timeouts and no errors. Scored by `wp4_panel1_score.py`; output in
`results/icml_extension/wp4_panel1_score.json`.

| Solver | Pass | max U − L | mean U − L | max \|U − LP\| | max risk − α | total s | peak MB | T=16, B=4: max s / MB |
|---|---|---|---|---|---|---|---|---|
| LP (reference) | 96/96 solved | n/a | n/a | n/a | n/a | 212 | 804 | 58.4 / 804 |
| dense lattice | 96/96 | 3.6e-15 | 5e-16 | 4.4e-15 | 1.4e-17 | 42 | 288 | 3.6 / 288 |
| sparse lattice | 96/96 | 1.8e-15 | 1e-16 | 4.4e-15 | 0 | 18 | 53 | 0.59 / 53 |
| grid K=2 | 96/96 bracket | 0.80 | 0.136 | 4.4e-15 | 0 | 22 | 73 | 0.80 / 73 |
| grid K=10 | 96/96 bracket | 0.26 | 0.034 | 4.4e-15 | 0 | 76 | 207 | 4.4 / 207 |
| grid K=50 | 96/96 bracket | 0.055 | 0.0072 | 4.4e-15 | 7e-18 | 463 | 664 | 30.5 / 664 |

Reading:
- Every solver's executed policy attains the LP optimum in all 96 cells (|U − LP| ≤ 4.4e-15), the uniform grids
  included. On this panel the grids do not lose value.
- What the grids lose is the certificate: their lower bound stays 0.007–0.14 below on average, while the lattice
  solvers close the bracket to rounding.
- The sparse lattice solver certifies the optimum in 0.59 s and 53 MB at T = 16, B = 4. The finest grid takes 30 s
  and 664 MB and still leaves a gap of up to 0.055; the LP takes 58 s and 804 MB.

Under the tracker's decision rule this is the "stronger certificates" case on Panel 1: same value, a certified
optimum, and lower time and memory than any grid of comparable certificate quality. Whether the grids keep matching
the value at larger T and B is Panel 2's question.
