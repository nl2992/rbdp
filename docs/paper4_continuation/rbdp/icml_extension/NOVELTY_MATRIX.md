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

## Chow & Pavone (ACC 2013; arXiv 1511.06980) — checked 2026-12-20

- F1 one fully observed MDP with kernel Q; objective expected cost J_N (Eq. 5).
- F2/F3 constraint R_N ≤ r on a Markov dynamic coherent risk measure of a constraint cost (Defs. II.1, II.5, Eq. 3:
  ρ_k(V) = σ_k(V, x_k, Q(·|x_k,u_k)), so the risk envelope is defined relative to the model's kernel Q).
- F5 the threshold r is carried as a state and the controller chooses a next-state threshold function r'(·),
  subject to d(x,u) + σ_k(r'(x_{k+1}), x_k, Q) ≤ r (feasible set F_k, Eq. 7); Theorem IV.1 proves the DP.
- F6 no convexity or piecewise-linearity result in r; deterministic policies over (x, r).
- F7/F8 none; the follow-up (arXiv 1501.02024) discretises r on a uniform grid.
- F9/F10 none.
- Verdict, important for 1.5 and 1.10: this is the closest precedent for our reduction. RB-DP's split
  w ≥ max{w0, (1−q)w0+qw1} = sup_{p∈[0,q]} (1−p)w0 + p w1 is a one-step coherent risk measure with envelope
  {Bernoulli(p): p ≤ q}. Theorem `thm:reduction` is therefore close to an instance of the threshold-state DP of
  Theorem IV.1, adapted to partial observability, a query budget and randomised (convexified) policies. What is not
  in Chow & Pavone: an envelope independent of the model, the resulting instance-free breakpoint lattice, exact
  finite discretisation and certified bounds. The novelty statement must credit Theorem IV.1 for the threshold-state
  recursion.

## Fauss, Poor & Zoubir (Ann. Statist. 2020; arXiv 1811.04286) — checked 2026-12-20

- F1 expected run length under the worst case over an uncertainty set P_0 (Eqs. 2.13, 2.17).
- F2 error probabilities under the worst case over separate sets P_k (Eqs. 2.14, 2.17); sets are rectangular
  products of conditional families (Eq. 2.6), the same structural type as our adaptive null.
- F3 error probabilities of a sequential test (stopping and deciding), K + 1 hypotheses.
- F4 none: every sample is observed; no query decisions or label budget; no hidden-state alternative beyond a
  time-homogeneous Markov representation.
- F5 Lagrangian/weighted-cost form (2.16); the optimal statistic is a generalised f-dissimilarity ρ_λ
  (Thm 1, Lemma 1: concave, homogeneous); least favourable distributions (Thms 5–9, Cor. 3).
- F6–F8 ρ_λ concave in the likelihood-ratio state; no breakpoint result in an error budget; numerics on a uniform
  grid of the likelihood-ratio plane with interpolation (Section 5).
- F9/F10 none.
- Verdict for task 1.6: separate laws for objective and constraint already appear here (objective over P_0,
  constraints over P_k, both worst case). RB-DP's difference: the objective is a single Bayesian alternative (not a
  worst case), with query and promotion decisions under a budget, and a first-promotion constraint. "Separate laws"
  alone is not a novelty claim; it must be paired with the lattice and the certificate.

## Horák, Bošanský, Kovařík & Kiekintveld (AIJ 2023; arXiv 2010.11243) — checked 2026-12-20

- One-sided POSGs: the uninformed player's belief is the state; Lemma 5.5 value convex in the belief;
  Prop. 5.8 Lipschitz; Props. 5.9–5.12 PWLC representation; HSVI with PWLC bounds.
- No budget or risk coordinate, no breakpoint lattice. Relevance: our null is an adversary that sees the history;
  convexity in the scalar risk budget plays the role of their convexity in belief. No overlap with `thm:lattice`.

## Carrara et al. (NeurIPS 2019; arXiv 1903.01004) — checked 2026-12-20

- Budgeted MDPs with an expected-cost budget β as part of an augmented state (Props. 1–2, Thm 1 budgeted Bellman
  optimality; Thm 2 non-contractivity); solution set concave and increasing in β, exploited by a convex-hull policy
  (Prop. 3, Algorithm 2); continuous states, learned with function approximation.
- Same law for value and budget; breakpoints learned, not fixed; no certificate. No overlap with `thm:lattice`.

## Ono, Pavone, Kuwata & Balaram (Auton. Robots 2015) — checked 2026-12-20 (author copy, web.stanford.edu/~pavone)

- One law for objective and joint chance constraint (state-constraint failure probability), fully observed.
- Method: the chance constraint is bounded by a sum of indicators and moved into the cost by a Lagrangian dual
  variable found by root finding; DP for a fixed multiplier; Theorem 2 gives primal–dual suboptimality bounds.
- No risk budget as a state, no structure of the value in the risk level, no lattice. A duality gap can remain.
- Contrast: RB-DP keeps the constraint exact by carrying w, with no Lagrangian relaxation and no duality gap.

## Kitamura et al. (ICLR 2025; arXiv 2408.16286) — checked 2026-12-20

- Robust constrained MDPs: objective and every constraint are worst cases over one uncertainty set U
  (Def. 1, J_{c_n,U}); epigraph form with a bisection on b0 (Lemma 2, Thm 2), policy-gradient subroutine
  (Thms 3–5, ε-optimal with O(ε^-4) robust evaluations); Theorem 1, Lagrangian methods can fail.
- Same set for both terms; fully observed; no budget-structure result. No overlap with `thm:lattice`.

## Naghshvar & Javidi (Ann. Statist. 2013; arXiv 1203.4626) — checked 2026-12-20

- Active sequential hypothesis testing: Bayesian, single law; the controller picks the experiment; cost is
  expected samples plus a penalty L on error (Problem (P), Def. 1 value functional V*(ρ) on the posterior).
- Theorems 1–3 bound V* (via extrinsic Jensen–Shannon divergence); Defs. 3–5 order and asymptotic optimality.
- No frequentist guarantee under a null class, no label budget, no risk-budget state. Relevance: query choice
  under a single law; RB-DP adds a type-I constraint over an adaptive null.

## Citation-level, recorded as inherited machinery

- Iyengar (2005); Nilim & El Ghaoui (2005): rectangular robust DP, worst case attained at an extreme point per
  stage. RB-DP inherits this for the risk recursion (`lem:risk`: supremum of a linear function of p over [0,q]).
  Not read in full in this audit; the inheritance is standard and already credited in the paper.

## Santana, Thiébaux & Williams, RAO* (AAAI 2016) — checked 2026-12-20 (proceedings PDF supplied by the user)

- F1/F2 one finite-horizon POMDP for reward and constraint (Def. 2).
- F3 execution risk: probability of entering a constraint-violating state over the execution, er(b_0|π) ≤ Δ
  (Eq. 13); safe-prior belief and observation law on non-violating paths (Eqs. 10–11).
- F5 recursion er(b_k|π) = r_b(b_k) + (1 − r_b(b_k)) Σ_o Pr^sa(o | π(b_k), b_k) er(b_{k+1}|π) (Eq. 12); the
  child bound propagated forward divides by the observation probability and subtracts the siblings' risks
  (Eqs. 14–15). The split weights are the model's observation probabilities under the current belief.
- F6–F8 no convexity or breakpoint result; risk bounds are propagated numerically with an admissible heuristic.
- Policies: optimal deterministic policies (Section 4); Lemma 2, risk-based pruning is sound.
- F9 none beyond optimality of the search on termination. F10 none.
- Verdict: RAO*'s Eq. 12 is the same-law split whose weights move with the belief. It is the concrete
  constrained-planning instance of the WP2 moving-breakpoint counterexample, and the right reference for 2.5.

## Ganguly, Panaganti et al. (NeurIPS 2025) — checked 2026-12-20 (proceedings PDF supplied by the user)

- Robust constrained MDPs: maximise reward and keep every expected cost below its threshold against the worst
  model in an (s,a)-rectangular uncertainty set around a nominal model (Eqs. 1, 6); both terms worst case over the
  same set. Builds on the epigraph form of Kitamura et al. (Eq. 2).
- Method: a surrogate problem (Eq. 9, Prop. 1) solved by policy optimisation; Theorems 4.1 and 6.1 give iteration
  complexity for an ε-gap, ε-violation policy under Assumptions 1–3 (Slater margin ξ; discounted-occupancy
  domination β).
- Fully observed; no budget state, no budget-structure result, no query decisions. No overlap with `thm:lattice`.

## Nitinawarat, Atia & Veeravalli (IEEE TAC 2013) — checked 2026-12-20 (journal PDF supplied by the user)

- Controlled sensing for multihypothesis testing: the control chooses the observation channel, not the state.
  Fixed-sample-size and sequential settings; the sequential problem minimises expected stopping time subject to
  error-probability constraints, one law per hypothesis (no adaptive null class).
- Results are asymptotic: error exponents (Prop. 1, Thm 2) and first-order asymptotic optimality of a modified
  Chernoff test (Thms 3–4); causal control can beat open-loop control.
- No finite-horizon exact programme, no label budget, no cost under a separate alternative, no breakpoint result.
  Relevance: closest testing-side precedent for choosing what to observe under error constraints.

## Isom, Meyn & Braatz (AAAI 2008) — re-checked 2026-12-20 (cdn.aaai.org/AAAI/2008/AAAI08-046.pdf)

- One POMDP; constraint on expected (discounted) cumulative cost, E[Σ c] ≤ α for every initial state (Eqs. 4, 6).
- Example of note: quickest change detection with a false-alarm probability bound p(alarm before change) < α,
  written as an expected cost under the same Bayesian change-point model. This is the closest earlier
  "first-action probability" constraint, but under one law, not an adaptive null class.
- Each value vector carries a pair (objective, constraint) over the belief simplex; exact PWL DP update with
  pruning picks the best objective vector that meets the constraint (Section "Dynamic programming", vector
  updates v^{a,z,i}, Eq. 16 belief update). Deterministic policies; no randomisation, no budget-level structure.
- No breakpoint result in a scalar budget; constraint values live on the belief simplex, not as a state.

## Kim, Lee, Kim & Poupart (IJCAI 2011) — re-checked 2026-12-20 (author copy, cs.uwaterloo.ca/~ppoupart)

- One POMDP; expected cumulative cost budget; shows optimal CPOMDP policies can need randomisation.
- Exact update: deterministic via a mixed-integer programme (Eqn. 3), randomised via a minimax quadratically
  constrained programme (Eqn. 5); approximate point-based update with an LP over convex combinations (Eqn. 7);
  remaining budget updated as d_{t+1} = γ^{-1}(d_t − C(b_t, a_t)).
- Value pairs (α_r, α_c) and convex combinations; no breakpoint set in the budget; approximate in practice.
- Verdict for both: same-law constraint; the convex-combination (randomisation) machinery is inherited by RB-DP's
  lower convex hull; no lattice.

## Pending (citation-level only so far)

| Paper | Status | Note to check |
|---|---|---|
| Snell envelope / game-theoretic probability (Shafer–Vovk; Ramdas et al. 2023) | ? | task 1.7: is `prop:supermart` an instance of the Snell envelope of the promotion indicator under the null class? |
