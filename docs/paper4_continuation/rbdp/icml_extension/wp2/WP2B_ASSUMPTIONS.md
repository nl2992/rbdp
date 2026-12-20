# WP2B: the four structural assumptions (tasks 2.6–2.10), 2026-12-20

Script `icml_extension/wp2b_assumptions.py`; output `wp2/assumptions.json`. G(w) is the largest saving of a
one-query programme with one label left. It is computed exactly as a rational LP by vertex enumeration, and its kinks
are read from exact slopes on w = k/240. H1 is in WP2A_MOVING_BREAKPOINT.md.

## 2.6 Exact reproduction

| Assumption broken | Programme (from `prop:needed`) | Kink found | Slopes | Claimed |
|---|---|---|---|---|
| H2 robust objective | max min{w1, 3w0}, w0 ≤ w, (w0+w1)/2 ≤ w | w = 2/3 | 3/2 → 0 | yes |
| H3 three outcomes | savings w0 + w1/10 + w2 under μ = (1/2,1/4,1/4), ν = (1/4,0,3/4) | w = 5/8 | 12/5 → 8/5 | yes |
| H4 non-unit charge κ | savings w0/2 + w1, κw0 ≤ w, κ(w0+w1)/2 ≤ w | w = κ/2 (κ = 3/5, 7/10, 4/5, 9/10) | e.g. 10/3 → 5/3 at κ = 3/5 | yes |

Each programme has exactly one kink in (0, 1) outside D_1 = {0, 1/2, 1}; for H4 the second kink sits at w = κ.

## 2.7 Only the intended assumption is broken

Restoring the assumption in the same programme moves every kink back into D_1:
- H2 with a single law: one kink at 1/2, slopes 2 → 0.
- H4 with κ = 1: one kink at 1/2, slopes 2 → 1.

H3 is restored by merging outcomes, which changes the programme's shape, so the check there is the construction
itself. The null weights are fixed and the cost is linear with unit charges, so H1, H2 and H4 hold.

## 2.8 Randomisation and convexification

G is the value of an LP in which the split already ranges over a convex set, so G is concave and equals its own
randomised value. A kink with falling slope in the saving is a convex kink in the cost and survives the hull. This
completes 2.8 for H2–H4; H1 was done in WP2A.

## 2.9 Smallest counterexamples

With no query left the value is linear in w on [0, 1], so a breakpoint needs at least one query. All four programmes
use one query and one label. Each adds the minimum extra structure its assumption allows:
- H2: two laws.
- H3: three outcomes.
- H4: one scalar κ.
- H1: one belief-dependent weight (WP2A: T = 2, B = 1).

## 2.10 "Outside our lattice" versus "no instance-independent finite representation"

- **No finite representation fixed in advance (continuum of breakpoints):** H1, and H4 when κ depends on the belief.
  The kink sits at p(β) or κ(β)/2 and sweeps an interval as the belief varies.
- **Outside L, but finite for each instance:** H2. The kink at 2/3 is set by the objective's coefficients (the
  ratio 3), so it moves with the costs, not with the belief. Every instance has finitely many breakpoints, but no
  set fixed by the null alone contains them.
- **Outside L, fixed by the null:** H3. The kink at 5/8 is where two null constraints meet, so it is determined by
  μ and ν. A finer null-determined finite set may still be exact for multi-outcome nulls. This is open and would
  extend `thm:lattice` rather than refute it.

Status: 2.6, 2.7 (H2, H4 by restoration; H3 by construction) and the H2–H4 half of 2.8 are exact computations. The
2.9 and 2.10 arguments are self-derived and pending the 3.15 review.
