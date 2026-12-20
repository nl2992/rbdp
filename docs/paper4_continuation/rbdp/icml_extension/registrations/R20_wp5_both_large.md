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
