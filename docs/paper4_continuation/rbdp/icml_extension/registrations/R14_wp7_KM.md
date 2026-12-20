# R14: WP7.14–7.16, candidate-set size against K and M; registered 2026-12-20 before any run

- Random rational polytope nulls with K ∈ {2, 3, 4} outcomes and M ∈ {1, 2, 3} vertices.
- Vertex entries have denominators in {2, 3, 4}; every vertex has at least one positive entry outside outcome 0.
- 8 nulls per (K, M), seed 20261227: 72 nulls.
- For each null, |C_1|, |C_2| and the largest denominator at n = 2 (R13 code). The enumeration limit is 3·10^6
  solves; nulls that hit it are recorded as such.
- Reported: the median and max of |C_2| and of the denominator by (K, M). Reading: the direction of the dependence on
  K and on M, nothing more.

Output: `results/icml_extension/wp7_KM.json`.

## Outcome (2026-12-20)
All 72 nulls were computed; none hit the limit.

| K \ M | 1 | 2 | 3 |
|---|---|---|---|
| 2 | 5 (max 10) | 11 (41) | 10 (41) |
| 3 | 10 (17) | 11 (125) | 19 (183) |
| 4 | 10 (17) | 17 (57) | 36 (183) |

Entries are the median |C_2|, with the max in brackets. The largest denominator at n = 2 moves with them: median 4 to
33, max 256.

Reading:
- 7.14–7.16, direction only. With one vertex (a fixed law), |C_2| is bounded by d^2 + 1 for d ≤ 4, whatever K is.
- Adding vertices raises both the median and, much more, the tail. Single nulls reach |C_2| = 183 and denominator
  256 at M = 3.
- More outcomes raise the median at M = 3 (19 at K = 3, 36 at K = 4).
- The cost driver is the vertex system's denominators, not K alone. A null with few vertices and small denominators
  stays close to the binary case. A "hard example" for 7.17 is any null whose active systems have large
  determinants: the 3-vertex nulls here, and R13's 3-vertex null with base 12.
- 7.18–7.19 (certified fallback): the sandwich of `app:proofs` applies to any finite grid. When C_n is too large,
  the coarse-grid L ≤ V* ≤ U bracket remains available. This rests on the existing proof; nothing new was run.
