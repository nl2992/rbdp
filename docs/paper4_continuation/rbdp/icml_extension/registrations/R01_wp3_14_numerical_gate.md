# R01: WP3.14 / WP3.13 numerical gate on fresh small rational instances

Registered 2026-12-20, before any run. Script: `scripts/paper4_continuation/rbdp/icml_extension/wp3_gate.py`.
Seed 20261220 (never used before). Output: `docs/paper4_continuation/rbdp/results/icml_extension/wp3_gate_R01.json`.

## Instances (fixed by the seed; 80 cells, each solved in both modes, causal and iid)

- G (generic, 40 cells): T in 4..7, B in 1..3, t01, t10 in {1..19}/20, e0 in {1..9}/20, e1 in {11..19}/20,
  prior in {0, 1/3, 1/2}, c in {0, 1/100}, k in {0, 1/20}, alpha in {1/10, 1/7, 3/20, 1/4, 1/20}.
- A (adversarial, 40 cells, WP3.13): as G, but each cell forces at least one of: prior in {0, 1};
  t01 or t10 in {0, 1/20, 19/20, 1}; e0 = 0 or e1 = 1 (fully revealing labels); c = k = 0 (ties);
  alpha = 1/64 (dyadic, near zero). Choice per cell drawn from the seed.

## Reference and quantities

- Reference: `gamma_cell` (exact rationalised LP over the strategy tree with fictitious-constraint generation;
  certified interval [L_ref, U_ref] per mode). Solver under test: `risk_budget_dp_fast.solve(lattice_exact=True)`.
- Per mode record L_RB, U_RB, L_ref, U_ref, the extracted policy's risk under the causal and i.i.d. nulls.

## Pass criteria (fixed now)

1. Sandwich consistency: L_RB ≤ U_ref + 1e-7 and L_ref ≤ U_RB + 1e-7 in every solved cell and mode.
2. Where the reference is tight (U_ref − L_ref ≤ 1e-9): L_RB ≤ V* + 1e-7 and V* ≤ U_RB + 1e-7.
3. Exact-grid claim: U_RB − L_RB ≤ 1e-6 in every cell (risk grid exact; beliefs exact at these sizes because the
   reachable belief set is enumerated).
4. Validity: extracted policy risk ≤ alpha + 1e-9 under its own null (causal mode: causal risk; iid mode: iid risk).
5. Every cell where either solver raises or returns NaN is recorded as a failure with its traceback; none is dropped.

Outcome rule: any violation of 1, 2 or 4 is a falsification event (logged, investigated, not hidden). A violation
of 3 alone downgrades the "exact at small sizes" statement, not validity.

## Outcome (run 2026-12-20, results/icml_extension/wp3_gate_R01.json)

- 76 of 80 cells solved by both solvers; 152 cell-modes. The reference was tight in all 152.
- C1, C2: no violation. Largest |RB-DP − reference| over L and U: 1.5e-14.
- C3: largest U_RB − L_RB = 8.9e-16.
- C4: largest extracted-policy risk − alpha = 2.8e-17.
- Positive restriction price (U_causal − U_iid > 1e-9) in 5 cells, so the adaptive cap was active in part of the set.
- Adversarial coverage solved: degenerate prior 9, extreme transitions 11 (including 0 and 1), ties 10, alpha = 1/64 6.
- **4 failures (C5), kept:** all four are the "reveal" adversarial cells (e0 = 0 or e1 = 1). The reference model
  rejects them (`RegimeModel`: emissions must lie strictly inside (0, 1)), so neither solver was compared there.
  Fully revealing labels remain unchecked; they need a reference that admits zero-probability observations.
