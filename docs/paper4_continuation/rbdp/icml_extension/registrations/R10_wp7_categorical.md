# R10: WP7.1–7.5, the lattice for a fixed categorical null; registered 2026-12-20 before any run

## Statement to check
The null is a fixed law p = (p_1, …, p_K) on K outcomes, with rational p_y and common denominator d. Set L_0 = {0, 1}
and L_n = {Σ_y p_y x_y : x_y ∈ L_{n−1}}. Then L_n ⊆ d^{−n}Z ∩ [0, 1].

The query step is G(w) = min{Σ_y p_y V_y(w_y) : Σ_y p_y w_y = w, w_y ∈ [0, 1]}. If each V_y is convex piecewise
linear with breakpoints in L_{n−1}, then G is convex piecewise linear with breakpoints in L_n.

Argument: substitute u_y = p_y w_y. Then G is the infimal convolution of the functions u ↦ p_y V_y(u/p_y), which
have breakpoints at p_y·L_{n−1}. The infimal convolution of convex piecewise-linear functions merges their segments
in slope order. Its breakpoints are partial sums of segment lengths, each of the form Σ_y p_y x_y with
x_y ∈ L_{n−1}.

## Check (exact rationals)
- K ∈ {3, 4, 5}; d ∈ {2, 3, 4, 8}; n ∈ {1, 2, 3}; 20 random instances per (K, d, n), seed 20261224: 720 instances.
- p is random with denominator d and every p_y > 0, so K ≤ d. Pairs with K > d are skipped and counted.
- Each V_y is a random convex piecewise-linear function on [0, 1] with 1–4 breakpoints drawn from L_{n−1}, with
  random rational values.
- G is computed two independent ways:
  - (a) the slope-merge formula;
  - (b) an exact LP solved by vertex enumeration at every point of d^{−n}Z ∩ [0, 1], plus 3 random off-lattice
    rationals.
- Pass when (a) = (b) at every evaluated point, and every breakpoint of (a) lies in L_n (enumerated exactly).
- Failures are kept.

## Not covered
The full multi-step programme with K-outcome emissions and the adaptive (polytope) null; those are WP7.6–7.13.

Output: `results/icml_extension/wp7_categorical.json`.

## Amendment (2026-12-20, after 40 of 720 instances, before any analysis)
Vertex enumeration over all constraint subsets is infeasible at K = 5: C(30, 9) is about 1.4e7 subsets per point.
Method (b) is now basic-solution enumeration, which is the same LP optimality characterisation. An optimal split has
every w_y at a breakpoint of V_y except at most one coordinate, and the equality constraint fixes that one. It
shares no code with the slope merge. The 12-point limit for K = 5 is dropped. The run restarts from scratch, and
the first 40 instances (0 mismatches, 0 off-lattice) are not used.
Second implementation fix, also before any results: L_n is now built as a sumset one coordinate at a time. This is
the same set; the K-fold product would have needed up to 65^5 terms at d = 8, n = 3.

## Outcome (2026-12-20)
- 360 instances ran. 360 more were skipped as registered, because K > d leaves no strictly positive p with
  denominator d.
- 10,540 evaluation points: 0 value mismatches between the slope merge and the basic-solution LP, and 0 breakpoints
  outside L_n.
- Output: `results/icml_extension/wp7_categorical.json`.

Reading:
- 7.1: the infimal-convolution step holds for a fixed K-outcome law, and the argument above is the proof.
- 7.2: the candidate set is L_n = Σ_y p_y L_{n−1}.
- 7.3: it lies in d^{−n}Z, so |L_n| ≤ d^n + 1 for any K, with d the common denominator of p. For K = 2, p = (1/2, 1/2)
  this is the dyadic lattice of `thm:lattice`.
- 7.4: the exact query update is the slope merge.
- 7.5: this checks the one-step lemma for K = 3, 4, 5. The full multi-step programme with K-outcome labels is not
  run.
- The minimum with the no-query branch and the hull add no breakpoints (app:lattice step iv), so the induction
  carries over; the self-derived step is pending the 3.15 review.
