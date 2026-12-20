# WP1.3: forward-citation sweep (2026-12-20)

Source: the Semantic Scholar citation graph (first 200 citers per paper). Abstracts were read from arXiv or Semantic
Scholar. Papers citing the five closest works:
- Boutilier & Lu 2016: 73 citers.
- Santana et al. 2016 (RAO*): 87 citers.
- Ho et al. (Recursively-constrained POMDPs): 4 citers.
- Fauss et al. (minimax sequential tests for Markov processes): 18 citers.
- Chow & Pavone 2013: 22 citers.
114 citers date from 2020 or later. All of them were screened by title, and the risk, chance, budget, threshold and
sequential-testing candidates by abstract.

## Lattice and priority question (1.4/1.5): unchanged
No citing paper gives an exact finite representation of the risk-budget or threshold coordinate. The closest:
- Threshold UCT (Kurečka et al., arXiv 2412.13962): MCTS that estimates Pareto curves of cost against utility, i.e.
  the value as a function of the threshold, from samples. This is an estimate, not an exact breakpoint set.
- FPTAS for constrained MDPs under local transitions (2023): discretises the budget with approximation error.
- Bellman distributional certificates for chance-constrained MDPs (arXiv 2609.30856): a Bellman recursion for
  violation probabilities, used for sample complexity. No budget lattice.
- Last-chance policy identification and risk-budgeted recovery (arXiv 2609.36741): diagnosis under resource
  depletion. The budget is a resource, not a risk lattice.
- Chow & Pavone's citers: uniform-grid threshold discretisation (Chow et al. 2013/2015), CVaR and spectral-risk RL,
  and time-consistent risk measures. All treat the threshold as continuous.
The WP1_VERDICT conclusion stands: no instance-free breakpoint set and no theorem that implies the lattice.

## Related work not in refs.bib: candidates for the user's decision
These are not priority threats. They are sequential tests and policy comparisons on Markov data, close to the
paper's evidence-rule side.
- Sequential one-sided hypothesis testing of Markov chains (arXiv 2501.13187, 2025): a known null transition
  matrix and a composite alternative; a generalised SPRT family.
- Asymptotically optimal sequential testing with Markovian data (arXiv 2602.17587, 2026): an α-correct one-sided
  test where the null is a set of transition matrices; an instance-dependent lower bound on stopping time and a
  matching test. This is the closest to the paper's adaptive-null comparators: it is a testing optimum, where RB-DP
  is a cost-optimal acquisition and promotion plan.
- Policy comparison with near-optimal stopping (arXiv 2503.10966, 2025): sequential comparison of two robot
  policies with small samples; the same use case as challenger-versus-incumbent promotion.
The paper is not edited. Whether to cite these is the user's call.

Status: 1.3 [x].
