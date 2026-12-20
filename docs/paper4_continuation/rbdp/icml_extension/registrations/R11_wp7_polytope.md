# R11: WP7.6–7.10, candidate breakpoints for rational polytope nulls; registered 2026-12-20 before any run

## Statement to check (one query step)
The adaptive null picks, at each step, any law in N = conv{μ^1, …, μ^M} over K outcomes (rational entries). The query
step is

  G(w′) = min Σ_y μ̄_y V_y(w_y)  s.t.  μ^j · w ≤ w′ for all j,  w ∈ [0, 1]^K,

where each V_y is convex piecewise linear with breakpoints in a finite set S, and μ̄ is the alternative's predictive
law (any positive weights). Claim: every breakpoint of G lies in the finite set

  C(S, N) = { w′ : (w, w′) solves μ^j · w = w′ for j ∈ A, w_y = s_y ∈ S ∪ {0, 1} for y ∈ F,
              with |A| + |F| = K + 1 and a unique solution }.

C depends only on N and S. It does not depend on the alternative, the costs or the horizon.

Reason: G is the value of a parametric LP in w′. Its breakpoints are the values of w′ at which the optimal basis
changes, and there one more constraint (a null facet or a breakpoint hyperplane) becomes active. That gives K + 1
active constraints in the K + 1 unknowns (w, w′). For M = 1 this reduces to R10's sumset. For the paper's cap
(K = 2, N = conv{(1, 0), (1 − q, q)}) it reduces to the split rule m(a, b) = max{a, (1 − q)a + qb}. For H3 it
contains 5/8: w = (1, 0, 1/2) with μ and ν both active.

## Check (exact rationals)
- K ∈ {2, 3}, M ∈ {1, 2, 3}; null entries with denominators in {2, 3, 4}; S = 2–4 random points of d^{−1}Z for
  d ∈ {2, 3, 4}; random convex V_y with breakpoints in S; random positive alternative weights.
- 10 instances per (K, M), seed 20261225: 60 instances.
- G is evaluated exactly by enumerating every vertex of the hyperplane arrangement (null facets at w′, the
  hyperplanes w_y = s, s ∈ S ∪ {0, 1}), keeping the feasible ones.
- Kinks are located on the grid w′ = j/240 and pinned exactly by intersecting the lines of the two neighbouring
  segments; the pin is confirmed by evaluating G there. Unconfirmed pins are counted as unresolved.
- Pass when every confirmed kink lies in C(S, N), with also the H3 instance and the q-cap instance reproduced.

Output: `results/icml_extension/wp7_polytope.json`.
