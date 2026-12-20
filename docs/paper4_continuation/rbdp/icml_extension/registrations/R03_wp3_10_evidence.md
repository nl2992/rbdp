# R03: WP3.10 evidence-automaton lattice, fresh seeds

Registered 2026-12-20, before any run. Script: `scripts/paper4_continuation/rbdp/icml_extension/wp3_evidence_gate.py`
(reuses the generators and exact-fraction DP / LP of `evidence_work/stress.py`). Output:
`docs/paper4_continuation/rbdp/results/icml_extension/wp3_evidence_R03.jsonl`.

Seeds: 1000–1059 for kinds R (random) and I (informative chains, small alpha), 1000–1029 for S (q = 1/2 with the
production solver's bracket and executed-policy check), 1000–1019 for D (degenerate). The paper's 760 cells used
R 0–199, I 0–299, S 0–199, D 0–59, so the two sets do not overlap. 200 cells in all.

Pass criteria:
1. |exact DP − strategy-tree LP| ≤ 1e-7 in every cell.
2. 0 breakpoints off L_n (`off` = 0) in every cell.
3. S cells: solver bracket L ≤ exact ≤ U within 1e-9; 0 rule violations at executed promotion nodes; executed risk ≤ α + 1e-9.
4. Exceptions are recorded as failures.
Also reported: how many cells have the rule binding, the cap binding, and both.
