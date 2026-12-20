# R15: WP8.1–8.5, predict the restriction price from fit-period dependence; registered 2026-12-20

Registered before computing any relation between dependence and Δ_G on the panel. I have seen only the panel's
aggregate numbers that the paper reports.

## Predictor (8.1)
λ = 1 − t01 − t10 of the chain fitted on the fit period. That is the `lam` field of the settings rows, a property of
the fitted chain only.

## Rule (8.2), fixed from the synthetic R08 sweep before looking
R08 gave Δ_G = 0 at |λ| = 0.5 (η = 0.25, 0.75) and Δ_G > 0 at |λ| = 0.8 (η = 0.1, 0.9). Hence:

predict "restriction price present" (Δ_G / VOI_I ≥ 1%) iff |λ| ≥ 0.65.

The rule has no parameter fitted on the panel, so every evaluation below is out of sample for it.

## Outcome (8.3)
- The in-model Δ_G = V_G − V_A of the 528 Phase 13 settings, with V_G the cheapest calibrated comparator of
  adaptive risk ≤ α, and VOI_I = C0 − V_I.
- Settings with VOI_I ≤ 1e-6 are excluded and counted.
- No selection on RB-DP's realised (held-out) performance.

## Reported
- 8.4: the confusion matrix and the accuracy against the base rate, overall, by B, and by sign of λ.
- 8.5: accuracy by source family (the prefix of chain_id before "/"). The rule is fixed, so this is the
  leave-one-family-out estimate.
- The Spearman correlation of |λ| with Δ_G / VOI_I, overall and by B.
- 8.8: every setting with a positive restriction price that the rule misses is listed.

Output: `results/icml_extension/wp8_predict.json`.
