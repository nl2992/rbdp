# WP3.10: audit of `thm:evlattice` (app_evlattice.tex), 2026-12-20

Self-audit. Status: **holds; no text change.** Independent review (3.15) is still required. Numerical gate: R03.

- Risk recursion: admissibility only zeroes π at some histories; the null is unchanged, so `lem:risk` holds. ✔
- State: the automaton state is a recursive function of released labels (d = 1: every queried label is released
  before the next decision), so the admissible continuation set depends on (t, n, z) only. ✔ Kuhn: the behavioural
  equivalent keeps the promotion support if it sets π = 0 off the mixed strategy's reach. ✔
- Hull: if (z, B − n) is not in A, the point (1, P) is removed and f = min(C_N, C_Q) stays nonincreasing. Never
  promoting is admissible, so values are finite. ✔
- Lattice: steps (ii), (iii) and (v) of `app:lattice` use only that g_0 and g_1 are convex, nonincreasing and PWL
  with breakpoints in L_{n−1}, not that they come from the same automaton state. That is what allows
  δ(z, 0) ≠ δ(z, 1). Step (iv) does not depend on whether P lowers f(1), since 1 ∈ L_n. ✔
- Depth min(n, T − t): at t = T both branches are constant in w, so the hull has vertices {0, 1} = L_0; the
  recursion gives max(min(n, T − t − 1), min(n − 1, T − t − 1) + 1) ≤ min(n, T − t), using L_k ⊆ L_{k+1}. ✔
  The same depth bound holds for `thm:lattice` (no automaton), which the main statement does not mention.
- Sandwich (d) for q ≠ 1/2: the restricted C_Q is ≥ the true one on the grid and equal at its breakpoints. Every
  breakpoint is attained with w_0, w_1 in L_{n−1}: corners in the F region, (v, v) at the boundary of A, and w_0 = w_1
  = w' at breakpoints of H. Hence the restricted hull equals the true hull. ✔ This also supplies the argument the
  main appendix's "Rational cap" paragraph cites.
- Belief-dependent rules can break concavity and so the lower bound; this is stated. ✔
