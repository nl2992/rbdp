# WP1.7: is `prop:supermart` a consequence of a known theorem?

**Answer: largely yes.** Parts (a)–(c) are the standard identification of a robust (upper) conditional probability
with the smallest super-replicating supermartingale, specialised to our setting. The result should be presented as
an application of that duality with a citation, and its use in RB-DP (optimising over strategies while every
feasible strategy keeps its certificate) as the contribution.

## The correspondence

Fix the learner's strategy σ (private coins included). The null ν chooses, at each queried round and given the
public history, a success probability p ∈ [0, q]; the class is rectangular (a product over histories).

- R_σ(h) = sup_ν P_{ν,σ}(first promotion | h) is the upper conditional probability of the promotion event under a
  rectangular set of conditional laws. Under rectangularity it satisfies the robust DP (Iyengar 2005; Nilim &
  El Ghaoui 2005), which is `lem:risk`.
- In game-theoretic probability (Shafer & Vovk), the upper probability of an event E is the least initial capital
  of a supermartingale (for every admissible forecaster) whose value dominates 1_E. For a finite horizon and a
  rectangular class whose one-step sets are compact and convex ([0, q] here), the game-theoretic and the
  measure-theoretic upper probabilities coincide, and the minimal dominating process is the robust DP value: the
  upper Snell-envelope construction for the indicator of the event.
- Part (a) (supermartingale under every ν) and part (c) (pointwise minimality among nonnegative processes that are
  supermartingales under every ν and equal 1 from promotion on) are exactly the super-replication half and the
  minimality half of that duality. Part (b) (a ν* attains the supremum, making M a martingale) is the attainment
  at an extreme point of [0, q] per stage, as in robust DP.

## What remains ours

1. The objects: the event is a first promotion produced by the learner's own randomised query-and-promote strategy,
   with one-round label delay and the learner's coins hidden from the null; the filtration in part (c) has to include
   those coins. This setting-specific care is what the corrected proof handles (FINALISATION_CHECKLIST 1.4).
2. The use: RB-DP optimises over σ subject to M_1 ≤ α, so the certificate comes with the optimal policy rather than
   being built first. Combined with `thm:lattice`, the certificate is computable exactly.
3. The comparison with gates: a gate with test-supermartingale wealth E_t has αE_t ≥ M_t before promotion, by (c);
   the gap is the slack RB-DP spends. This is the bridge to the price of restriction (WP6).

## Action items

- [ ] 1.10: in the paper, cite the duality (Shafer & Vovk, game-theoretic upper probability; Ramdas et al. 2023
  for the testing view) where `prop:supermart` is stated, and present (a)–(c) as its instance here. Keep the
  phrase "derives its certificate" but drop any suggestion that minimality itself is new.
- [ ] WP3.9: verify part (c) against the duality's assumptions (finite horizon, compact convex one-step sets,
  learner coins in the filtration).
- [ ] Locate the exact theorem number in Shafer & Vovk (2019, *Game-Theoretic Foundations for Probability and
  Finance*) for finite-horizon upper probability = robust expectation under rectangular sets; until then cite at
  chapter level.
