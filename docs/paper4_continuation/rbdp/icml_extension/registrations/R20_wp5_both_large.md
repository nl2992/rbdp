# R20: WP5.11–5.14, targeted search for the "both large" class (registered 2026-12-20, before any run)

R08 reached 3 of the 4 classes. The nearest miss for "both large" (Γ share ≥ 0.05 and Δ_G share ≥ 0.05, shares of
C0 − V_I, as in `wp5_classify.py`) was η = 9/10, B = 4.

## Cells (18)
- η ∈ {0.85, 0.9, 0.95}, e ∈ {0.1, 0.2}, B ∈ {2, 3, 4}.
- T = 32, α = 0.1, c = 0.01, k = 0.
- Symmetric chain, prior 1/2.
Solved with `wp5_sweeps.one`, unchanged: V_I, V_A at G = 401, and V_G = the best of the 42 calibrated contemporary
variants.

## Rule
Classes are assigned exactly as in `wp5_classify.py` (TAU = 0.01), with the same order check (V_I ≤ V_A ≤ V_G,
risk_A ≤ α).

## Outcome to report
The count of cells in each class. If no cell is "both large", the class is reported as not reached on this grid;
the grid is not extended after seeing results. Failures are kept.
Runner: `icml_extension/wp5_both_large.py`. Output: `results/icml_extension/wp5_both_large.jsonl`.

## Outcome (2026-12-20)
18/18 cells ok. The order check passes in every cell (V_I ≤ V_A ≤ V_G, risk_A ≤ α).
- Classes: safety only 9, unclassified 9 (both ≥ TAU with safety ≥ restriction), both large 0.
- The Γ share is 0.05–0.24 in every cell.
- The Δ_G share is 0 in 9 cells and 0.024–0.040 in the other 9. Its maximum is 0.040 (η = 0.9, e = 0.1, B = 3),
  below the 0.05 threshold.
"Both large" is not reached on this grid. As registered, the grid is not extended.

Reading: on strongly anti-persistent chains (η ≥ 0.85) the price of safety is large, 5–24% of VOI. The best of the
42 calibrated contemporary variants stays within 4% of RB-DP. Across R08 and R20 (37 cells), the price of
restriction against the best calibrated gate has never exceeded 5.1% of VOI. Where the safety price is large, the
restriction price stays small.
Status: 5.11–5.14 remain [~]. "Both large" is not reached in 37 cells; this is a finding about these grids, not a
proof that the class is empty.
