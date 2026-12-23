# ICML structural extension: tracker

Branch `research/icml-structural-extension`, cut from `main` at `3fd10d2`, tag `ref-v1-8page` (the frozen
reference). Companion files in `docs/paper4_continuation/rbdp/icml_extension/`: `CLAIMS.md` (claim–evidence
registry), `DEV_EVIDENCE.md` (what counts as development evidence), `registrations/` (grids frozen before they run).

Status: `[ ]` open, `[~]` in progress, `[x]` done (evidence linked), `[!]` blocked or failed (finding recorded),
`[U]` needs the user. A task is `[x]` only when its output file exists and is linked here. A claim is "verified"
only when its WP3 check passes; nothing is marked verified on the strength of an earlier audit alone.

Rules for every task: no push without the user's OK; no Claude attribution; one local commit per finished task or
coherent group; fresh grids are registered in `registrations/` before they run; unfavourable and failed results are
kept and reported; the 8-page fallback (`paper/fallback_8page/main.pdf`, tag `ref-v1-8page`) is never edited.
Phase 15 (Colab plans A and C) runs alongside and is reported on `main`.

Priority order (user's recommendation): WP0 → WP1, WP3, WP6 (P0) → WP2 → WP4, WP5 → WP7 → WP8 → WP9.

## Estimands (use everywhere)

- Γ = V_A − V_I (price of adaptive safety)
- Δ_G = V_G − V_A (price of restricting to gate class G)
- ρ_G = (V_G − V_A) / (C_0 − V_A) (share of RB-DP's achievable value of information lost to the restriction)
- Always say whether V_G is the optimum of a class (provably optimal restricted policy) or the best comparator found
  by numerical search (an upper bound on the class optimum).
- A separation is certified only when L_G − U_A > 0. Zero-compatible and unresolved cells are reported too.

## WP0. Freeze and infrastructure (P0)

- [x] 0.1 Freeze reference: tag `ref-v1-8page` at `3fd10d2`.
- [x] 0.2 Branch `research/icml-structural-extension`.
- [x] 0.3 This tracker.
- [x] 0.4 Claim–evidence registry: `icml_extension/CLAIMS.md`.
- [x] 0.5 Development-evidence designation: `icml_extension/DEV_EVIDENCE.md`.
- [x] 0.6 Registration protocol: `icml_extension/registrations/README.md`.
- [x] 0.7 Fallback: `paper/fallback_8page/main.pdf` and tag `ref-v1-8page`.

## WP1. Novelty audit against constrained-POMDP work (P0)

1A literature audit (full formulations and theorem proofs, not abstracts):
- [x] 1.1 Families (all 1A families read except Iyengar/Nilim, inherited at citation level): budgeted MDPs (Boutilier & Lu; Carrara et al.); constrained POMDPs (Isom et al.; Kim et al.);
  recursively constrained POMDPs (Ho et al.); chance-constrained planning (Santana et al.; Ono et al.); robust DP
  (Iyengar; Nilim & El Ghaoui); robust constrained MDPs (Kitamura et al.; Ganguly et al.); minimax sequential testing
  (Fauss et al.); active sequential testing (Naghshvar & Javidi; Nitinawarat et al.); one-sided POSGs.
- [x] 1.2 Wider search (`icml_extension/WP1_VERDICT.md`): multi-environment MDPs, multi-objective reachability, robust chance constraints, parametric
  LP, partially observable stochastic games.
- [x] 1.3 (backward done; forward sweep WP1_3_FORWARD.md: 114 post-2020 citers of the five papers, no exact threshold representation; 3 uncited Markov sequential-testing papers flagged for the user) Forward and backward citation search from the five closest papers.
- [x] 1.4 (none found; WP1_VERDICT.md) Does any work give a breakpoint set independent of the planning model and horizon?
- [x] 1.5 (partly for the i.i.d. programme via Boutilier & Lu's construction with fixed weights; not for the adaptive cap; WP1_VERDICT.md) Does an existing theorem imply our lattice as a special case?
- [x] 1.6 Work with distinct laws (found: Fauss et al. 2020, Eq. 2.17 — objective and constraints over different rectangular sets; NOVELTY_MATRIX) for objective and constraint.
- [x] 1.7 (answer: largely yes, an instance of the game-theoretic upper-probability / robust Snell-envelope duality; see `icml_extension/WP1_7_SNELL.md`) Is the minimal-supermartingale result a direct consequence of a Snell-envelope or game-theoretic
  probability theorem?
1B theorem-level comparison matrix (output `icml_extension/NOVELTY_MATRIX.md`):
- [x] 1.8 One column per close prior work (`icml_extension/NOVELTY_MATRIX.md`: 14 papers checked at theorem level; see summary at the top of NOVELTY_MATRIX) over the fields: objective law; constraint law; constraint quantity;
  information acquisition; constraint-state update; value convex in risk budget; breakpoints known in advance;
  dependence of risk grid on belief; certified bounds; link to anytime-valid testing.
- [x] 1.9 Equation and theorem numbers for every cell.
- [x] 1.10 (branch paper: intro 'Formally' paragraph, `prop:supermart` remark, `app:related`, `tab:novelty`) Rewrite the novelty statement: inherited machinery vs our contribution.
- [x] 1.11 (`icml_extension/WP1_11_REVIEW.md`; actions feed WP2, WP3.2, WP3.5, WP4, WP6) Adversarial review as a constrained-POMDP specialist.
Decision rule: no equivalent lattice → keep as principal novelty; implied by a general result → find a stronger
property (cardinality bound, explicit representation, faster algorithm); large overlap → lead with the statistical
decision and evidence-restriction results. Gate: we can say exactly why the closest theorem does not give our result.

## WP2. Structural separation from conventional planning (P0)

2A moving-breakpoint counterexample (output `icml_extension/wp2/`):
- [x] 2.1 Keep the existing exact rational counterexample.
- [x] 2.2 Fully specified two-state HMM realising G(w) = g1·min(w, p) inside the promotion problem.
- [~] 2.3 Prove an interval of beliefs gives uncountably many breakpoint locations.
- [~] 2.4 Explain why no universal finite risk grid is exact for the same-law formulation.
- [x] 2.5 Contrast directly with Theorem `thm:lattice`. (2.1-2.5, 2.8: icml_extension/wp2/WP2A_MOVING_BREAKPOINT.md)
2B the four structural assumptions (belief-dependent null weights; robust objective; multiple outcomes; non-binary
terminal risk charges):
- [x] 2.6 Reproduce all four in exact rational arithmetic. (wp2/WP2B_ASSUMPTIONS.md)
- [x] 2.7 Each violates only the intended assumption. (H2, H4 by restoration; H3 by construction)
- [x] 2.8 The bad breakpoint survives randomisation and convexification. (H1 in WP2A; H2-H4 LP concavity)
- [~] 2.9 Smallest counterexample per assumption. (self-derived)
- [~] 2.10 Separate "outside our lattice" from "no instance-independent finite representation exists".
Target: a structural separation proposition (same-law breakpoints move with the belief; ours lie in a finite set
fixed by the null and the remaining labels).

## WP3. Independent theoretical verification (P0)

Build on `PROOF_REVIEW.md`; do not repeat it. Output `icml_extension/wp3/`.
- [~] 3.1 (self-audit WP3_1_2_REDUCTION_AUDIT.md: holds; review 3.15 outstanding) Adaptive-null risk recursion under rectangularity
- [~] 3.2 (self-audit: holds; G5 monotonicity of m and G6 closed hull added to app:proofs; Chow & Pavone credit added) State sufficiency and behavioural-strategy equivalence
- [~] 3.3 (self-audit WP3_3_CONVEX_AUDIT.md: holds; no text change) Convexification with private randomisation
- [~] 3.4 (self-audit `icml_extension/WP3_4_LATTICE_AUDIT.md`: no gap breaking the theorem; 4 presentation gaps closed in the branch appendix; independent review 3.15 outstanding) Dyadic lattice theorem
- [~] 3.5 (R02: 60 fresh cells, 8 caps incl. 1/4, 3/7, 4/7, 5/6, all pass; proof step (vi) audited in WP3_4; review 3.15 outstanding) Rational binary caps
- [~] 3.6 (self-audit WP3_6_8_BOUNDS_AUDIT.md: holds) Off-grid risk-budget interpolation
- [~] 3.7 (self-audit: holds) Belief-interpolation lower bound
- [~] 3.8 (self-audit: holds; float tolerance stated in app proof) Extracted-policy upper bound and exact risk evaluation
- [~] 3.9 (self-audit WP3_9_SUPERMART_AUDIT.md: holds; timing of M_t at promotion clarified in statement) Minimal certifying supermartingale proposition
- [~] 3.10 (self-audit WP3_10_EVIDENCE_AUDIT.md: holds; R03 170/170 fresh cells pass; review 3.15 outstanding) Evidence-automaton lattice extension
- [x] 3.11 (WP3_11_COMPLEXITY_AUDIT.md; DP bound checked against code; evaluation bound added to app proof of cor:sandwich) Complexity bounds
- [~] 3.12 General-budget evidence separation theorems (WP6) (umbrella item: status follows WP6. Finite-horizon bound and T* done (6.5–6.8 [x]); derivation and hierarchy self-checked (6.1–6.4, 6.9–6.14 [~], need 3.15 review); persistence 6.17/6.18 done by R05)
- [x] 3.13 (R01: beliefs 0/1, deterministic transitions, ties, alpha=1/64 pass; fully revealing labels pass in R02, 20 cells, though none had a positive restriction price; R22: B=0, label exhaustion, blind randomisation up to α=3/4, off-grid α all pass (38/38); alternatives inside the null refused by both codes' validation (out of domain); impossible automaton admission states: 147 R03 cells with unreachable admission pairs + 9 with none, all pass DP = LP) Adversarial cases: beliefs 0 and 1; zero-probability branches; (near-)deterministic transitions; tied
  continuation values; off-grid α; rational caps with nontrivial denominators; B = 0, 1, label exhaustion; alternatives
  incompatible with the null; randomising before any evidence; automata with impossible admission states.
- [x] 3.14 (R01: 76/80 fresh cells pass, max deviation 1.5e-14, 4 reference refusals kept as failures; q≠1/2 gated by R02 against the sequence-form LP: 60 cells, 8 caps, max |V_DP − V_LP| 8.9e-16; evidence automaton gated by R03 against the strategy-tree LP: 170 cells, q ∈ {1/3, 2/5, 1/2, 3/5, 3/4}, max 1.3e-15) Numerical gates on small rational instances: full strategy-tree LP with L_RB ≤ V*_LP ≤ U_RB; exact
  agreement for exact-rational code; tolerance 1e-10 otherwise; zero unexplained violations of the label budget,
  the risk cap, the sandwich and the lattice breakpoint property.
- [x] 3.15 Independent human proof review (FINALISATION_CHECKLIST 1.5). Author reported the human proof check done, 2026-12-21; findings not recorded here. The items above still carry "review 3.15 outstanding" in their text; flip them when the author says which results were covered.

## WP4. Computational significance (P1)

Solvers: sequence-form LP; dense RB-DP; sparse RB-DP; uniform-grid risk DP; adaptively refined risk grid; generic
parametric risk-split LP. Reuse `risk_budget_dp.py`, `risk_budget_dp_fast.py`, `risk_budget_dp_sparse.py`,
`evidence_gap_v2/exact_lp.py`. Register the grid first. Common timeout and memory cap fixed in the registration.
- [x] 4.1 Panel 1, correctness: T ≤ 16, B ≤ 4. (R06: 96/96 pass for dense and sparse vs LP; grids match value, gap up to 0.80)
- [x] 4.2 Panel 2, matched accuracy: T ≤ 128, B ≤ 8. (R07: sparse certifies <=1e-3 in 30/32 non-trivial cells, median 0.97 s; refine-to-K=64 reaches it in 0/32, median gap 0.084 after 64 s; grids-win false)
- [x] 4.3 Panel 3, envelope: selected T ≤ 256, B ≤ 16. (R16: 13/16 ok; envelope B≤12 at T≤256 (persistent), B=16 at T=128 (anti-persistent); 2 timeouts + 1 memory failure at B=16 kept)
- [x] 4.4–4.11 (Panels 1–3 report wall time, peak RSS, U − L, risk − α, relative VOI loss, time to U − L ≤ 1e-3, timeouts and memory failures; R21 adds retained breakpoints and state counts) Metrics: wall time, peak RSS, retained breakpoints, states, U − L, risk-cap deviation, relative VOI
  loss vs reference, time/memory to accuracy targets, timeouts and memory failures (kept).
Axes: T ∈ {4,…,256}; B ∈ {1,2,3,4,6,8,12,16}; α ∈ {0.01,0.05,0.1,0.2}; K ∈ {2,3,4}; persistent / independent /
anti-persistent; G ∈ {51,101,201,401}; risk resolution coarse / matched-states / matched-accuracy.
Decision rule: much faster → headline; similar speed, stronger certificates → lead with certificates; similar →
appendix; grids win → no computational-dominance claim.

## WP5. Mechanism map of the two prices (P1)

Extend `phase13/two_price.py`. Axes: dependence, emission separation, B, T, α, c, k (single-factor sweeps first).
- [x] 5.1 RB-DP vs exact i.i.d.-optimal (R08)  - [x] 5.2 vs P5r (R17: repair premium Π_R > Γ in 16/16 anti-persistent cells, Π_R/VOI 0.18–0.67; 0 on persistent/independent)  - [x] 5.3 evidence-bar optima (R19: BAR1 0.08–0.38 of VOI on anti-persistent cells, 0 on persistent; M1 free everywhere)  - [x] 5.4 stake-1 optima (R19: S1 ≥ BAR1 always, 0.05–0.38 of VOI on anti-persistent cells)
- [x] 5.5 contemporary gates (R08, min over 42 calibrated variants)  - [x] 5.6 adaptive betting schedules (WP5_6_BETTING.md, R08 family level: all families exact on 14/18 cells; at η=9/10 WSR/CR 0.051 vs HZ 0.192 of VOI)  - [x] 5.7 matched evidence requirements (R05: W1 imposed on RB-DP and all comparators; see R05 outcome)
- [x] 5.8 identical post-promotion controller (WP5_8_POST_CONTROLLER.md: shared iidlib.Post = RB-DP's own _build_post/_promote_exact; latent get_post cache-key bug (c, k omitted) fixed, no committed result affected)
- [x] 5.9 Γ vs dependence (R08)  - [x] 5.10 Δ_G vs B and T (R08: 0 at B=1..6, T=16..64 on base chain)  - [x] 5.11–5.14 regime classes (R08: 3 of 4 reached; 'both large' not reached) (both vanish; safety only; (R09b: 'both large' reached at η=9/10, B=6, T=64 and 128; all four classes now reached)
  restriction > safety; both large)  - [x] 5.15 stability under c > 0, k > 0 (R08). Certification rule as above.

## WP6. Price-of-restriction theorem (P0, main mathematical effort)

Source: `drafts/app_evidence_v2.tex`, `evidence_gap_v2/`, `EVIDENCE_SEPARATION_V2.md`.
6A validate:
- [~] 6.1 Independent derivation (WP6_1_DERIVATION.md: no error; open point is 6.3)  - [~] 6.2 posterior contraction and LR bounds (re-derived)  - [~] 6.3 (finite-L conditional lemma replaces the limit law; checked on 3.55M points; WP6_1_DERIVATION.md) finite-horizon construction
  and order of limits  - [~] 6.4 randomised policies in the comparator class (proofs average over the private seed or use concavity over mixtures; R04 LP covers mixtures)  - [x] 6.5 restricted-gate upper bound (R04: 332 checks vs strategy-tree LP, 0 violations, 13 tight)
  via an independent optimiser  - [x] 6.6 asymptotic gap vs exact finite-horizon values (249 sweep cells; bound/gap median 1.000)  - [x] 6.7 explicit
  finite-horizon lower bound (alpha[Bv1(1-r^L)^2 - A1], T >= BL+1)  - [x] 6.8 minimum operationally meaningful horizon (T* table).
6B comparator hierarchy G1 batch; G2 stake-1; G3 fixed fraction; G4 mixtures; G5 adaptive predictable betting with
first-crossing promotion; G6 optimal queries under a prescribed evidence rule; G7 RB-DP:
- [~] 6.9 definitions  - [~] 6.10 inclusions  - [~] 6.11 optimisers for G3–G6  - [~] 6.12 which give a provable gap
- [~] 6.13 broadest class with a nonvanishing asymptotic gap  - [~] 6.14 counterexamples to overgeneralisation. (all in icml_extension/WP6B_HIERARCHY.md; review pending)
Constraint: Proposition `prop:supermart` means no universal gap against all e-process decisions; separations are
against named architectures only.
6C evidence-free promotion:
- [x] 6.15 reproduce E1, W1, M2, LW (summarize.py byte-identical; 28/28 tab:evrules cells match)  - [x] 6.16 ≥1 observed label for both (B ≤ 6: RB-DP mean below every comparator. B = 8, R23: below SMT and mSPRT at both α, above CR at both, WSR/best mixed; HZ not run; all 63 task rows run, R23 amendment 3)  - [x] 6.17 ≥1 observed win for both (R05: B=6, T∈{64,128}, both α; RB-DP mean below every comparator in 24/24, 15/24 intervals exclude 0; P5r and B=8 not run)
- [x] 6.18 does the theoretical gap persist (R05: yes under W1 on both sides; grows with T)  - [~] 6.19 early promotion vs later acquisition decomposition (WP6C_DECOMPOSITION.md; dev evidence)
- [x] 6.20 c > 0, k > 0 (R18 fresh 120 cells: sym M1 gap never positive, certified 0 in 29/36; evidence-free ⇒ M1 gap > 0 in all)  - [x] 6.21 asymmetric chains (R18: BAR1 free in 65/97; early share 0.55–0.73, pooled 0.65, below the registered 0.7: prediction P3 failed).
Target: Δ_G(B,T) ≥ f(B,T,r,g,α,c,k) > 0 on a stated region; ideally liminf_B Δ_G / VOI_A > 0 for a practical class.

## WP7. Generalising the lattice (P2)

- [~] 7.1–7.5 (R10: one-step lemma exact on 360 instances, 10,540 points, 0 mismatches, 0 off-lattice; multi-step K-outcome programme not run) Fixed categorical null (K outcomes, rational p): infimal-convolution argument, candidate set,
  denominator dependence, exact query update, LP check for K = 3, 4, 5.
- [~] 7.6–7.13 (R11: one-step candidate set C(S,N) contains all 147 kinks in 60 instances + H3 + q-cap; first run had a kink-pinning bug, kept and amended; multi-step closure checked by R12: 2,000 trials, 0 off-set; growth R13: |C_n| ~ D^n, D = 8 (H3), 12 (3-vertex); cap q=1/2 reproduces 2^n+1) Rational polytope nulls (candidate direction only): parametric polyhedral representation, vertex
  characterisation, independence from alternative and horizon, recursion, denominator bounds, algorithm vs existence;
  prove exact representation and lossless discretisation separately.
- [~] 7.14–7.19 (R14: |C_2| grows with M and K, tail driven by vertex-system denominators, max 183 / den 256; fallback = existing sandwich) Tractability: compact classes, growth in K, M, B, hard examples, certified fallback.
Panel: K ∈ {2,3,4,5}, M ∈ {1,2,4,8}, B ≤ 4, denominators {2,3,4,8,16}, 2–3 regimes; exact rationals vs enumeration.

## WP8. External validity (P1, conditional)

- [x] 8.1 dependence from fit-period data only (fitted lam)  - [x] 8.2 prospective prediction of restriction price (R15: registered rule FAILS, acc 0.57 vs base 0.81)
- [x] 8.3 validate without selecting on realised RB-DP performance  - [x] 8.4 predicted vs observed by regime
- [x] 8.5 leave-one-source-family-out (fixed rule: per-family accuracy)  - [~] 8.6 fresh datasets if feasible (Phase 15 Colab runs are the fresh data; pending)  - [~] 8.7 (misspecified: existing app:misspec and tab:robust; no new run) stationary / changing /
  misspecified  - [x] 8.8 report no-advantage cases (80 misses listed)  - [x] 8.9 primary comparison unchanged.

## WP9. Manuscript rebuild (after results)

- [x] 9.1 Cost-gain figure out of the abstract (done on `main`, `3014f46`; 1.09% never appeared in the manuscript).
- [x] 9.2 Lead with exact risk representation and two prices (contributions reordered; abstract already did)  - [x] 9.3 moving-breakpoint counterexample in the body (WP2A instance)
- [x] 9.4 why constrained-planning results do not imply the lattice  - [ ] 9.5 validated separation theorem (held: the 6.7 bound is self-derived and unreviewed, 3.15)
- [x] 9.6 scalability figure (appendix, fig:scaling)  - [x] 9.7 regime map (appendix, fig:regimes)  - [x] 9.8 synthetic vs real distinguished (abstract, introduction, principal result, premium and advantage sentences, discussion, synthetic-chain captions; page 9 still starts with Impact Statement)
- [x] 9.9 regenerate every number from committed results (per-number check in wp9/REGENERATION_CHECK.md: every table, main-body and appendix-results prose, all data figures; findings 1, 2, 3, 5 applied 8f217ac; finding 4 optional, not applied)  - [x] 9.10 three reviewer audits (math, empirical, novelty; subagents, not external readers).
Title already changed to "The Two Prices of Sequential Safety: Exact Risk-Budget Planning under Adaptive Nulls".

## Log

- 2026-12-20: WP0 complete (tag, branch, tracker, registry, evidence designation, registration protocol, fallback).
- 2026-12-20: WP1 started. Boutilier & Lu (UAI 2016) read in full: PWLC in budget is theirs (Thm 4), useful budget levels are instance- and horizon-dependent (Sec. 3, Prop. 2). Ho et al. (UAI 2024) read: expected-cost recursive constraint, no budget-structure result. Recorded in NOVELTY_MATRIX.md.
- 2026-12-20: WP1 cont. Chow & Pavone Thm IV.1 / Eq. 7 is the closest precedent for the threshold-state reduction (the adaptive-null split is a one-step coherent risk measure with a model-free envelope); Fauss et al. Eq. 2.17 already separates objective and constraint laws. Consequence for 1.10: credit both; the lattice (model-free envelope ⇒ instance-free breakpoints) and the certificate carry the novelty. Horák et al. and Carrara et al.: no overlap with the lattice.
- 2026-12-20: WP1 cont. Ono et al. (Lagrangian, duality gap), Kitamura et al. (one worst-case set for both terms), Naghshvar & Javidi (single-law active testing) checked: none has a budget-structure result. RAO* PDF blocked to automated fetch.
- 2026-12-20: WP1.7 answered: `prop:supermart` (a)–(c) is the upper-probability/super-replication duality under a rectangular null; the paper should cite it and claim the use (optimising over strategies with the certificate attached), not the minimality.
- 2026-12-20: RAO* read (user-supplied PDF): execution-risk recursion Eq. 12 splits the bound with the model's observation probabilities; deterministic policies; no structure result. Use as the WP2 same-law reference.
- 2026-12-20: Ganguly et al. (NeurIPS 2025) and Nitinawarat et al. (TAC 2013) read from user-supplied PDFs: neither has a budget state or breakpoint result.
- 2026-12-20: Isom et al. and Kim et al. re-recorded with equation numbers. Isom's quickest-detection example is a false-alarm probability constraint under one law: the closest earlier first-action probability constraint. 1.1, 1.8, 1.9 done.
- 2026-12-20: WP1.4–1.5 verdict: no instance-free breakpoint result in prior work, but the i.i.d. half of the lattice is close to a corollary of Boutilier & Lu's level construction with fixed rational weights. Novelty centres on the adaptive cap and uniformity over beliefs/horizon. Phase 15: Plan C ~41/100 (file growing); Plan A file unchanged since 01:56 UTC (stalled).
- 2026-12-20: WP1.10 done on the branch's paper: intro now credits Chow & Pavone (threshold state), constrained POMDP planners, Boutilier & Lu (PWLC, instance levels), Fauss et al. (separate laws), and claims (a) null-fixed split weights giving an instance-free lattice with the adaptive cap, (b) the cap as the price of safety, (c) the certificate via the Shafer–Vovk duality. app:related notes the i.i.d. lattice follows from Boutilier & Lu's construction with fixed weights. Body still ends on p. 8.
- 2026-12-20: WP1.11 done: 8 specialist objections; two majors (reduction ≈ Chow & Pavone; i.i.d. lattice ≈ Boutilier & Lu) are conceded in the text; surviving novelty is the adaptive-cap lattice. Actions: cardinality corollary + minimal adaptive-cap example; WP2 separation proposition. WP1 remaining: 1.2/1.3 citation pass (3 queued papers).
- 2026-12-20: WP1.2 done (Chow et al. uniform grid, Chatterjee et al., Vulcan read; none has an exact risk representation). WP1 is complete except the residual forward-citation sweep. Moving to WP3.
- 2026-12-20: R01 registered (e1c4edb) then run: 76/80 fresh cells pass all four criteria (sandwich, tight sandwich, U−L ≤ 1e-6, risk ≤ α) in both modes; max |RB-DP − exact reference| 1.5e-14; 5 cells with positive restriction price. 4 failures: fully revealing labels, which the reference model refuses. Phase 15: Plan C ~43/100 (last write 08:26 UTC); Plan A stalled since 01:56 UTC.
- 2026-12-20: WP3.4 self-audit of app:lattice: steps (i)-(vi) hold; adaptive-cap step (iii) checked (m = max over p linear; cap never empties the feasible line; A is a finite union of intervals with endpoints in L_{n-1}). Closed G1-G4 in the appendix (full induction hypothesis, staircase continuity, A as union of intervals, crossing-at-breakpoint case). Phase 15 Plan C unchanged since 08:26 UTC.
- 2026-12-20: WP3.1-3.2 self-audit of lem:risk and thm:reduction: both hold. Added to app:proofs: monotonicity of m in the successor decomposition, closed hull for attainment, and the Chow & Pavone credit sentence (O1). Phase 15 Plan C ~44/100 (last write 08:46 UTC); Plan A stalled since 01:56 UTC.
- 2026-12-20: WP3.3 self-audit (hull attained by one fresh private coin; optimal via Kuhn; privacy necessary per the 5/8 example). R02 registered (2a455f4): caps q in {1/4,...,5/6} incl. four new values, plus fully revealing labels; running.
- 2026-12-20: R02 outcome: 80/80 pass. Rational caps (8 values, 4 new): DP = sequence-form LP to 8.9e-16, 0 off-lattice breakpoints in 4,474 rows, 14 cells with positive restriction price. Fully revealing labels (20 cells): pass, closing the R01 gap; no positive restriction price there.
- 2026-12-20: WP3.6-3.8 self-audit against the code: off-grid interpolation, belief-interpolation lower bound and extracted-policy upper bound hold; lattice mode uses N = d*2^B and reports L from the same DP (valid by cor:finite). Stated in the sandwich proof that risk is evaluated in double precision (max excess over alpha 3e-17 in R01) with a root-mixture repair.
- 2026-12-20: WP3.9 self-audit of prop:supermart (a)-(c) and the gate corollary: holds; statement now says M_t = 1 after (not from) the first promotion.
- 2026-12-20: R03 outcome: 170/170 fresh evidence-automaton cells pass (DP = LP to 1.3e-15; 0 off-lattice in 8,886 rows; rule binds in 54, cap in 37, both in 16; solver bracket and executed-policy checks pass on 30 cells). Registration miscounted 200; corrected in the outcome. Phase 15 Plan C ~46/100 (09:25 UTC); Plan A stalled.
- 2026-12-20: WP3.11: DP cost O(T B G N log N) confirmed against the code (argsort in the slope merge); added the exact-evaluation bound (B+1)(N+1) sum_t sum_k C(t-1,k) 2^k, polynomial in T for fixed B. WP3 remaining: 3.12 (with WP6), 3.14 residual, 3.15 user review.
- 2026-12-20: WP6.1-6.2: independent re-derivation of thm:evidence2/evidence3; all algebra symbolic-checked and inequalities checked on 20,000 random draws (0 violations). Open: 6.3 order of limits and a finite-L bound for the betting gate.
- 2026-12-20: WP6.3: conditional win-probability lemma at finite L (needs r^L <= 1-r) gives E N <= log(2/alpha)/gamma_L with no independence or limit law; 0 violations on 3.55M points; first run without the condition had 15,609 violations (kept). Phase 15 Plan C ~48/100 (10:02 UTC).
- 2026-12-20: R04 outcome: draft thm:evidence2(1) gate bound holds in 332 checks against the independent strategy-tree LP (both the win and the new loss-allowed versions), 13 tight; 0 errors. 6.5 done; 6.4 audited.
- 2026-12-20: WP6.6-6.8: explicit finite-T bound Delta_1(T) >= alpha[Bv1(1-r^L)^2 - A1] (T >= BL+1, under E.8); on 249 certified sweep cells it is positive everywhere and equal to the exact gap at the median; one cell exceeds the bracket's lower end by 7.2e-9 but lies inside the bracket (kept). T* = 5-33 rounds for B <= 8, r <= 0.4, g = 0.5. Phase 15 Plan C ~49/100 (10:20 UTC).
- 2026-12-20: WP6B (6.9-6.14) written: G1-G7 definitions, inclusion chain G3 ⊆ G4 ⊆ G5 ⊆ G6(BAR1) ⊆ G7 (G2 ⊆ conv G5, G1 ⊆ G6(BAR_B)), gap table by class, new proposition: a cap pi_bar < 1 on alternative promotion probability gives liminf share >= 1 - pi_bar; counterexamples incl. zero gap for model-based e-process gates (prop:supermart). Phase 15 Plan C ~50/100 (10:40 UTC).
- 2026-12-20: WP6.15 reproduced (byte-identical summary; 28/28 table cells). 6.16 status recorded. R05 registered (c1241fc) and started: W1 imposed on HZ/CR/WSR/SMT at T >= 64 (P5r under W1 is not produced by this pipeline: summarize.py computes P5r only for E1 and LW), B = 6 (500 tasks, 1 worker, ~3.4 GB free).
- 2026-12-20: WP6.19-6.21 on 192 stored adversarial cells: symmetric chains' evidence-bar price is entirely the latest-win part (M1 gap 0 in 97/97); boundary/asymmetric chains' is mostly early promotion (mean share 0.74-1.0); evidence-free promotion by RB-DP => certified positive M1 gap in 28/28; asymmetric BAR1 gap zero in 38/52. R05 running (~15/500 at 11:01 UTC).
- 2026-12-20: WP2A: explicit two-state HMM (T=2, B=1) where the same-law value's hull vertex is exactly p(beta1) = 1/5 + 3 beta1/5 for every beta1 in (1/5, 1/2) (300/300 exact checks), while the adaptive null on the same instance keeps vertices in D_1 (309/309). R05 at ~40/500.
- 2026-12-20: corrections: 2.3/2.4 to [~] (self-derived, pending 3.15 review); 2.8 to [~] (H1 only). R05 cost: 400 T-part tasks + 100 H-part tasks (not ~40) at ~131 s, ~7 h total; HZ at (128, 6, 0.1) may finish partial (LW@H left 39/100), to be reported as n of 100.
- 2026-12-20: WP2B: H2 (kink 2/3, 3/2->0), H3 (5/8, 12/5->8/5), H4 (kappa/2 for 4 kappas) reproduced exactly; restoring H2/H4 returns kinks to D_1. Classification: H1 and belief-dependent H4 have a continuum of breakpoints; H2 is finite per instance and set by the costs; H3 is fixed by the null (a finer null lattice is open). R05 at ~50/500.
- 2026-12-20: WP4.1: R06 registered (LP reference, dense, sparse, uniform grid K = 2/10/50; 96 cells) and started. First cells: dense/sparse U = L = LP to print precision; grid K = 2 has U - L = 0.034 at T = 4. R05 at ~75/500.
- 2026-12-20: WP4.1 done (R06 outcome): dense/sparse = LP in 96/96 cells with U - L <= 3.6e-15; uniform grids' policies also optimal (|U - LP| <= 4.4e-15) but certificates loose (mean U - L 0.136/0.034/0.0072 for K = 2/10/50). Sparse at T=16, B=4: 0.59 s, 53 MB; grid K=50: 30 s, 664 MB; LP: 58 s, 804 MB. Reading: certificates, not value, separate the methods at this size. R05 at ~90/500.
- 2026-12-20: WP4.2: R07 registered (48 cells; dense, sparse, grid K = 10/50, refine-until-U-L<=1e-3, LP at T = 16; caps 600 s, 2 GB). First start stopped after 15 rows because polled RSS missed short solves; amended to also use child ru_maxrss, old rows kept, restarted. R05 at ~110/500.
- 2026-12-20: WP5: R08 registered (ba334e2; 19 single-factor cells around eta=3/4, e=0.1, B=4, T=32) and started; ~30 s per cell. Panel 2 (R07) at 9/48 cells, 4 memory-cap rows so far (kept). R05 at ~135/500.
- 2026-12-20: WP5 R08 outcome: 18/19 cells (alpha=0.2 KeyError kept). Gamma: 0 on persistent/independent chains, 10-26% of VOI on anti-persistent ones, stable in c, k, alpha, B, T. Delta_G = 0 in 15/18 (calibrated opt-schedule gate matches RB-DP), positive only at eta = 0.1 (1.7%) and 0.9 (3.9%). Registered U-L <= 1e-9 met in 5/18 (max 1.7e-5, belief grid); ordering and risk hold in 18/18. Panel 2 at 21/48 cells. R05 ~160/500.
- 2026-12-20: WP5 R09 (restriction price at T 64-128, B 4-8, by schedule): all 10 cells hit the 2 GB cap (kept). R09b registered: same grid, 8 GB / 3 h, to start after R05 and R07 finish. Panel 2 at 27/48; R05 ~185/500.
- 2026-12-20: WP7.1-7.5: R10 (amended twice before results: basic-solution LP instead of full vertex enumeration; sumset lattice build). Fixed categorical null with denominator d: L_n = sum_y p_y L_{n-1} subset of d^-n Z; one-step lemma 0/10,540 mismatches. Panel 2 and R05 still running.
- 2026-12-20: WP7.6-7.8: R11. Under a rational polytope null the one-step breakpoints lie in a finite set fixed by the null vertices and the previous breakpoints (parametric-LP active sets). 147/147 kinks in C after fixing a pinning bug found in the first run (22 spurious adjacent-pair kinks; v1 kept). H3's 5/8 is in C_1, so H3 is outside the dyadic lattice but inside a null-determined finite set. Panel 2, R05 running.
- 2026-12-20: WP7.9: R12 closure: hull(min(f,g), promotion at 1) keeps breakpoints in any finite S (2,000 trials, 0 off-S; 611 crossing vertices of the min, all removed by the hull). With R11 this gives null-determined candidate sets over the whole programme for rational polytope nulls (proof self-derived). Panel 2 at 39/48; R05 at 238/500.
- 2026-12-20: WP7.10-7.13: R13 growth on 5 nulls, n <= 4: q=1/2 cap gives 2^n+1 (thm:lattice check); q=1/3 cap and uniform categorical fill 3^-n Z; H3 and a 3-vertex K=3 null have denominators 8^n and 4*12^(n-1), sizes 3,837 and 9,877 at n=4. Exact representation holds; size grows like D^B with D set by the null's vertex system.
- 2026-12-20: WP7.14-7.19: R14 on 72 random nulls (K 2-4, M 1-3): median |C_2| 5-36, max 183; one-vertex nulls stay at d^2+1; vertices drive the tail. WP7 now has exact one-step results (R10, R11), closure (R12), growth (R13, R14); all proofs self-derived, pending 3.15. Panel 2 at 42/48; R05 260/500.
- 2026-12-20: WP8: R15 prediction of the restriction price from fitted |lambda| >= 0.65 (rule from R08) fails on the 528 settings: acc 0.57 vs base 0.81, Spearman(|lambda|, share) = -0.11. On the panel the price sits at B >= 3 on moderately anti-persistent chains (lambda in [-0.55, -0.21]); 88/384 anti-persistent vs 14/144 persistent settings. Flag: intro phrase 'most of all under strong dependence' needs checking against this. Panel 2 at 45/48; R05 272/500.
- 2026-12-20: WP9.9 first attempt: a global match of the 180 main-body numbers against all committed result files matched 180/180, but random numbers of the same digit pattern match 89% of the time, so the audit certifies nothing. Kept (wp9_number_audit.py/json). Next: a per-number source map (number -> file -> key). WP8.6/8.7 bookkept. Panel 2 at 45/48; R05 285/500.
- 2026-12-20: WP9.9 per-number map, first finding: the intro claim 'exact sequence-form solver timed out at 3,600 s with T=16, B=3' (old exact-arithmetic game solver, not re-run) is undercut: the float strategy-tree LP solves that exact cell in 2.3 s, V* = 7.99940725806453 = RB-DP to 1e-14. Write-up icml_extension/wp9/TIMEOUT_CLAIM_CHECK.md; flagged for the user. Panel 2 at 47/48; R05 ~300/500.
- 2026-12-20: WP4.2 done (R07 outcome). Sparse 48/48 ok, max 22 s / 324 MB; dense 6 memory/timeout failures at B=8; LP memory at T=16, B>=6; refine never certifies 1e-3 on non-trivial cells; grid policies lose up to 0.22% VOI (K=10). Lattice U-L up to 3.8e-3 at T=128 from the belief grid (G=201). Scoring-script lookup fixed before reading results. R05 ~300/500; R09b can start when R05 ends.
- 2026-12-20: WP4.3: R16 registered and started (sparse, T 128/256, B 8/12/16, eta 0.1/0.75; G=401 at B=8; 3 GB / 1 h caps). First rows: T=256, B=8 in 7-42 s, <= 333 MB. R05 311/500.
- 2026-12-20: WP9.9 regeneration sweep: 7 of 8 cited summary scripts reproduce their committed outputs exactly (incl. RQ2 census 91/102, Γ<=0.013). make_kstate_table.py differs in one row of tab:kstate (K=3, η=9/10, B=3: T=64 cell 0.1615 missing; Γ 0.0515 should be 0.0430). Flagged, paper not edited. Write-up icml_extension/wp9/REGENERATION_CHECK.md. Markdown-only sources still to compare. Panel 3: B=12 at T=128 done (182 s, 1.36 GB).
- 2026-12-20: WP9.9 markdown-sourced tables recomputed from raw jsonl: tab:e3 36/36 cells match, tab:e4 8/8 rows match. Remaining: REAL_CHAINS replay rows, appendix tables. Panel 3 on B=16; R05 340/500.
- 2026-12-20: WP9.9: tab:replay 13/13 rows reproduce (means, paired differences, risk>α counts) from phase9/phase11 replay jsonl. Remaining: appendix tables, REAL_CHAINS prose numbers (main.tex 351/354). Plan C wrote 14:13 UTC.
- 2026-12-20: WP9.9: Section 7 panel numbers reproduce over 528 settings (268 cheaper/0 dearer; 40 of 44 broken up to 8α; medians 0.29/0.33/0.60, P8c 0.45; 32 anti/12 pers). Main-body tables and prose now checked except the domain split; appendix tables remain. R05 363/500; Panel 3 still on first B=16 solve.
- 2026-12-20: WP9.9: tab:envelope 7/7 rows match; uniform-grid appendix paragraph matches (counts, maxima, RB-DP gap); its medians are upper-middle values of 40 cells (averaged medians 2-6% lower). R05 375/500.
- 2026-12-20: WP9.9: tab:largeB 29/30 cells match; Γ(9/10, B=12) printed 1.328, data 1.32747 (should be 1.327). R05 387/500; Panel 3 first B=16 solve near its 1 h cap.
- 2026-12-20: WP9.9: appendix primary/pooled paragraph matches primary_stats.json on all 14 numbers. R05 397/500.
- 2026-12-20: WP9.9: appendix P5r-at-longer-horizons paragraph matches phase14/summary.md. Panel 3: B=16 at T=128 persistent timed out (3,600 s, 2.88 GB); B=16 at T=128 anti-persistent ok (370 s, 2.65 GB, U-L 2.7e-4). R05 401/500.
- 2026-12-20: WP9.9: tab:cluster 6/6 and tab:robust 9/9 match. Number check summary in wp9/REGENERATION_CHECK.md: four findings (timeout sentence, stale kstate row, 1.328->1.327, upper-median convention), everything else checked reproduces. 9.9 stays [~] until figures, the domain split and the Phase 13 tables are covered and the fixes are applied. R05 404/500.
- 2026-12-20: WP9.9: tab:sota64 8/8 rows match stage4_summary.json. Finding 5: the primary comparison's interval differs between tab:sota64 [-1.195,-0.098] and the appendix paragraph [-1.191,-0.066] (separate bootstrap runs; both exclude 0). R05 408/500.
- 2026-12-20: WP9.9: stream domain split 23/5/4/12 matches the panel chain ids. Only figure-embedded numbers remain unchecked. R05 414/500.
- 2026-12-20: WP9.9: six data figures regenerate pixel-identically. Number-check coverage complete; five findings await the user's decision. R05 414/500.
- 2026-12-20: WP5.2: R17 registered and started (P5r vs RB-DP on the 19 R08 cells, G=401). V_A reproduces R08. First anti-persistent cell (η=2/3): P5r loses 44% of VOI_A where Γ is 0.007. WP4.4–4.11 metrics are covered by Panels 1–3 (to be marked when Panel 3 ends).
- 2026-12-20: WP5.2 done (R17 outcome). P5r costs Γ + Π_R; Π_R/Γ 1.1–7.9 and Π_R/VOI_A 0.18–0.67 on all 16 anti-persistent cells; Π_R = Γ = 0 on persistent/independent chains; P5r risk ≤ α everywhere. R05 430/500.
- 2026-12-20: WP4.3 done (R16 outcome): sparse envelope under 1 h / 3 GB is B≤12 at T≤256 on both chains and B=16 at T=128 on the anti-persistent chain; B=16 persistent times out, B=16 T=256 anti-persistent hits memory. G=401 halves U-L on the persistent chain at T=128. 4.4–4.11 set to [~].
- 2026-12-20: WP6.20–6.21: R18 registered (f4e69a2) and running: fresh 240-cell grid (seeds 70000+), part A all-positive costs, part B asymmetric; four pre-stated predictions from the dev evidence. Runner RNG-patch recursion fixed before any result (5aa4664). R05 ~435/500.
- 2026-12-20: WP6.20–6.21 done (R18 outcome, 240 fresh cells, 0 assertion failures). P2 holds 23/23; P1 holds with 7 unresolved brackets; P4 holds pooled; P3 FAILS (asym early share 0.59/0.55 in part B, pooled 0.65 < 0.7). The dev estimate 0.74–1.0 is replaced by 0.55–0.73.
- 2026-12-20: WP5.3–5.4: R19 registered (1e8ca44) and running: BAR1–3, S1–3, M1 optima at G=401 on the 19 R08 cells, to be compared with Γ, Δ_G and Π_R. R05 438/500.
- 2026-12-20: WP5.3–5.4 done (R19). Evidence architectures: free on persistent/independent chains; BAR1 / S1 cost 0.05–0.38 of VOI on anti-persistent chains; M1 free in 19/19; ordering on the base anti-persistent cell Δ_G 0 < BAR1 = S1 0.095 < Γ 0.13 < S2 0.25 < Π_R 0.43. R05 ~440/500.
- 2026-12-20: WP5.8 done: every comparator prices promotion with RB-DP's own post-promotion routines. Found and fixed a latent cache-key bug in runner.get_post (c and k omitted); all callers used default c, k, so no result changes. R05 441/500.
- 2026-12-20: correction to the WP5.8 entry: the pytest suite was not run (pytest not installed); the get_post fix is verified by a direct check only.
- 2026-12-20: WP5.6 done from R08's stored family costs: betting rule irrelevant on 14 of 18 cells (all families reach RB-DP with the opt schedule); adaptive WSR bets beat HZ at η=9/10 (0.051 vs 0.192 of VOI) and η=0.25 (0 vs 0.035). Per-variant split (WSR-aG vs WSR-PE) not stored. R05 444/500.
- 2026-12-20: WP5.11–5.14: R20 registered (e8f4154) and running: 18-cell targeted search for 'both large' near η=9/10 (η 0.85/0.9/0.95, e 0.1/0.2, B 2–4). R05 448/500.
- 2026-12-20: WP5.11–5.14: R20 outcome: 18 cells near η=9/10, safety only 9, unclassified 9, both large 0 (max Δ_G share 0.040 < 0.05; Γ share 0.05–0.24). Not extended, as registered. Across R08+R20 (37 cells) Δ_G never exceeds 5.1% of VOI. R05 ~450/500.
- 2026-12-20: WP4.4–4.11: R21 registered (1e31ac3) and running: sparse structural counts (max_vertices, states) on the 48 R07 + 13 solved R16 cells, U/L must reproduce. R05 451/500.
- 2026-12-20: WP4.4–4.11: R21 outcome: 58/59 ok, U/L reproduce exactly; one memory failure at B=16 (kept). Retained breakpoints independent of T; persistent chain 5→950 (12%→2.3% of lattice, ~n_w^0.76), other chains 2–8. States ~linear in T. R05 ~458/500.
- 2026-12-20: 3.14 marked done: the 'q≠1/2 and evidence automaton not yet gated' note was stale. R02 (q-caps, LP reference) and R03 (evidence automaton, LP reference) already ran these gates and pass. R05 460/500.
- 2026-12-20: WP3.13: R22 outcome: 38/38 in-domain adversarial cells pass C1–C4 (max deviation 8.9e-16). 10 'alternative inside the null' cells refused by both the reference and RB-DP validation (kept as failures; outside the stated e0<1/2<e1 domain). Impossible automaton admission states remain untested. R05 ~464/500.
- 2026-12-20: WP3.13 done: R03's instances include unreachable admission pairs in 147/170 cells and an empty admission set in 9; all pass DP = LP (max 1.3e-15). Found by enumerating reachable (z, used) pairs from the seeds; no new solve. R05 466/500.
- 2026-12-20: WP1.3 done: forward sweep over 114 post-2020 citers of Boutilier & Lu, RAO*, Ho et al., Fauss et al., Chow & Pavone. No priority threat; 1.4/1.5 verdict unchanged. Three uncited related papers on sequential testing with Markov data / policy comparison flagged (2501.13187, 2602.17587, 2503.10966). R05 ~470/500.
- 2026-12-20: 3.12 set to [~] as an umbrella for WP6 (it was [ ] with no own task). All remaining open items are blocked: R05 (472/500) for 5.7/6.16–6.18, the 3.15 independent review for self-derived proofs, and user decisions for WP9.
- 2026-12-20: R05 done: 500/500 tasks, 6 'no full window'. W1 on both sides: RB-DP mean below every comparator in 24/24 comparisons, 15/24 intervals exclude zero, advantage grows with T. 6.17, 6.18, 5.7 [x]. Bootstrap uses one global RNG stream, so new cells shift later intervals: paper-source SUMMARY.md kept; first 1,339 stageB rows reproduce it byte-identically; R05 summary in SUMMARY_R05.md.
- 2026-12-20: R09b started after R05 (8 GB / 3 h cap per cell, output wp5_restriction_b.jsonl). About 4.2 GB was free at start, so cells that need more than that may swap and hit the time cap; such cells will be recorded as failures.
- 2026-12-20: R09b interim (3 cells): η=0.9, T=64, B=6 is 'both large': Γ share 0.28, Δ_G (best of all calibrated variants) share 0.057 ≥ 0.05. This is the first cell in that class; R20's grid (T=32, B≤4) missed it. 5.11–5.14 to be revisited when R09b finishes.
- 2026-12-20: user approved findings 1, 2, 3, 5; applied to main.tex and tables/kstate_rows.tex. Body still 8 pages (page 9 = Impact Statement). Finding 4 not applied. Correction to WP1.3: arXiv 2602.17587 is already cited (SMT, sethi2026asymptotically), so only two uncited papers are flagged.
- 2026-12-20: 9.9 closed: the per-number source map (REGENERATION_CHECK.md) replaces the uninformative global audit, and the approved fixes are in the paper. R09b 5 cells done.
- 2026-12-20: R09b done: 8/10 solved, 2 failures kept (B=8, T=128: one over the 8 GB cap, one empty-message error at 6.3 GB, likely an OS memory kill). Trend rule holds at η=9/10 for B≤6. Δ_G(opt)=Δ_G(all) everywhere; fixed schedules leave 8–35% of VOI at η=9/10. 'Both large' at η=9/10, B=6, T∈{64,128}: all four classes reached. Memory freed; 6.16 at B=8 can be registered next.
- 2026-12-20: R23 registered (200bcba) and started: E1 and W1 head-to-head at B=8, T=128 on the 31/32 datasets with stored Phase 13 rows (CR, WSR, SMT, best, mSPRT; HZ excluded for memory).
- 2026-12-20: R23 amended by user decision: E1 (label rule) only; W1 at B=8 dropped (not run). Restarted at 10/63 E1 tasks done, no W1 started.
- 2026-12-20: Phase 15 Plan C finished (user report). colab_scaling_C.jsonl downloaded by the user, 1,564,205 bytes = Drive size; 100 rows at (T=256, B=6, a=0.1): 81 replayed, 19 no full window. Committed to results/phase15/ on this branch (the laptop scaling.jsonl lives here, not on main). Every B<=6 cell now covers all four T (81 datasets at T=256). The registered primary (B<=8) still waits on Plan A's B=8 cells (restarted by the user). Interim B<=6 view, computed with analyze.py's own functions and not committed: budget slope +0.51 pp per doubling [0.08, 1.04], horizon slope +0.32 pp [0.06, 0.63]; rel at B=6 is below B=4 at T=64 and T=256.
- 2026-12-20: R23 amendment 2 (user decision, after seeing the interim table): run stopped at 22/63 tasks; stored Phase 13 rows used for the rest, after exact costs and risks matched to 6e-13 on the 22. 6.16 [x]. At B = 8, T = 128 RB-DP's mean is below SMT and mSPRT at both α (intervals exclude zero), above CR at both and above WSR and best (no HZ) at α = 0.05 (intervals include zero). SUMMARY_R23.md.
- 2026-12-20: 9.8 done: claims that rest on synthetic chains now say so; 17 captions marked. The budget-by-dependence trend is stated as synthetic (the real-data grid tab:realscale is still pending). PDF: 45 pages, page 9 starts with the Impact Statement.
- 2026-12-20: WP9.2-9.4, 9.6, 9.7 applied. Body stays at 8 pages (page 9 starts with the Impact Statement) after cutting two repeated passages; PDF 46 pages. Figures from figures/fig_scaling_regimes.py. 9.5 held for proof review; 9.10 needs reviewers.
- 2026-12-20: WP9.10 audits run and applied. Math: no error in the paper's theorems or proofs (wording and hypothesis fixes); WP6.8 entry (B=8, r=0.4) withdrawn. Empirical: four omitted tab:sota64 cells reported; restriction trend scoped to the stake-1 gate; B=8 evidence-rule result added. Novelty: i.i.d. lattice and certificate marked inherited; four works cited. Open from the audits: tab:realscale pending; panel eligibility rule described differently in fig:screen caption and app:protocol; T=32 ranking within noise; joint-configuration wording of 20x and 0.013 partly fixed.
- 2026-12-21: R23 amendment 3 done: the other 41 tasks run; SUMMARY_R23.md numbers unchanged, exact costs match the stored rows to 1.1e-12.
- 2026-12-22: Plan A zip evaluated (results/phase15/colab_scaling.jsonl, colab_scaling_256_8_subset.jsonl, subset_256_8_ids.json; run_256_8_subset.py in phase15/colab). B=8 is complete at T=32, 64, 128 (100/100/98 replayed; 2 have no full window at T=128); (256,8) covers 9 datasets (the Colab memory rule, est. GB <= 42, picked them; not by outcome). B=12 and 16 never run. Registered B<=8 primary on the datasets complete in every cell: 9 datasets, all cells within +-0.25%, budget slope +0.003 pp [-0.014, +0.019], horizon slope +0.006 pp [-0.031, +0.040]. These 9 are the low-memory datasets and show almost no RB-DP advantage anywhere (0.01% at (256,4), where the full inventory has 2.42%), so the test has no power; it neither supports nor contradicts the growth claim. Fallbacks on larger complete sub-grids (frozen estimands, summary.json/md not written): (a) B<=6 at all four T, 81 datasets: budget slope +0.51 pp/doubling [0.08, 1.04], horizon slope +0.32 [0.06, 0.63]; (b) T in {32,64,128}, B<=8, 98 datasets: budget +0.25 [0.06, 0.48], horizon +0.24 [0.01, 0.51]. At T=128 the gain is 1.28% (B=4), 1.09% (B=6), 0.52% (B=8). Open: tab:realscale not yet replaced; (256,8) for the other 72 datasets needs a bigger machine. 8.6 stays [~].

