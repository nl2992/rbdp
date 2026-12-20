# R14: WP7.14–7.16, candidate-set size against K and M; registered 2026-12-20 before any run

- Random rational polytope nulls with K ∈ {2, 3, 4} outcomes and M ∈ {1, 2, 3} vertices.
- Vertex entries have denominators in {2, 3, 4}; every vertex has at least one positive entry outside outcome 0.
- 8 nulls per (K, M), seed 20261227: 72 nulls.
- For each null, |C_1|, |C_2| and the largest denominator at n = 2 (R13 code). The enumeration limit is 3·10^6
  solves; nulls that hit it are recorded as such.
- Reported: the median and max of |C_2| and of the denominator by (K, M). Reading: the direction of the dependence on
  K and on M, nothing more.

Output: `results/icml_extension/wp7_KM.json`.
