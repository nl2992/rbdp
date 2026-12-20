# R19: WP5.3–5.4, evidence-bar and stake-1 optima on the R08 cells (registered 2026-12-20, before any run)

## Cells
The 19 R08 cells: symmetric chain η, e0 = e, e1 = 1 − e, prior 1/2, and the listed T, B, α, c, k.

## Method
`evidence_gap_v2/common.run(p, rules, n_beta=401)`, the solver the paper's evidence results use, at G = 401 to match
R08's V_A. The rules are:
- BAR_m, m = 1, 2, 3 ≤ B: promotion only after at least m labels, with the latest label a win.
- S_m, m = 1, 2, 3 ≤ B: stake-1 betting, the e-process architecture with the optimal schedule.
- M1: at least one label before promotion.

## Metrics
For each rule:
- gap = U_rule − U_A;
- gap / VOI_A;
- the certified bracket [L_rule − U_A, U_rule − L_A].
Each rule is then compared, cell by cell, with Γ (R08/R17), Δ_G (R08: best calibrated contemporary gate) and Π_R
(R17: post-hoc repair).

## Pre-stated reading
- Restriction to an evidence architecture costs gap ≥ 0.
- A rule with gap > Δ_G is worse than the best calibrated contemporary gate.
- Cells are reported individually. A rule whose solve fails is kept as a failure.
Runner: `icml_extension/wp5_evidence.py`. Output: `results/icml_extension/wp5_evidence.jsonl`.
