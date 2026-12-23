# R12: WP7.9, multi-step closure of the candidate set; registered 2026-12-20 before any run

## Statement
Fix a finite set S ⊂ [0, 1] containing 0 and 1. Let f and g be convex piecewise-linear functions on [0, 1] with
breakpoints in S, and let P be a value at w = 1, the immediate-promotion option. Set h = min(f, g), with
h(1) := min(h(1), P), and let ĥ be its lower convex hull. Then every breakpoint of ĥ lies in S.

This is `app:lattice` step (iv) with S in place of D_n. It uses no structure of the null, so by induction on (t, n)
the per-step candidate sets C_n = C(C_{n−1}, N) ∪ C_{n−1} of R11 close over the whole programme: the wait branch
carries C_n, the query branch C(C_{n−1}, N), and the minimum plus hull add nothing.

## Check (exact rationals)
- 2,000 random triples (f, g, P), seed 20261226.
- S is random: 3–12 points with denominators up to 12, plus a mix of named sets (the q = 1/3 cap lattice L_3 and R11's
  C_1 for H3).
- f and g are random convex functions with 1–6 interior breakpoints drawn from S.
- ĥ is computed exactly: min evaluated on S ∪ {crossings}, then the lower hull. Pass when every vertex of ĥ is in S.
- Also counted: how often a crossing point is a vertex of h but is removed by the hull (expected: every time).

Output: `results/icml_extension/wp7_closure.json`.

## Outcome (2026-12-20)
2,000 trials, 0 hull vertices outside S. In 611 cases a crossing point was a vertex of min(f, g); the hull removed it
every time (0 crossing vertices survive). Output: `results/icml_extension/wp7_closure.json`.

Reading: the minimum plus hull step adds no breakpoints for any finite S. Combined with R11's one-step set, the
null-determined candidate sets C_n close over the whole programme for rational polytope nulls. The proof is the
`app:lattice` (iv) argument verbatim, so it is self-derived and pending the 3.15 review. Growth of |C_n| (7.10–7.13)
is open.
