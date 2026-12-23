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

## Outcome (2026-12-20)
38/38 in-domain cells pass C1–C4 in both modes. Max |U_RB − U_ref| by kind: Z (B = 0) 4.4e-16, X (label
exhaustion) 8.9e-16, P (blind randomisation, α up to 3/4) 2.2e-16, O (off-grid α) 4.4e-16.

N (alternative inside the null), 10 cells: both codes refuse the input. The reference raises "emissions must straddle
1/2", and RB-DP's `RBDPConfig` raises the same check. C5 could not be evaluated. These are kept as 10 reference
failures.
- The model assumes e0 < 1/2 < e1 (the paper's setup), so this case lies outside the stated domain. The codes enforce
  that by validation, not by returning C0.
- Whether the theorems extend to e1 ≤ 1/2 is not tested here. The case is outside the paper's claims.

Status: 3.13 stays [~]. One case is untested: automata with impossible admission states. Covered cases: Sources:
- R01: beliefs 0/1, deterministic transitions, ties, α = 1/64.
- R02: rational caps.
- R22: B = 0, exhaustion, blind randomisation, off-grid α.
- R03: evidence automata.
- Domain-excluded and enforced by validation: alternatives incompatible with the null.
- Not covered: automata with impossible admission states. Neither R03 nor its generator mentions them.

## Addendum (2026-12-20): impossible admission states, from R03 (no new solve)
R03's instances were regenerated from their seeds. Starting at (z = 0, used = 0), the admission pairs (z, used)
that can be reached under the automaton's step map were enumerated.
- 147 of R03's 170 cells allow promotion at one or more pairs that can never be reached. All 147 pass the DP = LP
  gate (max |DP − LP| = 1.3e-15).
- A further 9 cells have an empty admission set, so promotion is impossible everywhere. All 9 pass.
So the case "automata with impossible admission states" was exercised by R03; the earlier note missed it.
Status: 3.13 [x]. The only case not solved is 'alternative inside the null', which lies outside the model domain
and is rejected by validation.
