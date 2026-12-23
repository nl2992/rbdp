# The sequence-form timeout claim (2026-12-20)

## Claim
Introduction (main.tex, "own certificate" paragraph): "An exact sequence-form solver timed out at 3,600 s with T = 16
and B = 3; RB-DP solves the cell in 0.4 s." The source is RESULTS.md, row "Does it scale?". The cell is t = 63/125,
e = 3/20, α = 0.1, c = k = 0. E2_E3_SCALING_PREMIUM.md says the timeout comes from older repo docs and was "not re-run".

## Check
- `evidence_gap_v2/exact_lp.solve_lp` is an LP over the learner's full strategy tree with exact beliefs, solved in
  floating point by HiGHS. It is the same reference R06 used.
- On that cell it returns V* = 7.999407258064533 in 2.3 s of CPU, with a peak of 214 MB.
- RB-DP (lattice-exact, G = 401) gives U = 7.999407258064521 and L = 7.999407258064533.
- R06 also solved every T ≤ 16, B ≤ 4 cell with this LP: 58 s and 804 MB at worst.

## Consequence
The timed-out solver was an exact-arithmetic game solver (`CausalSwitchingGame`, rational arithmetic). The
statement is true of that solver, but a reviewer with a floating-point LP can solve the cell in seconds. Used as
evidence that the problem is hard to solve otherwise, it does not hold up.

What the evidence does support (R06):
- At T = 16, B = 4, RB-DP's sparse solver certifies the optimum in 0.59 s and 53 MB, against 58 s and 804 MB for the
  LP.
- The LP's tree grows exponentially in T, while RB-DP is linear in T.
- The LP hits the 2 GB memory cap at T = 16, B ≥ 6 (R07 records 6 LP memory failures).

Status: flagged for the user; the paper is not edited.
