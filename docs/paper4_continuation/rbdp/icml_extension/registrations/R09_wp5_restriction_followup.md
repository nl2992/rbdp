# R09: WP5 follow-up, the price of restriction at larger B and T and by comparator schedule

Registered 2026-12-20, before any run.

## Why
R08 found Δ_G = 0 on the base anti-persistent chain for B ≤ 6 and T ≤ 64. There a calibrated "opt"-schedule gate
matched RB-DP. The paper's claim that the restriction price grows with B and T, "most of all under strong
dependence", rests on the 528 fitted chains. This run asks whether the synthetic chains reproduce it at larger B and
T, and how much of Δ_G the fixed schedules leave.

## Grid
- η ∈ {0.75, 0.9}; e0 = 0.1, e1 = 0.9; prior 1/2; α = 0.1; c = 0.01; k = 0.
- (T, B) ∈ {(64, 6), (64, 8), (128, 4), (128, 6), (128, 8)}.
- 10 cells.

## Quantities
- V_I and V_A: sparse lattice-exact solver, n_beta = 401 (i.i.d. and adaptive modes).
- All 42 comparator variants: name, exact cost and exact adaptive risk, stored per variant.
- Three restriction prices:
  - Δ_G(all): min over safe variants minus V_A;
  - Δ_G(fixed): min over safe variants with schedule "front" or "hmm", minus V_A;
  - Δ_G(opt): min over safe "opt"-schedule variants, minus V_A.
- Each is also reported as a share of VOI_I.

## Caps
Each cell runs in a subprocess with a 2 GB peak-RSS cap and 3600 s. Failures are recorded and kept.

## Reading rule (fixed now)
"The paper's B/T trend reproduces synthetically" means Δ_G(all)/VOI_I is ≥ 1% in at least one T = 128 cell, and is
nondecreasing in B at T = 128 for some η. Otherwise the result is reported as "the trend is not reproduced on
symmetric synthetic chains against the opt-schedule gate".

Output: `results/icml_extension/wp5_restriction.jsonl`.
