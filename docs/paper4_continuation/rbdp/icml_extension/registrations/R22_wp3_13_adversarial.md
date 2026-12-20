# R22: WP3.13, remaining adversarial cases (registered 2026-12-20, before any run)

R01 covered: beliefs 0/1, (near-)deterministic transitions, fully revealing labels, ties, and α = 1/64. R02 covered
rational caps with nontrivial denominators. R03 covered the evidence automaton. The cases left in 3.13 are run here.
The reference (`gamma_cell`, exact strategy-tree LP), the solver (`risk_budget_dp_fast.solve`, lattice_exact) and
the pass criteria C1–C4 are those of R01, reused unchanged from `wp3_gate.py`.

## Kinds (seed 20261221, never used; 48 cells, each solved causal and iid)
- Z (8 cells): B = 0. No labels; only blind promotion is possible.
- X (10 cells): label exhaustion. B = 1 with T ∈ {6, 7}, and B = 2 with T = 7.
- N (10 cells): alternative inside the null. e0, e1 ∈ {1..10}/20, so the challenger never wins more than q = 1/2
  in either state. Expected V = C0 is checked as C5: |U_RB − C0| ≤ 1e-9.
- P (10 cells): randomising before any evidence. α ∈ {1/3, 1/2, 3/4} with prior ∈ {1/2, 2/3}. Blind promotion with
  probability up to α is feasible and can be valuable.
- O (10 cells): off-grid α. α ∈ {2/9, 3/11, 5/13, 7/17}, none on the dyadic or decimal grid.
Every other parameter is drawn as in R01's generic group.

## Reporting
Pass counts per kind and criterion. Reference refusals are kept as failures. The automaton case "impossible
admission states" belongs to the evidence code (R03) and is not in this run.
Runner: `icml_extension/wp3_adversarial.py`. Output: `results/icml_extension/wp3_adversarial_R22.json`.
