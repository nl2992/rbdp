# Theorem-level novelty matrix (WP1, tasks 1.8–1.9)

Each cell cites the prior paper's own numbering. "checked" = read in the paper's full text on the date given;
"citation-level" = not yet read beyond the abstract or our earlier appendix; cells marked `?` are open.
Texts read are cached outside the repo (copyright); page and equation references are enough to re-check.

## Fields

F1 objective law · F2 constraint law · F3 constrained quantity · F4 information acquisition · F5 constraint-state
update after an observation · F6 value convex/concave in the level · F7 breakpoints known in advance ·
F8 dependence of the level grid on the instance (transitions, belief, costs, horizon) · F9 certified bounds ·
F10 link to anytime-valid testing.

## RB-DP (this paper)

F1 one fitted HMM alternative. F2 sup over the rectangular adaptive null class. F3 probability of a first
promotion (type-I error). F4 hard budget of B label queries, one-round delay. F5 w ≥ m(w0,w1) =
max{w0,(1−q)w0+qw1}, weights fixed by the null (`lem:risk`, `cor:oneconstraint`). F6 lower convex hull, piecewise
linear in w (`thm:lattice`). F7 yes: breakpoints in L_n, fixed by q and the labels left n (`thm:lattice`). F8 none:
L_n depends on q and n only (not on t, belief, costs, alternative or horizon). F9 L ≤ V* ≤ U, belief interpolation
the only slack (`cor:sandwich`). F10 risk-to-go/α is a test supermartingale (`prop:supermart`).

## Boutilier & Lu (UAI 2016) — checked 2026-12-20 (auai.org/uai2016/proceedings/papers/246.pdf)

- F1/F2 one fully observed MDP for both value and budget (Eqs. 1–2).
- F3 expected budget spent, c_i^a + γ Σ_j p_ij^a b_j ≤ b (Eq. 2); undiscounted variant discussed.
- F4 none (budget is a resource, not information).
- F5 the parent budget is a transition-weighted sum of child budgets, with weights p_ij^a from the model (Eq. 2).
- F6 Theorem 4: V^t(i,·) piecewise linear, concave, monotone in b (finite horizon); Theorem 5: concave, monotone
  (infinite horizon). Proposition 1: finitely many deterministically useful budget levels.
- F7/F8 the useful levels are computed from the instance: b = c_i^a + Σ_j p_ij^a b_σ(j)^{j,t−1} over assignments σ
  (Section 3, "potentially useful budget levels"), so they depend on costs and transition probabilities and are
  recomputed at every (i, t). Proposition 2: at most O((|A| d)^t)-type growth, exponential in the horizon.
- F9 exact for the MDP via convex hull; no partial observability, so no belief slack.
- F10 none.
- Verdict for 1.4/1.5: piecewise linearity and concavity in the budget are established here (we cite this). The
  breakpoint set is instance- and horizon-dependent. Our lattice is not a special case: in RB-DP the split weights
  come from the null (q, 1−q, and the max), not from the alternative's transition or observation probabilities,
  which is what makes the set instance-free. The same-law analogue of their Eq. 2 is exactly the moving-breakpoint
  case of WP2 (breakpoint at w = p).

## Ho et al., RC-POMDPs (UAI 2024) — checked 2026-12-20 (arXiv 2310.09688 v3 and PMLR 244 text)

- F1/F2 one POMDP for reward and cost (Defs. 1–2, Eq. 1).
- F3 expected cumulative cost, vector-valued (Problem 1, Eq. 6); recursive per-history bound (Def. 3, Eqs. 9–11).
- F4 none beyond the POMDP's own observations.
- F5 d(h_{t+1}) = γ^{-1}(d(h_t) − C(b_t,a_t)) (Eqs. 12–13): deterministic subtraction of the expected immediate
  cost; augmented state (b_t, d(h_t)) (Prop. 2).
- F6 no result on convexity or piecewise linearity of the value in the budget found in the text.
- F7/F8 no breakpoint or budget-discretisation result.
- F9 Theorem 4: ARCS returns an admissible ε-optimal policy if it terminates; not complete.
- F10 none.
- Other: Theorem 1, a deterministic optimal policy exists for k = ∞ (contrast: RB-DP needs randomisation,
  `tab:derand`); Theorem 2, Bellman optimality with the recursive constraint.
- Verdict: closest in spirit (history-wise constraint), different constrained quantity and update; no lattice.

## Pending (citation-level only so far)

| Paper | Status | Note to check |
|---|---|---|
| Isom, Meyn & Braatz (AAAI 2008) | checked 2026-12-01 (earlier) | constraint value as a second vector over the belief simplex; re-record equation numbers |
| Kim et al. (IJCAI 2011) | checked 2026-12-01 (earlier) | point-based CPOMDP; approximate; re-record numbers |
| Carrara et al. (NeurIPS 2019) | ? | budgeted RL; PWLC in budget, learned |
| Santana et al. RAO* (AAAI 2016) | ? | chance constraint under one model; how risk is allocated to children |
| Ono, Pavone et al. (2015) | ? | risk allocation; dual/Lagrangian |
| Chow et al. (2013/2015) | ? | CVaR / chance constraint as state |
| Iyengar (2005); Nilim & El Ghaoui (2005) | ? | rectangularity; worst case on the cost law |
| Kitamura et al. (2025); Ganguly et al. (2025) | ? | robust constrained MDPs; both laws worst case |
| Fauss et al. (2020) | ? | minimax sequential tests over rectangular families; any planning of samples? |
| Naghshvar & Javidi (2013); Nitinawarat et al. (2013) | ? | active sequential testing; single law |
| Horák et al. (2023) one-sided POSGs | ? | scalarised belief of the uninformed player; PWLC structure |
| Snell envelope / game-theoretic probability (Shafer–Vovk; Ramdas et al. 2023) | ? | task 1.7: is `prop:supermart` an instance of the Snell envelope of the promotion indicator under the null class? |
