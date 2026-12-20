# WP6.1–6.2: independent re-derivation of `thm:evidence2` and `thm:evidence3` (drafts/app_evidence_v2.tex), 2026-12-20

Re-derived step by step without reusing `evidence_gap_v2/` code. Algebra checked symbolically, and inequalities on
20,000 random (r, g, B) draws, by `scripts/paper4_continuation/rbdp/icml_extension/wp6_identities.py`. Output in
`results/icml_extension/wp6_identities.txt`: every identity true, 0 violations. Self-derivation only; WP2.5 and
3.15 independent review are still required before the draft enters the paper.

## Identities (symbolic, all hold)

G0 + G1 = 2 v1;  v1 − G1 = g r / (2(1 + r));  A_n = (1 + κ)^{n−1} v1 (B − n + h) with h = (2r/(1 − r²))/(1 + κ);
A1 − A2 = v1 − κ(B − 2)v1 − κ r²/(1 − r²);  (E.8)/(1 − r²) ⇔ 2(B − 2)v1 ≤ 1 − 2r²/(1 − r²).

## thm:evidence2

- (1) Gate upper bound: the leaves are disjoint and the saving ≤ i.i.d. risk × max D_m V. The step uses
  D_n = D_{n−1}(1 + a x_n) and the two sign cases of x_n + a; the second case needs κ r(1 − r) = g r² ≤ g r(1 + r). ✔
- (2) Upper bound on RB-DP, w[F_t(x) + n v1]: the query step is linear in (w−, w+) over {w− ≤ w, w− + w+ ≤ 2w},
  with vertices (w, w) and (0, 2w), the adaptive split at q = 1/2. The (0, 2w) vertex needs
  a x (n − 1)v1 ≤ (a x)⁺ + v1 − G1. This holds for x ≤ 0, and for x > 0 from (E.9), using n ≤ B − 1 and a x ≤ κ. ✔
- (E.8) ⇒ (E.9): numeric, 0 violations; algebraically (E.8) gives (B − 2)v1 ≤ (1 − 3r²)/(2(1 − r²)) < 1. ✔
- Monotonicity A1 ≥ … ≥ A_B under (E.8): needs κ(B − n − 1 + h) ≤ 1, which follows from κ h ≤ 2r²/(1 − r²), i.e.
  κ ≤ r/(1 − r) (true since g < 1). Numeric: 0 violations. ✔
- Equality for α ≤ 1/2: the stake-1 gate "query at 1, promote at 3 after a win", run with probability 2α, has adaptive
  risk 2α · max{0, 1/2} = α and saves α A1 in the limit. ✔

## thm:evidence3

- (1) Betting gate: M is a nonnegative supermartingale under every adaptive null (bet-label win probability ≤ 1/2),
  and Ville gives risk ≤ α. Log growth per pair ≥ λ²/2 (numeric, 0 violations); Wald gives E N ≤ 2 log(2/α)/λ². ✔
  **Open (6.3):** the order of limits (T → ∞, then L → ∞) and the use of Wald under the limit law of
  asymptotically independent pairs. The draft argues convergence of the law of at most B/2 pairs at fixed B; a
  written bound on the O(r^L) dependence at finite L is still needed.
- (2) Stake-1, (E.11) D_k ≤ (1 + a r²)^{k−1}. Case p_i ≥ 0: x_{i+1} = (−r)^δ p_i, so it is positive only for even
  δ ≥ 2, and f_{i+1} ≤ 1 + a r². Case p_i < 0: x_i < −a, and f_i f_{i+1} ≤ 1 − a|x_i| + a r(|x_i| − a) < 1. The
  run-pairing argument covers every factor, with f_1 = 1 and p_1 = a > 0. ✔ The form p*_k = 2^{s−1}(2^{−k})^s holds
  numerically to 1e-12, and Jensen on x^s gives π̄. ✔
- (3) Leaf bound V(h) ≤ ar/(1 − r²) + (B − m)v1; total leaf probability ≤ 1. ✔
- (4) The betting gate reaches M ≥ 1 on a bet win, after at least ⌈log(1/α)/log(1 + λ)⌉ bet labels, so its evidence
  bar is satisfied. ✔
- Query costs (0 < c < v1): per-query subtraction in Step 3; betting-gate accounting B(v1 − c) − 2N v1. ✔

## Status

6.1: re-derived, no error found; one open point (6.3, order of limits / finite-L bound). 6.2: posterior and
likelihood-ratio bounds re-derived (ξ recursion, a|x_i| ≤ κ, D_m ≤ (1 + κ)^{m−1}); the earlier
`exact_validation.py` checks of 400,000 patterns remain the numerical support.
