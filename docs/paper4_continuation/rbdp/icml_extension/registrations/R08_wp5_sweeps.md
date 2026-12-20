# R08: WP5 single-factor sweeps of the two prices, registered 2026-12-20 before any run

## Base cell
Symmetric chain η = 3/4, emissions e0 = 0.1, e1 = 0.9, prior 1/2, α = 0.1, c = 0.01, k = 0, T = 32, B = 4.

## Sweeps (one factor at a time; the others stay at base)
- η ∈ {0.1, 0.25, 0.5, 2/3, 3/4, 0.9}: dependence, from persistent to anti-persistent.
- separation e0 = 1 − e1 ∈ {0.05, 0.1, 0.2, 0.3}.
- B ∈ {1, 2, 4, 6}.
- T ∈ {16, 32, 64}.
- α ∈ {0.05, 0.1, 0.2}.
- c ∈ {0, 0.01, 0.05}.
- k ∈ {0, 0.05}.

19 distinct cells.

## Quantities (exact in-model)
- V_I: lattice-exact solver in i.i.d. mode, executed cost U.
- V_A: lattice-exact solver in adaptive (causal) mode, U.
- V_G: cheapest of the 42 calibrated Phase 13 comparator variants (`run_phase13.variants`) whose exact adaptive risk
  is ≤ α. Per-family minima (HZ, CR, WSR, SMT) are recorded too.
- C0: the no-promotion cost. VOI_I = C0 − V_I.
- Γ = V_A − V_I and Δ_G = V_G − V_A, both also reported as shares of VOI_I.
- G = 401 and n_beta = 401, as in run_synth_gap.

## Regime classes (fixed now; τ = 0.01 of VOI_I)

| Class | Condition |
|---|---|
| both vanish | Γ < τ and Δ_G < τ |
| safety only | Γ ≥ τ and Δ_G < τ |
| restriction > safety | Δ_G ≥ τ and Δ_G > Γ |
| both large | Γ ≥ 5τ and Δ_G ≥ 5τ |

The classes are not exclusive between the last two; both labels are reported.

## Certification rule
- A cell is valid when V_I ≤ V_A + 1e-9 and V_A ≤ V_G + 1e-9.
- RB-DP's U − L must be ≤ 1e-9, and its adaptive risk ≤ α + 1e-9.
- Violations are kept and listed.

## Not run here
- 5.2 (P5r), 5.3/5.4 (evidence-bar and stake-1 optima), 5.6 (adaptive betting schedules beyond the 42 variants),
  5.7 and 5.8. These need the separate evidence solvers and are a later registration.

Run: `icml_extension/wp5_sweeps.py`, one worker. Output: `results/icml_extension/wp5_sweeps.jsonl`.
