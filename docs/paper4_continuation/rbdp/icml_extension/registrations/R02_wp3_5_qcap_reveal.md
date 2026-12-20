# R02: WP3.5 rational caps and WP3.13 fully revealing labels

Registered 2026-12-20, before any run. Script: `scripts/paper4_continuation/rbdp/icml_extension/wp3_qcap_gate.py`
(wraps the exact-rational checker `review/check_qcap.py`; independent sequence-form LP reference `check_b_lp`).
Seed 20261221 (unused). Output: `docs/paper4_continuation/rbdp/results/icml_extension/wp3_qcap_R02.json`.

## Instances

- Q (60 cells): `rand_cell` of check_qcap with q drawn from {1/4, 1/3, 3/7, 1/2, 4/7, 2/3, 3/4, 5/6}
  (1/4, 3/7, 4/7, 5/6 never checked before), K in {2, 3, 3, 4}, T in 3..5, B in 1..3.
- R (20 cells, closes the R01 gap): K = 2, q = 1/2, e = (0, x) or (x, 1) with x in {1..19}/20, so one label value
  is impossible in one state and posteriors after it are degenerate. Transitions as in `rand_cell`.
  Zero-probability posteriors: the reference's `post` divides by P(y | b); the wrapper returns b when P(y | b) = 0
  (the branch has zero weight in cost, while the null can still force it, so risk is unaffected). This is the only
  change to the reference.

## Pass criteria

1. |V_DP − V_LP| ≤ 1e-7 in both modes (causal, iid).
2. No breakpoint of any value row off L_n (exact hull vertices) and no failed chord test.
3. Every exception is recorded as a failure with its traceback.
A violation of 1 or 2 is a falsification event for `thm:reduction` or `thm:lattice` at that q.

## Outcome (run 2026-12-20, results/icml_extension/wp3_qcap_R02.json)

- 80 of 80 cells ran; no failure of any criterion.
- Q (60 cells; q = 3/4: 14, 3/7: 10, 1/2: 9, 1/3: 8, 2/3: 8, 1/4: 4, 5/6: 4, 4/7: 3): max |V_DP − V_LP| = 8.9e-16
  in both modes; 4,474 value rows, 46,392 chord tests, 0 breakpoints off L_n; 14 cells with positive restriction price.
- R (20 fully revealing cells): max |V_DP − V_LP| = 4.4e-16; 980 rows, 4,872 chord tests, 0 off L_n. No cell had a
  positive restriction price, so the cap step itself is not exercised by this group.
