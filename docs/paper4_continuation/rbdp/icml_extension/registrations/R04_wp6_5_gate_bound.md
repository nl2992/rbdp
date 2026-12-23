# R04: WP6.4–6.5 restricted-gate upper bound against an independent optimiser

Registered 2026-12-20, before any run. Script: `scripts/paper4_continuation/rbdp/icml_extension/wp6_gate_bound.py`.
Optimiser: `evidence_gap_v2/exact_lp.py` (strategy-tree LP over randomised strategies; shares no code with the
solvers). The bound A_n is recomputed in the script from the formula in drafts/app_evidence_v2.tex, not imported.
Seed 20261223 (numpy default_rng); the earlier check used seed 7. Output:
`docs/paper4_continuation/rbdp/results/icml_extension/wp6_gate_bound_R04.json`.

Cells: 80; B in {1, 2, 3}, T = {1: 9, 2: 8, 3: 7}[B], r ~ U(0.02, 0.95), g ~ U(0.05, 0.95),
alpha in {0.05, 0.1, 0.25, 0.5, 1.0}; symmetric chain, c = k = 0, prior 1/2.

Checks, for every m ≤ B:
1. thm:evidence2(1), win version: the LP optimum with "≥ m labels and the latest is a win" and i.i.d. risk ≤ α saves
   at most α max_{m ≤ n ≤ B} A_n.
2. Loss-allowed version (new; not checked before): with "≥ m labels" only, the saving is at most α max_n A'_n, where
   A' uses G0 in place of G1 and κ r/(1 − r²) in place of κ r²/(1 − r²).
3. Randomisation (6.4): the LP ranges over randomised strategies, so checks 1–2 cover mixtures.
Tolerance 1e-9. Any violation is a falsification event for that part of the draft theorem; LP failures are kept.

## Outcome (run 2026-12-20, results/icml_extension/wp6_gate_bound_R04.json)

- 80 cells, 332 (cell, m, version) checks, 0 LP errors, 0 violations.
- Smallest slack: win version −6.2e-16 (rounding), loss-allowed version 6.5e-15. 13 checks are tight to 1e-6, so
  the bound is attained on part of the grid (all B = 1 cells hit slack 0 exactly).
- The loss-allowed version of thm:evidence2(1), unchecked before, holds on every cell.
