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

## WP6.3: finite-L replacement for the limit-law step in thm:evidence3(1) (2026-12-20)

The draft takes T → ∞, then L → ∞, and applies Wald to asymptotically independent pairs. A conditional bound at
finite L removes the need for independence and for the limit law.

**Lemma (conditional win probability).** Let L be even with r^L ≤ 1 − r, and put ε = r^L a/(1 − r) (≤ a). Before the
first label of every pair the spin mean x0 satisfies |x0| ≤ r^L ξ ≤ ε, since ξ ≤ a/(1 − r) and the pair starts L
rounds after the last released label. Given the whole past, the bet label wins with probability at least
p_L = (1 + λ_L)/2, where λ_L = g r²(1 − r^L/(1 − r)).
*Proof.* ψ_+(x) = (x + a)/(1 + a x) is increasing, so ψ_+(x0) ≥ (a − ε)/(1 − aε) ≥ a − ε when ε ≤ a. After a win
the second label is two rounds later, at spin mean r²ψ_+(x0) ≥ r²(a − ε). After a loss it is one round later, at
−rψ_−(x0) ≥ r(a − ε) ≥ r²(a − ε). The win probability is (1 + a x2)/2 ≥ (1 + g r² − a r² ε)/2 = p_L. ∎

**Consequence.** With f(p) = p log(1 + λ) + (1 − p) log(1 − λ) and λ = g r²,
γ_L := f(p_L) ≥ λ²/2 − (g r^{L+2}/(2(1 − r))) log((1 + λ)/(1 − λ)).
log M_k − kγ_L is a submartingale with bounded increments. Optional stopping at N ∧ n, with M < 1 before stopping
and M ≤ 1 + λ at stopping, followed by monotone convergence, gives E N ≤ log((1 + λ)/α)/γ_L ≤ log(2/α)/γ_L whenever
γ_L > 0. This holds at every finite L with no independence assumption. Hence
liminf_T VOI_causal ≥ (B − 2 log(2/α)/γ_L) v1 (1 − r^L)², and letting L → ∞ recovers (B − N_α) v1.

**Checks** (`icml_extension/wp6_3_finiteL.py`, results/icml_extension/wp6_3_finiteL.txt): 3,553,278 (r, g, L, x0)
points, 0 violations of the win-probability bound (min slack −1.1e-16) and 0 of the log-growth bound. **Kept
failure:** the first run omitted the condition r^L ≤ 1 − r and found 15,609 violations, all with ε > a. The
condition is necessary for this proof step; it is the same condition as (E.10).

6.3 status: the order-of-limits gap is closed by this lemma (self-derived; review pending). The written proof of
thm:evidence3(1) should be replaced by this finite-L version.

## WP6.6–6.8: explicit finite-horizon bound and minimum horizon (2026-12-20)

**Bound (6.7).** Under (E.8), for even L with r^L ≤ 1 − r and T ≥ BL + 1,
Δ_1(T) ≥ α[B v1 (1 − r^L)² − A_1], with A_1 = (B − 1)v1 + G1. This combines (E.10), a finite-T lower bound on
RB-DP's value of information, with thm:evidence2(1), the gate upper bound valid at every T. It needs no limit.

**Against exact values (6.6).** Script `icml_extension/wp6_finiteT.py` uses the existing certified sweep
(development evidence, 412 cells). 261 cells satisfy (E.8), and 249 of them are long enough for the bound to apply.
In all 249 the bound is positive. Its ratio to the certified gap has min 0.29, median 1.000, max 1.0000017, so at
the sweep's horizons the explicit bound is essentially the exact gap. **One flag kept:** at (B, r, g, α, T) =
(8, 0.2, 0.5, 0.1, 128) the bound, 0.00416666665, exceeds the bracket's lower end by 7.2e-9. The certified bracket is
[0.0041666595, 0.0041666776] and contains the bound, so this is belief-grid slack, not a violation.

**Minimum horizon (6.8).** T*(B, r, g) is the smallest BL + 1 at which the bound is positive. At g = 0.5:

| B | r = 0.05 | r = 0.2 | r = 0.4 |
|---|---|---|---|
| 2 | 5 | 5 | 9 |
| 4 | 9 | 9 | 17 |
| 8 | 17 | 17 | 33 |

The evidence-bar price is provably positive from a horizon of a few rounds per label. The paper's real-data horizons
(T = 32 to 256) are above T* for every B ≤ 8 at these dependences, but the real panel's (r, g) are fitted, not
symmetric, so this does not transfer directly.

**Correction (2026-12-20, math audit) to the WP6.8 table.** `tstar()` does not check (E.8). At g = 0.5, r = 0.4,
(E.8) fails for B = 4 and B = 8, so A_1 is not the gate upper bound there; use max_n A_n. At B = 4, T* = 17 still
holds. At B = 8, max_n A_n = 1.956 exceeds B v1 = 1.333, so this route gives no positive bound at any horizon: the
entry 33 is withdrawn, and the statement "above T* for every B <= 8 at these dependences" does not cover
(B, r) = (8, 0.4). The other eight entries satisfy (E.8). Bound 6.7 itself was checked and is correct as stated.
