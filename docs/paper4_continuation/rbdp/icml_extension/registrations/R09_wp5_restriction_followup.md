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

## Outcome (2026-12-20)
All 10 cells hit the registered 2 GB cap: peak 2.06–2.17 GB when killed, within the first 15–25 s of each cell.
No value was computed, so the reading rule cannot be applied. The rows are kept in
`results/icml_extension/wp5_restriction.jsonl`. R08's T = 64, B = 4 cell ran uncapped, so the memory threshold
falls between B = 4 and B = 6 at T = 64.

## R09b (registered now, before running)
The same grid, code and reading rule, with a cap of 8 GB peak RSS and 3 h per cell. It starts only after R05 and
R07 have finished, to keep enough memory on the laptop. Output: `results/icml_extension/wp5_restriction_b.jsonl`.
The only change from R09 is the cap and output path, passed as environment variables
(`R09_CAP_MB`, `R09_CAP_S`, `R09_OUT`).

## R09b outcome (2026-12-20)
8/10 cells solved. Two failures are kept:
- η = 3/4, T = 128, B = 8 exceeded the 8 GB cap (8,445 MB).
- η = 9/10, T = 128, B = 8 ended with status "error" and an empty message at 6,319 MB, below the cap. About 4 GB
  was free on the laptop, so an operating-system memory kill is the likely cause; this is not verified.
risk_A = α in every solved cell.

Shares of VOI_I:

| η | T | B | Γ | Δ_G(all) | Δ_G(fixed) | Δ_G(opt) |
|---|---|---|---|---|---|---|
| 3/4 | 64 | 6 | 0.245 | 0 | 0 | 0 |
| 3/4 | 64 | 8 | 0.368 | 0.021 | 0.021 | 0.021 |
| 3/4 | 128 | 4 | 0.113 | 0 | 0 | 0 |
| 3/4 | 128 | 6 | 0.245 | 0 | 0 | 0 |
| 9/10 | 64 | 6 | 0.281 | 0.057 | 0.290 | 0.057 |
| 9/10 | 64 | 8 | 0.262 | 0.034 | 0.345 | 0.034 |
| 9/10 | 128 | 4 | 0.212 | 0.034 | 0.078 | 0.034 |
| 9/10 | 128 | 6 | 0.277 | 0.055 | 0.274 | 0.055 |

Reading rule, as registered:
- Part 1 holds: Δ_G(all)/VOI_I ≥ 1% in a T = 128 cell (η = 9/10: 0.034 at B = 4, 0.055 at B = 6).
- Part 2 holds on the solved cells: at T = 128, η = 9/10, the share is nondecreasing from B = 4 to B = 6.
  B = 8 at T = 128 is not computed.
- So the paper's B/T trend reproduces on symmetric synthetic chains at η = 9/10 for B ≤ 6. It does not reproduce at
  η = 3/4, where Δ_G(all) is 0 except for 0.021 at T = 64, B = 8. At T = 64, η = 9/10, the share falls from 0.057
  (B = 6) to 0.034 (B = 8).

Schedule split:
- Δ_G(opt) = Δ_G(all) in every cell. The best calibrated gate always uses the cost-optimal "opt" query schedule.
- The fixed schedules (front, hmm) leave 0.078–0.345 of VOI at η = 9/10. Most of the restriction price of a
  practical, fixed-schedule gate is the schedule; the evidence statistic is a smaller part.

Regime classes (5.11–5.14), with the R08/R20 rule:
- η = 9/10, B = 6 is "both large" at T = 64 (Γ 0.281, Δ_G 0.057) and at T = 128 (Γ 0.277, Δ_G 0.055).
- The other six solved cells are "safety only" (η = 3/4, Δ_G < 0.01) or "unclassified" (Δ_G 0.021–0.034 < Γ).
- All four classes are now reached across R08, R20 and R09b. "Both large" occurs at η = 9/10, B = 6 and T ≥ 64.
