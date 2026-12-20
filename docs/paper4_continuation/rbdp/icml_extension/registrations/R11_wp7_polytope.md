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

## First run and amendment (2026-12-20, after results; first output kept as `wp7_polytope_v1_pinbug.json`)
The first run found 158 kinks: 136 in C, 22 not in C, and 0 unresolved. The H3 and q-cap instances passed.

All 22 misses came in adjacent pairs one grid step apart (53/240 and 9/40 = 54/240, and so on), in 3 instances. A
kink lying strictly inside a grid interval was "confirmed" at a spurious point on the extended line of the
neighbouring segment. The confirmation only checked G(x) against one line, and G is linear up to the true kink.

The fix:
- Candidates are the intersections of the lines of segments i−2, i−1, i, i+1, plus the grid point.
- A candidate counts as a kink only if G's one-sided slopes at x differ (step 1/(240·10^4)).
- A slope change with no confirmed candidate counts as unresolved.

This is a detection change made after seeing the results. It is reported as such, and both outputs are kept.

## Outcome after the amendment
- 60 instances, 147 confirmed kinks, all 147 in C(S, N); 0 unresolved. Output: `wp7_polytope.json`.
- The 11 spurious pairs from the first run became 11 true kinks, all in C (158 − 22 + 11 = 147).
- Named instances: H3 has one kink, at 5/8 ∈ C. The q = 1/3 cap has kinks at 1/6 and 2/3, both in C and both
  points of the split-rule lattice.

Reading:
- 7.6–7.8: for one query step under a rational polytope null, the breakpoints lie in a finite set determined by the
  null's vertices and the previous breakpoint set. They do not depend on the alternative, the costs or the horizon.
  Iterating gives a null-determined candidate set C_n = C(C_{n−1}, N) for every n. The paper's cap lattice
  (M = 2, K = 2) and R10's categorical lattice (M = 1) are special cases.
- This sharpens WP2B's classification. H3 lies outside the dyadic lattice of `thm:lattice` but inside the
  null-determined set C_1, so it is "outside our lattice", not "no null-fixed finite representation". Only H1, H2
  and belief-dependent H4 move breakpoints with the alternative or the costs.
- Not checked: whether the hull and the no-query branch keep the candidate set closed over several steps, though
  the same argument as `app:lattice` step (iv) applies (7.9); denominator growth and |C_n| (7.10–7.13); tractability
  (7.14–7.19). The parametric-LP argument is self-derived and pending the 3.15 review.
