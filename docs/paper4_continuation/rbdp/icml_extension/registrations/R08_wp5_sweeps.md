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

## Outcome (2026-12-20)
- 18 of 19 cells ran. The α = 0.2 cell failed in the comparator code with `KeyError('0.2')`; it is kept as an error
  and not run.
- Classified by `wp5_classify.py`; output in `results/icml_extension/wp5_classes.json`.

**Certification.**
- The ordering V_I ≤ V_A ≤ V_G and RB-DP risk ≤ α hold in 18/18 cells.
- The registered U − L ≤ 1e-9 holds in only 5/18. The other 13 have U − L between 1.1e-8 and 1.7e-5, with the
  largest in the η = 0.9 and T = 64 cells. That is belief-grid interpolation at n_beta = 401 and T ≥ 32; R06's
  T ≤ 16 cells had U − L ≤ 4e-15.
- By the registered rule those 13 cells fail certification. Every reported Γ and Δ_G exceeds the largest U − L by
  at least two orders of magnitude, or is zero to 2e-13, so no class label depends on it.

**Regime classes** (τ = 1% of VOI_I):

| Factor swept | Values | Γ / VOI_I | Δ_G / VOI_I | Class |
|---|---|---|---|---|
| η (dependence) | 0.1 | 0 | 0.017 | restriction > safety |
| | 0.25, 0.5 | 0 | 0 (2e-13) | both vanish |
| | 2/3, 3/4 | 0.10, 0.12 | 0 | safety only |
| | 0.9 | 0.23 | 0.039 | both ≥ τ, safety ≥ restriction (no registered class) |
| separation e | 0.05, 0.2, 0.3 | 0.16, 0.075, 0.057 | 0 | safety only |
| B | 1, 2, 6 | 0.24, 0.13, 0.26 | 0 | safety only |
| T | 16, 64 | 0.16, 0.11 | 0 | safety only |
| α | 0.05 | 0.12 | 0 | safety only |
| c | 0, 0.05 | 0.14, 0.09 | 0 | safety only |
| k | 0.05 | 0.17 | 0 | safety only |

Counts: safety only 14, both vanish 2, restriction > safety 1, no registered class 1. The "both large" class is not
reached (it needs Δ_G ≥ 5%).

**Reading.**
1. Γ is zero on persistent and independent chains and grows with anti-persistence, as the theory predicts. It falls
   as the emissions get noisier and stays positive under every c, k, α, B and T tried.
2. Δ_G is zero in 15 of 18 cells. There the cheapest safe comparator matches RB-DP to floating-point precision, and
   every family (HZ, CR, WSR, SMT) reaches it. Each family has a calibrated "opt"-schedule variant: an optimal query
   schedule with the statistic as its gate. When the gate does not bind, that variant is RB-DP's policy.
3. Δ_G is positive only at the dependence extremes: η = 0.1 (1.7%, all of HZ/CR/WSR tied) and η = 0.9 (3.9%, CR and
   WSR best, HZ 19% behind).
4. Consequence for the paper: against the strongest named architecture (optimal queries plus a calibrated gate), the
   restriction price is a property of extreme dependence. It is not generic. Claims about Δ_G must name the
   comparator class. The fixed-schedule comparators still lose (Phase 13 panel), but this sweep stored only the
   minimum over all 42 variants, so the fixed-schedule-only Δ_G here is not available without a rerun.
