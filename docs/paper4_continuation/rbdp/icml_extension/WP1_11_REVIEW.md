# WP1.11: adversarial review as a constrained-POMDP specialist (2026-12-20)

Written from the stance of a reviewer who knows Chow & Pavone, Boutilier & Lu, Kim et al., RAO*, Ho et al. and
robust MDPs, reading the branch paper after WP1.10. Each objection gets a severity, the evidence that answers it,
and an action. Severity: **major** (could sink the novelty claim), **moderate** (needs a sentence or a result),
**minor**.

## O1 (major). "The reduction is Chow & Pavone's threshold-state DP with a particular risk measure."

Answer: largely conceded in the paper now (WP1.10 credits it). The adaptive-null split is a one-step coherent risk
measure with envelope {Bernoulli(p): p ≤ q}. What their Theorem IV.1 does not handle: partial observability with
a belief state, a query budget, private randomisation and convexification (their policies are deterministic), and
the one-round delay information structure.
Action: in `app:proofs`, add one sentence placing `thm:reduction` as an extension of their recursion to this
information structure (WP3.2). Do not present the reduction as a contribution in its own right; the contribution
list already leads with the lattice.

## O2 (major). "The lattice is trivial: with fixed rational weights, Boutilier & Lu's levels are obviously rational
combinations."

Answer: conceded for the i.i.d. programme (WP1_VERDICT 1.5; now stated in `app:related`). Not for the adaptive
programme: the cap w0 ≤ w' introduces candidate breakpoints where it starts or stops binding, and `thm:lattice`
shows those crossings lie in L_{n−1}. That step needs the staircase/diagonal argument in `app:lattice`.
Action: make the adaptive-cap step visibly the heart of the proof sketch in §4 (one sentence), and give the explicit
cardinality |L_n| (for q = 1/2, 2^n + 1; for q = a/b, a bound in terms of b and n) as a stated corollary (WP7
or WP3.5). A smallest example where the adaptive optimum has a breakpoint in L_n but not in L_{n−1} would show the
cap matters (feeds WP2).

## O3 (moderate). "Instance-free breakpoints are a property of the constraint model you chose, not a planning
insight. Any constraint whose split weights are constants gives this."

Answer: correct as a mechanism, and that is the claim: in hypothesis-testing constraints the weights are the null's,
so they are constants even when the planning model is a POMDP. Planners in the matrix all use model weights
(RAO* Eq. 12; Kim; Isom; Ho Eq. 13). The value is that statistical validity constraints have this structure.
Action: WP2 (moving-breakpoint proposition) turns this into a formal separation: same-law ⇒ breakpoints move with
the belief; null-fixed ⇒ finite set. Cite RAO* Eq. 12 as the same-law instance.

## O4 (moderate). "Exact risk discretisation is not new practically; uniform grids with enough points are
accurate."

Answer: the paper's grid study (`app:grid`) shows uniform grids of size M = round(K/α) are worse than RB-DP in up to
7 of 40 cells, by up to 19% of the value of information, and that only grids aligned with the lattice are exact.
Action: WP4 must test this at matched certified accuracy, including adaptively refined grids. Until then the
computational claim stays at the 0.4 s vs 3,600 s example plus the grid study.

## O5 (moderate). "The comparators are weak or tuned to lose."

Answer: they receive RB-DP's model, labels, budget, query schedules, exact adaptive-risk recalibration and
post-promotion controller, and are selected by fitted cost (a selection that favours them).
Action: WP6 comparator hierarchy G1–G7 and matched evidence requirements (6.15–6.18).

## O6 (moderate). "Separate laws is not new (Fauss et al.)."

Answer: conceded; removed as a distinguishing feature in WP1.10.

## O7 (minor). "The certificate is the standard upper-probability duality."

Answer: conceded; cited (Shafer & Vovk; Ramdas et al.) at `prop:supermart` in WP1.10. The use (optimising over
strategies with the certificate attached) stays.

## O8 (minor). "Delay one only; d = 2 is an upper bound."

Answer: stated in Limitations; `app:delay2` gives the d = 2 solver.

## Net assessment

After WP1.10 the paper no longer overclaims the reduction, the law separation or the certificate. The surviving
novelty is the adaptive-cap lattice and its consequences (instance-free exact grid, certified bounds), the
two-price decomposition and the empirical findings. The two actions that most reduce risk at review are the
cardinality corollary plus a minimal adaptive-cap example (O2) and the WP2 separation proposition (O3).
