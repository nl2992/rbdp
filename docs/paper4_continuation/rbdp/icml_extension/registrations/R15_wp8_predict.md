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

## Outcome (2026-12-20): the registered rule fails
- 528 settings, none excluded. 102 have Δ_G / VOI_I ≥ 1%.
- The rule |λ| ≥ 0.65 gets accuracy 0.57. Predicting "absent" everywhere gets 0.81.
- Confusion: 22 TP, 280 TN, 146 FP, 80 FN.
- Spearman correlation of |λ| with Δ_G / VOI_I: −0.11 overall, −0.22 at B = 3, −0.24 at B = 4.

Where the restriction price is on the panel:
- By the sign of λ:
  - anti-persistent chains (λ < 0): 88 of 384 settings;
  - persistent chains (λ > 0): 14 of 144.
- The 80 misses all have λ between −0.55 and −0.21 (median −0.39), and all have B ≥ 3 (18 at B = 3, 62 at B = 4).
- By B: 4 of 176 settings at B = 2, 24 of 176 at B = 3, 74 of 176 at B = 4.
- By family: positive cases cluster in a few families (E:lang 15, F:geyser 8, screen100 8, the L/L2 language pairs).
  atlas_v2, sprint_fresh and geyser (D) have none.

Reading (8.2–8.5, 8.8):
- The synthetic R08 pattern does not transfer. Strong dependence of either sign does not predict the restriction
  price on fitted chains.
- On the panel the price is a B ≥ 3 phenomenon, concentrated on moderately anti-persistent chains.
- B is the strongest single predictor seen here. That was not registered, so it is a description, not a validated
  prediction.
- 8.9: the primary comparison is unchanged; this run touches no comparator or cost.
