# WP1 verdict: tasks 1.2–1.5 (draft, 2026-12-20)

## 1.2 Wider search (first pass)

Searches on risk-budget breakpoints, dyadic or arithmetic lattices, exact risk discretisation, multi-environment
MDPs, robust chance constraints and POSGs returned no paper with an instance-free breakpoint set. Candidates
found for the citation pass (1.3), not yet read:

- Vulcan: Monte Carlo search for chance-constrained MDPs with risk-bounding functions (arXiv 1809.01220).
- Chatterjee et al., expectation optimisation with probabilistic guarantees in POMDPs (IJCAI 2018,
  arXiv 1804.10601): payoff threshold plus risk bound in one POMDP.
- Chow & Pavone's uniform-grid discretisation of the risk threshold (arXiv 1501.02024): confirms the field
  discretises the threshold numerically.

## 1.2–1.3 Citation pass: the three queued papers, read 2026-12-20

- Chow, Tamar, Mannor & Pavone, uniform-grid discretisation for risk-constrained control (arXiv 1501.02024):
  approximates the threshold-state Bellman operator of Chow & Pavone on a uniform grid of the threshold and bounds
  the error (Lemmas III.1–III.5, via Lipschitz continuity in the threshold). Confirms that the closest line of work
  treats the threshold coordinate as continuous and discretises it with error; no exact finite representation.
- Chatterjee, Elgyütt, Novotný & Rouillé, expectation optimisation with probabilistic guarantees in POMDPs
  (IJCAI 2018, arXiv 1804.10601): maximise expected payoff subject to P(payoff ≥ τ) ≥ 1 − α in one POMDP;
  Lemmas 1–3, Theorem 2 give an anytime Monte Carlo method with a risk-tracking state; no budget-structure result.
- Santana-style risk-bounding functions, Vulcan (arXiv 1809.01220): the risk bound is a concave nondecreasing
  function of reward; Theorem 1 gives a sufficient per-history condition for the chance constraint; Monte Carlo
  tree search. Same law; no breakpoint result.

None changes the 1.4/1.5 verdict. Backward citations of the five closest papers (Boutilier & Lu, Chow & Pavone,
Ho et al., RAO*, Fauss et al.) are covered by the matrix; a forward-citation sweep (papers citing Boutilier & Lu
and Chow & Pavone since 2020) is left as a residual check before submission.

## 1.4 Does any work give a breakpoint set independent of the planning model and horizon?

None of the 14 papers read (NOVELTY_MATRIX.md) does. Boutilier & Lu (UAI 2016) compute useful budget levels from
the instance (Section 3) with exponential growth in the horizon (Prop. 2); every constrained POMDP planner read
(Isom; Kim; RAO*, Eq. 12; Ho et al., Eq. 13) splits or updates the budget with model-dependent quantities.

## 1.5 Does an existing theorem imply our lattice as a special case?

**Partly, for the i.i.d. programme; no, for the adaptive programme.** This has to be stated plainly in 1.10.

- Boutilier & Lu's construction forms each parent level as a weighted sum of child levels, with weights equal to
  the transition probabilities (Eq. 2), and then takes a convex hull. If those weights were fixed rationals
  (1 − q, q) at every step, the same induction would put every level in {(1 − q)x + q y : x, y in the previous
  set}, which is our L_n. Our i.i.d. programme (constraint (1 − q)w0 + q w1 ≤ w') has exactly fixed weights, so
  for X = IID the lattice is close to a direct consequence of their argument once one observes that the weights
  are the null's, not the alternative's. Their paper does not make this observation (their weights are model
  transitions and differ across states), so the statement is not in it, but a referee could fairly call the
  i.i.d. case an easy corollary.
- What their argument does not cover:
  1. The adaptive programme adds the cap w0 ≤ w' (equivalently the max in m). Breakpoints of the min over the
     two-constraint region can arise where the cap starts or stops binding; `thm:lattice` shows these crossings
     stay in L_{n−1}. Nothing in Boutilier & Lu or Chow & Pavone gives this.
  2. Partial observability: the alternative's belief changes the costs and the continuation values but not the
     split weights. The lattice is uniform over beliefs and horizon; their levels are per state and per stage.
  3. The resulting exactness of a single finite grid for every (t, β, n), and certified bounds with belief
     interpolation as the only slack.
- Chow & Pavone's threshold-state DP (Thm IV.1, Eq. 7) covers the reduction's form (a coherent one-step risk
  measure applied to next-state thresholds) but proves nothing about breakpoints.

## Consequence for the novelty statement (input to 1.10)

Inherited: threshold or budget as a state (Chow & Pavone; Kim; Ho), convex hull and randomisation (Altman; Kim),
piecewise-linear concave budget values with instance-computed levels (Boutilier & Lu), separate laws for objective
and constraint (Fauss et al.), rectangular robust DP (Iyengar; Nilim & El Ghaoui), and the upper-probability /
supermartingale duality (WP1_7_SNELL.md).

Ours: (i) in a POMDP, the constraint's split weights can be fixed by the null rather than the planning model, which
makes the breakpoint set uniform over beliefs, costs, alternatives and horizon; (ii) under the adaptive null the
extra cap keeps all breakpoints in the same lattice (the non-trivial part of `thm:lattice`); (iii) one finite grid
is therefore exact everywhere, giving certified bounds; (iv) the i.i.d. case follows from the same argument and is
presented as such, not as a separate contribution.

Decision under the tracker's rule: no equivalent result found, but the i.i.d. half is close to implied. Keep the
lattice as the principal theoretical contribution, centred on the adaptive case and the instance-free property,
and add the stronger properties WP7 and WP4 can supply (explicit cardinality |L_n|, the categorical extension,
runtime at matched certified accuracy).
