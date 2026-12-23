# WP3.4: line-by-line audit of the lattice proof (`app:lattice`, steps i–vi), 2026-12-20

Scope: the proof of `thm:lattice` on the branch paper. Focus on step (iii), the adaptive cap, which WP1 identified
as the part not implied by Boutilier & Lu. Status after this audit: **no gap found that breaks the theorem; four
presentation gaps to close in the text.** This is a self-audit; it does not replace the independent review (3.15).

## Induction hypothesis

At t+1, for every β and n: W(t+1, β, n, ·) is convex, nonincreasing and piecewise linear on [0, 1] with breakpoints
in L_n. Step (ii) uses all three properties, but the proof states only the breakpoint part as "the claim".
**Gap G1 (presentation):** state the full hypothesis (convex, nonincreasing, PWL, breakpoints in L_n) and note
that each property is preserved: convexity by the hull, monotonicity because every branch is nonincreasing in w'.

## Step (i), wait branch — correct

Same n, same lattice; adding pos(β) shifts the value.

## Step (ii), query under the i.i.d. null — correct

- Tightness of (1 − q)w0 + q w1 ≤ w' up to the caps w_y ≤ 1 follows from the g_y being nonincreasing.
- The infimal convolution of convex PWL functions on intervals merges pieces by slope. The corners of the minimiser
  path are pairs of breakpoints (x, y) in L_{n−1} × L_{n−1}, so the breakpoints of F are (1 − q)x + q y in L_n.
- Zero weight P(y | β) = 0 gives g_y ≡ 0, one flat piece on [0, 1]; covered by (v).

## Step (iii), query under the adaptive null — correct, with two gaps to state

- Constraint: max over p in [0, q] of (1 − p)w0 + p w1 is linear in p, so it equals
  max{w0, (1 − q)w0 + q w1} = m(w0, w1). ✔
- On the line (1 − q)w0 + q w1 = w', w0 ≤ w' iff w0 ≤ w1, since w' is a convex combination of w0 and w1. ✔
- The feasible w0 on the line form an interval [max(0, (w' − q)/(1 − q)), min(1, w')]. Its left end is ≤ w' for
  w' ≤ 1, so the cap never empties the set. ✔
- With φ convex, the constrained minimiser is min(w0*(w'), w'), with w0* the smallest unconstrained minimiser.
  The value is F(w') on A = {w0*(w') ≤ w'} and H(w') = g0(w') + g1(w') elsewhere. ✔
- Breakpoints of C_Q lie in bp(F) ∪ bp(H) ∪ ∂A. bp(F) ⊂ L_n by (ii); bp(H) ⊂ L_{n−1}. ∂A is where the minimiser
  path meets the diagonal. Each path segment is axis-parallel with its fixed coordinate v in L_{n−1}, and meets the
  diagonal only at (v, v), that is at w' = v. ✔
- **Gap G2:** A need not be an interval: the path can cross the diagonal several times. The proof only counts
  boundary points, so the conclusion holds, but the text says "the boundary of A" as if A were a single interval.
  State that A is a finite union of intervals with endpoints in L_{n−1}.
- **Gap G3:** the argument needs the minimiser path to be continuous and monotone in w' under the left-end
  tie-breaking rule. This follows from the merge-by-slope construction: the path is the concatenation of pieces,
  each moving one coordinate monotonically. Say so where w0* is defined, not only in (v).
- C_Q convex: the constraint set {max(w0, (1 − q)w0 + q w1) ≤ w'} is convex in (w0, w1, w') and the objective is
  jointly convex, so the partial minimum is convex. ✔ The proof cites Theorem `thm:reduction`(d) for this; fine.

## Step (iv), minimum and hull — correct

- f = min(C_N, C_Q). At a crossing where both branches are linear nearby, f has a concave kink, so the convex hull
  cannot have a vertex there. Other vertices are breakpoints of C_N or C_Q (in L_n), the endpoint 0, or w' = 1
  (where P enters). ✔
- **Gap G4:** a crossing that coincides with a breakpoint of C_N or C_Q is covered because that point is already
  in L_n. The text says "both branches are linear" without stating that the other case is already in L_n. Add
  half a sentence.

## Steps (v)–(vi) — correct

- (vi): L_n ⊂ b^{−n}Z by induction, and for q = 1/2 every k/2^n arises as (i + j)/2^n with i, j ≤ 2^{n−1}.
  For k ≤ 2^{n−1}, take i = 0 and j = k; for k > 2^{n−1}, take j = 2^{n−1} and i = k − 2^{n−1}. ✔

## Numerical corroboration (not proof)

- R01 (this extension, fresh seed): 152 cell-modes agree with the exact strategy-tree reference to 1.5e-14, with
  U − L ≤ 8.9e-16. Five cells have a positive restriction price, so the cap binds in some of them.
- Paper's earlier checks (development evidence, Appendix "Numerical checks"): no breakpoint off L_n in 23,560
  value rows for q in {1/3, 2/5, 1/2, 3/5, 2/3, 3/4}.

## Actions

1. Close G1–G4 in the branch paper's appendix (four short edits; no change to the statement).
2. O2 follow-up: find a minimal cell where a vertex of the adaptive row sits at a diagonal crossing w' = v that is
   not a breakpoint of F. That would show the cap step creates breakpoints in practice (feeds WP2).
