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
