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
