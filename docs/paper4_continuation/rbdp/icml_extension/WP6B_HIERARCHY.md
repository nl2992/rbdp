# WP6B: comparator hierarchy G1–G7 (tasks 6.9–6.14), 2026-12-20

Setting: symmetric chain unless stated, d = 1, q = 1/2, same horizon T, budget B and level α for every class. A
member must have adaptive risk ≤ α. Every class is closed under private mixing of its members, which preserves
validity because risk is linear in the mixing weights (`lem:risk`). "Share" means Δ_G / VOI_A, with Δ_G = V_G − V_A.
Self-derived; review pending.

## 6.9 Definitions

- **G1 batch.** Query all B labels (any schedule) before the first promotion; then any valid decision.
- **G2 stake-1.** Wealth doubles on a win and drops to 0 on a loss. First promotion only after k ≥ 1 released labels,
  all wins; any k and schedule.
- **G3 fixed fraction.** Wealth starts at α and is multiplied by 1 ± λ on each bet label (λ fixed, bets on label 1);
  promote at the round after the first crossing of 1; schedule free, including unbet labels.
- **G4 mixtures.** As G3 with wealth a mixture over λ of G3 wealths.
- **G5 adaptive predictable betting.** As G3 with λ_t ∈ [0, 1] predictable from the public history.
- **G6(A) optimal queries under an evidence rule A.** All valid strategies whose first promotion satisfies the
  automaton rule A (`thm:evlattice`), e.g. BAR_m: at least m labels and the latest a win. RB-DP solves G6 exactly.
- **G7 RB-DP.** All valid strategies.

## 6.10 Inclusions

G3 ⊆ G4 (point-mass mixture) ⊆ G5. A mixture martingale is a predictable-betting wealth with implied fraction equal
to the posterior-weighted mean of λ. G2 ⊆ conv(G5): λ = 1, with private mixing over the threshold k.
G5 ⊆ G6(BAR_1): with nonnegative bets wealth rises only on a win, so the crossing round's latest label is a win.
G1 ⊆ G6(BAR_B) ⊆ G6(BAR_1) ⊆ G7. G5 ⊆ G7 by Ville. So V_G7 ≤ V_G6(BAR_1) ≤ V_G5 ≤ V_G4 ≤ V_G3, V_G1 and V_G2.

## 6.11–6.12 Which classes give a provable gap

| Class | Small dependence, (E.8) | Fixed dependence, B → ∞ | Source |
|---|---|---|---|
| G1 | ≥ α g r/(2(1 + r)) | Δ ≥ (B − N_α)v1 − ar/(1 − r²): share → 1 | evidence2(2), evidence3(3) with m = B |
| G2 | ≥ α g r/(2(1 + r)) | share ≥ 1 − π̄ − O(1/B) ≥ 1/2 | evidence3(2) |
| G3–G5 | ≥ α g r/(2(1 + r)), by G5 ⊆ G6(BAR_1) | share → 0: G3 with λ = g r² is within N_α v1 | evidence2(2), evidence3(4) |
| G6(BAR_m), m ≤ log(1/α)/log(1 + λ) | ≥ α(B v1 − A_m) | share → 0 | evidence2(3), evidence3(4) |
| G6(BAR_m), m − N_α → ∞ | as above | Δ ≥ (m − N_α)v1 − ar/(1 − r²) | evidence3(3) |

The optimisers for G3–G6 (6.11): G6 is solved exactly by RB-DP with the automaton. G3 and G4 are reached from above by
the explicit gate of evidence3(1), which is in G3; their exact optima are not computed in closed form. The gaps in
the table are lower bounds on Δ_G that hold for the whole class.

## 6.13 Broadest class with a nonvanishing asymptotic share

**Proposition (alternative promotion bound).** Let G be any class of valid strategies whose first-promotion
probability under the alternative is at most π̄ < 1 for every member and every B. Then
liminf_B liminf_T Δ_G / VOI_A ≥ 1 − π̄.
*Proof.* At a first-promotion leaf the saving is at most V(h) ≤ ar/(1 − r²) + B v1 (Step 3). Summing over leaves,
the saving is at most π̄(B v1 + ar/(1 − r²)). Combined with VOI_A ≥ (B − N_α)v1 (evidence3(1)) and VOI_A ≤ B v1,
this gives Δ_G / VOI_A ≥ 1 − π̄ − O(1/B). ∎
G2 satisfies it with π̄ = min{1/2, 2^{s−1}α^s} by (E.11). G1, and bars growing linearly in B, satisfy a different
condition (forced pre-promotion spending). These two mechanisms, a capped promotion probability and forced spending,
are the broadest characterisation found: a class without either contains the G3 gate of evidence3(1), whose share
vanishes.

## 6.14 Counterexamples to overgeneralisation

1. Evidence bars below log(1/α)/log(1 + λ): share → 0 at fixed dependence (evidence3(4)).
2. Exact zero gap: r = 0.8, g = 0.64, B = 3, T = 8, α = 0.1, BAR_1 (independent LP, |gap| ≤ 3e-15).
3. Asymmetric chains: both positive and zero gaps occur for evidence bars and for stake-1 (sweep counterexamples).
4. No universal gap against e-process decisions: by `prop:supermart`, RB-DP's own risk-to-go M_t/α is a test
   supermartingale whose first-promotion rule reproduces RB-DP. A betting gate that may use the planning model's
   wealth therefore has zero gap. Separations hold only against the named architectures above.
