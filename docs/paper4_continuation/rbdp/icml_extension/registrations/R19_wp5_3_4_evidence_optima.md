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

## Outcome (2026-12-20)
19/19 cells ok. U_A at G = 401 equals R08's V_A in every cell (to 1e-6 as printed). All shares below are of VOI_A.
18 cells have VOI > 0.

- Persistent (η = 0.1, 0.25) and independent chains: every evidence rule costs 0. By contrast, Δ_G is 0.017 of VOI
  at η = 0.1: no calibrated contemporary gate reaches RB-DP there, while the optimal stake-1 and bar policies do.
- Anti-persistent cells (15):
  - BAR1 costs 0.08–0.38 (certified > 0 in 15/18 cells with VOI > 0).
  - S1 costs 0.05–0.38 (16/18 certified). S1 ≥ BAR1 in every cell.
  - Higher bars cost more: BAR2 up to 0.59, S2 up to 0.67, BAR3/S3 up to 0.68/1.00.
  - The largest shares are at small B (B = 1: 0.38; B = 2: 0.19 for BAR1 and 0.59 for BAR2). The smallest is at
    B = 6 (BAR1 0.011, S1 0.065).
- M1 (one label before promotion) costs exactly 0 in all 19 cells. This matches R18 P1: on symmetric chains the bar
  price is entirely the latest-win part.
- η = 9/10 is the exception: BAR1 = BAR2 = 0, while S1 = S2 = Δ_G = 0.051.
- Δ_G (R08) is 0 in 13 of the 15 anti-persistent cells, so the best of the 42 calibrated contemporary variants
  matches RB-DP there, while the optimal BAR1 policy does not. Those variants (statistic-as-gate on an optimal
  schedule) are not bound by a latest-win bar, so they are not inside the BAR1 class. The two comparisons measure
  different restrictions.

Ordering on the base anti-persistent cell (η = 3/4, B = 4, T = 32):
Δ_G = 0 < BAR1 = S1 = 0.095 < Γ = 0.13 < BAR2 = 0.17 < S2 = 0.25 < Π_R = 0.43.

Reading:
- On anti-persistent chains, requiring a fresh win before promotion (BAR1) or stake-1 betting (S1) costs 5–38% of
  RB-DP's value of information, less than post-hoc repair (Π_R, 18–67%) in every cell but B = 1.
- Requiring merely one label (M1) is free on these symmetric chains.
- On persistent chains the evidence architectures are free, and the calibrated contemporary gates are what fall
  short.
Status: 5.3 [x], 5.4 [x].
