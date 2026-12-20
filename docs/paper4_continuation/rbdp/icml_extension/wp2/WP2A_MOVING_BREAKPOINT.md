# WP2A: moving breakpoints under the same law (tasks 2.1–2.5, 2.8), 2026-12-20

## 2.1 Existing counterexample (kept)

`prop:needed` (H1) in the paper: a one-query programme with risk under the model's own law has G(w) = g1 min(w, p),
with its breakpoint at w = p = P(Y = 1 | β). It is abstract, because the savings g1 and g0 are given rather than
derived from an HMM.

## 2.2 A fully specified HMM (exact rationals)

Two states, 0 (incumbent better) and 1 (challenger better). Running the incumbent costs 1{s = 1} per round and
running the challenger costs 1{s = 0}. t01 = t10 = 1/5; P(Y = 1 | s) = 1/5 or 4/5; T = 2, B = 1, d = 1, c = k = 0.
Promotion is permanent. Script `icml_extension/wp2_moving_breakpoint.py`; output `wp2/moving_breakpoint.json`.

For β1 in (1/5, 1/2):
- after a win the propagated belief exceeds 1/2, so promoting at t = 2 saves m1 = 2β_{(1)} − 1 > 0 per unit of
  promotion probability;
- after a loss it does not (m0 = 0);
- without a label the belief stays below 1/2, so waiting gains nothing.

Under the same-law constraint (1 − p)w0 + p w1 ≤ w, the query branch fills w1 at rate m1 per unit of budget until
w1 = 1, at w = p, and is flat afterwards. So W(1, β1, 1, ·) has hull vertices {0, p, 1} with p = 1/5 + 3β1/5.

## 2.3 Uncountably many breakpoint locations

As β1 ranges over (1/5, 1/2), p = 1/5 + 3β1/5 ranges over the whole interval (8/25, 1/2). Checked exactly on 300
rationals in the interval: in 300 of 300 the same-law hull's middle vertex is exactly p(β1). Below β1 = 1/5 the
query has no value and the hull is {0, 1}, which is also kept.

## 2.4 No universal finite risk grid is exact for the same-law formulation

A finite grid S in w is exact for an instance only if it contains every hull vertex. Here the vertex set
{p(β1) : β1 ∈ (1/5, 1/2)} is an interval. For any finite S, every β1 with p(β1) not in S gives a value whose
restriction to S is strictly above W at w = p(β1): the restricted hull interpolates linearly across a convex
kink. A grid chosen per belief exists, but no grid fixed in advance of the belief is exact.

## 2.5 Contrast with `thm:lattice`

The same instance under the adaptive null (q = 1/2) has hull vertices in D_1 = {0, 1/2, 1} for all 9 sampled β1 and
all 300 dense β1. The split weights (1/2, 1/2) come from the null, so the breakpoint stays at w = 1/2 while p(β1)
moves. This is the separation in its smallest form: one belief-dependent weight is enough to move the breakpoint.

## 2.8 Randomisation and convexification

The computed W is already the lower convex hull, which is what private randomisation attains (`thm:reduction`(d)).
The vertex at p is a convex kink (slope −m1 then 0), so the hull keeps it. Randomising cannot remove it.

Status: 2.1–2.5 and 2.8 done for (H1) in exact arithmetic (self-derived). WP2B (2.6, 2.7, 2.9, 2.10) is open.
