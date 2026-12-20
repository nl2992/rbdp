# WP5.8: one post-promotion controller for every method (2026-12-20)

## Claim checked
main.tex (app, "How each baseline was run") and the Phase 13 config ("RB-DP's post-promotion controller for every
method (iidlib.Post)") say every comparator uses RB-DP's controller after its first promotion. The comparisons
therefore differ only in the querying and first-promotion rule.

## Evidence
- Code path. `iidlib.Post` builds RB-DP's own `_Solver`, calls `_build_post()`, and prices promotion with
  `_Evaluator._promote_exact`. These are the same routines RB-DP uses for its own promotion values.
- Every comparator evaluator takes this one `post` object:
  - Phase 7/9 via `runner.get_post`;
  - Phase 11 via `get_post`;
  - Phase 12b and R08 via fresh `Post(ch)`;
  - Phase 13 via `get_post`.
- No comparator has its own post-promotion logic.

## Bug found and fixed
`runner.get_post` cached `Post` objects by (t01, t10, e0, e1, prior1, T, B) and left out c and k, although `Post`
depends on both. At (3/4, 3/4, 0.1, 0.9, 1/2, T = 16, B = 3), P(4, 1, 0.5) is 6.190 at c = 0.01, 6.180 at c = 0 and
6.395 at k = 0.05.
- Every `get_post` caller (Phase 7 run_study, Phase 9, Phase 11, Phase 13 panel) builds chains with the defaults
  c = 0.01 and k = 0. The runs that vary c or k (Phase 12b, R08, R17, R19) build `Post` fresh or do not use it. No
  committed result is affected.
- The key now includes c and k. Verified directly: chains that differ only in c get distinct `Post` objects (6.190 vs
  6.180), and an identical key returns the cached one. The pytest suite was not run, because pytest is not installed
  in this environment and `test_iid_tightness.py` imports it.

Status: 5.8 [x].
