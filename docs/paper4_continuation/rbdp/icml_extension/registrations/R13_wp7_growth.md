# R13: WP7.10–7.13, growth of the null-determined candidate sets; registered 2026-12-20 before any run

## Computation
C_0 = {0, 1} and C_n = C(C_{n−1}, N) ∪ C_{n−1}, with C as in R11, computed exactly. The a = 1 active sets are taken
as sumsets (w′ = μ·w), which is the same set and fast.

Reported for each n: |C_n|, the largest denominator in C_n, and the bound d^n + 1 where it applies.

## Nulls
1. q-cap, q = 1/2: K = 2, vertices (1, 0) and (1/2, 1/2). Expected C_n = D_n, so |C_n| = 2^n + 1.
2. q-cap, q = 1/3.
3. Fixed categorical law p = (1/3, 1/3, 1/3).
4. H3: μ = (1/2, 1/4, 1/4), ν = (1/4, 0, 3/4).
5. A three-vertex polytope, K = 3: (1/2, 1/4, 1/4), (1/4, 1/2, 1/4), (1/3, 1/3, 1/3).

n = 1, 2, 3, 4. A level stops when its enumeration would exceed 3·10^6 linear solves; it is then recorded as "not
computed".

## Reading (fixed now)
- Null 1 must give 2^n + 1 exactly; this checks the code against `thm:lattice`.
- Growth is described as observed, polynomial-like or exponential-like in n, from the ratios |C_n| / |C_{n−1}|. No
  general bound is claimed from these five nulls.

Output: `results/icml_extension/wp7_growth.json`.

## Outcome (2026-12-20)

| Null | \|C_1\| | \|C_2\| | \|C_3\| | \|C_4\| | max denominator at n = 4 |
|---|---|---|---|---|---|
| cap q = 1/2 | 3 | 5 | 9 | 17 | 16 |
| cap q = 1/3 | 4 | 10 | 28 | 82 | 81 |
| categorical (1/3, 1/3, 1/3) | 4 | 10 | 28 | 82 | 81 |
| H3 | 7 | 47 | 435 | 3,837 | 4,096 = 8^4 |
| 3-vertex, K = 3 | 7 | 61 | 775 | 9,877 | 6,912 = 4·12^3 |

Checks and reading:
- The code reproduces `thm:lattice`: the q = 1/2 cap gives |C_n| = 2^n + 1 exactly (check passed).
- The q = 1/3 cap and the uniform categorical law both fill the whole grid 3^{−n}Z, giving |C_n| = 3^n + 1.
- The polytope nulls have denominators growing like D^n, with D = 8 for H3 and D = 12 for the 3-vertex null. Their
  set sizes grow by a factor of about 9 and 13 per label. They stay below the full grid D_n + 1: 3,837 against 4,097
  for H3 at n = 4.
- So the candidate set has the same form as the dyadic lattice, a grid of mesh D^{−n}, but D is set by the null's
  vertex system. It is no longer 1/q. A rational polytope null is exactly representable, with lattice size growing
  like D^B in the label budget, where binary labels have 2^B.
- 7.10–7.13: growth observed on five nulls. No general bound on D is claimed; a natural conjecture is the lcm of the
  denominators of the solutions of the active systems. Tractability (7.14–7.19) is open.
