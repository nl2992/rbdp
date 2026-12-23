# Claim–evidence registry (WP0.4)

One row per claim the paper makes or the extension proposes. Paths are relative to the repo root; `R/` is
`docs/paper4_continuation/rbdp/results/`, `S/` is `scripts/paper4_continuation/rbdp/`, `P/` is `paper/p4_icml/`.
WP3 status: `open` (not yet independently re-verified in this extension), `pass`, `fail` (finding linked),
`n/a`. Earlier audits (`PROOF_REVIEW.md`, `FINALISATION_CHECKLIST.md` §1) are recorded as prior evidence, not as a pass.

## A. Claims in the frozen paper (tag `ref-v1-8page`)

| ID | Claim | Statement | Proof | Code | Result files | Prior audit | WP3 |
|---|---|---|---|---|---|---|---|
| A1 | Two prices: V_I ≤ V_A ≤ V_G | `prop` Two prices (P/main.tex §3) | inline | — | — | PROOF_REVIEW | open (3.x) |
| A2 | Adaptive-null risk recursion | `lem:risk` | `app:proofs` | src/shiftlab/paper4/risk_budget_dp.py | R/proof_stress_v1.json | FC 1.1 | open (3.1) |
| A3 | Risk-to-go is a test supermartingale; every feasible policy certified | `prop:supermart` | `app:proofs` | — | — | FC 1.4; WP1.7: instance of known duality, cite it | open (3.9) |
| A4 | Exact reduction, d = 1 | `thm:reduction` | `app:proofs` | risk_budget_dp.py, _fast.py | R/proof_stress_v1.json | FC 1.2 | open (3.2, 3.3) |
| A5 | Premium is one constraint (w0 ≤ w') | `cor:oneconstraint` | from A4 | — | — | FC 1.2 | open (3.2) |
| A6 | Risk lattice, rational cap | `thm:lattice` | `app:lattice` | risk_budget_dp.py; S/review/check_qcap.py | R/review/check_qcap_results.json | FC 1.2 | open (3.4, 3.5) |
| A7 | Exact finite programme, off-grid α interpolation | `cor:finite` | `app:lattice` | risk_budget_dp.py | R/uniform_grid_baseline*_v1.jsonl | FC 1.2 | open (3.6) |
| A8 | Certified sandwich L ≤ V* ≤ U | `cor` Certified sandwich | `app:proofs` | risk_budget_dp.py | R/proof_stress_v1.json | — | open (3.7, 3.8) |
| A9 | Randomisation needed (α < 2^-B) | inline, `tab:derand` | `app:lattice` | S/kstate/run_derandomise.py | R/derandomise_v1.jsonl | — | open |
| A10 | Premium bounds; persistence on anti-persistent chains | `thm:premium` | `app:structure` | S/premium_certificate/check_leaf_envelope.py | R/e2e3_*; E2_E3_SCALING_PREMIUM.md | PROOF_REVIEW | open |
| A11 | No premium at one label (persistent) | `prop:z1` | `app:structure` | — | — | PROOF_REVIEW | open |
| A12 | Each lattice assumption is needed | `prop` in `app:assumptions` | `app:assumptions` | S/lattice_assumptions/check_counterexamples.py | R/lattice_assumptions.json | — | open (WP2 2.6–2.10) |
| A13 | Evidence-automaton extension with certified bounds | `app:evlattice` thm | `app:evlattice` | src/shiftlab/paper4/risk_budget_dp_evidence.py | R/evidence_work/stress_summary.txt | FC 1.3 | open (3.10) |
| A14 | Sparse solver exact, reaches B = 16 | `app:sparse` | `app:sparse` | risk_budget_dp_sparse.py; S/sparse/ | R/premium_largeB_sparse_v1.jsonl, R/envelope_v1.json | — | open (3.11) |
| A15 | 0.4 s vs 3,600 s timeout (T=16, B=3) | intro | — | evidence_gap_v2/exact_lp.py (to confirm the exact source script) | to locate | — | open (WP4) |
| A16 | i.i.d. calibration breaks adaptive budget (40/44 up to 8α; 20α held out) | §6 RQ1 | — | S/iid_failure/, S/phase13/ | REAL_CHAINS.md; R/phase13/ | — | n/a (empirical) |
| A17 | Restoring safety ≤ 0.013 per window, 102 datasets | §6 RQ2 | — | real_data/safety_cost_summary.py | real_data/results/safety_cost_summary.json | — | n/a |
| A18 | Never outperformed in fitted-model cost (528 settings) | §6 Consistency | — | S/phase13/two_price.py | R/phase13/two_price.json | PHASE13_FIDELITY_AUDIT | n/a |
| A19 | Lower held-out mean cost in all 7 longer-horizon configs; pooled 0.48% | §6 | — | S/phase13/stage4.py, primary_stats.py | R/phase13/stage4_summary.json, primary_stats.json | FC 2.x | n/a |
| A20 | 3.3% more of the savings at T=128, B=6 | §6 Savings | — | S/phase13/paper_numbers.py | R/phase13/paper_numbers.json | FC 2.2 | n/a |
| A21 | Synthetic: stake-1 gate loses value in every cell; 39–45% at B=16 strong dependence | §6, `tab:synscale` | — | S/phase15/synthetic.py | R/phase15/stake1_scaling.jsonl | — | n/a |
| A22 | P5r beaten at B=6, T=128 (0.462 per window) | §6 | — | S/phase14/wp1_p5r.py | R/phase14/summary.md | — | n/a |
| A23 | Real data: advantage over best calibrated comparator grows with T (full inventory, B≤6, 81 datasets: +0.32 pp per doubling of T [0.06, 0.63], +0.51 per doubling of B [0.08, 1.04]; B≤8, T≤128, 98 datasets: +0.24 [0.01, 0.51], +0.25 [0.06, 0.48]); fitted-headroom ≥1% subset (51/65) and complement (30/33) reported; B=8 comparator catches up | §6 Where the advantage grows, `fig:realscale`, `tab:realscale` | — | S/phase15/scaling.py, analyze.py, headroom_subset.py, realscale.py; paper/p4_icml/figures/fig_realscale.py | R/phase15/realscale.json, headroom_subset.json | — | n/a |

## B. Proposed extension claims (not in the paper until their gate passes)

| ID | Proposed claim | WP | Gate | Status |
|---|---|---|---|---|
| B1 | No prior theorem gives an instance- and horizon-independent breakpoint set | WP1 | NOVELTY_MATRIX with theorem numbers; specialist review | supported for the adaptive programme; i.i.d. case near-corollary of Boutilier & Lu (WP1_VERDICT); 1.11 review open |
| B2 | Same-law chance constraints have belief-dependent breakpoints; no universal finite exact grid | WP2 | exact rational proof + HMM instance | open |
| B3 | Each lattice assumption is necessary, with minimal counterexamples surviving convexification | WP2 | exact rational checks | open |
| B4 | Δ_G for stake-1 grows linearly in B; ρ_G ≥ 1/2 asymptotically | WP6 | independent derivation + finite-horizon check | open (source: drafts/app_evidence_v2.tex) |
| B5 | Broadest gate class with nonvanishing asymptotic gap | WP6 | proof + counterexamples | open |
| B6 | RB-DP ≥10× faster at matched certified accuracy in a stated regime | WP4 | registered benchmark | open (aspirational) |
| B7 | Two-price regime map with certified separations | WP5 | L_G − U_A > 0 rule | open |
| B8 | Lattice extends to fixed categorical nulls | WP7 | exact rational LP check K = 3–5 | open |

## WP3 numerical evidence log

- 2026-12-20 R01: lattice exactness (A-claims on `thm:lattice`, the reduction and certified bounds) agree with the exact strategy-tree reference to 1.5e-14 on 76 fresh cells, q = 1/2, d = 1, T ≤ 7, B ≤ 3. Numerical support only; proof status unchanged (open). Fully revealing labels and q ≠ 1/2 untested.
- 2026-12-20 WP3.4: `thm:lattice` proof self-audited step by step (WP3_4_LATTICE_AUDIT.md); no gap that breaks the theorem; proof status remains open pending independent review (3.15).
- 2026-12-20 WP3.1-3.2: `lem:risk` and `thm:reduction` self-audited (WP3_1_2_REDUCTION_AUDIT.md); no breaking gap; status open pending 3.15.
- 2026-12-20 R02: `thm:reduction` and `thm:lattice` for q in {1/4, 1/3, 3/7, 1/2, 4/7, 2/3, 3/4, 5/6} and K in 2..4 match the sequence-form LP to 8.9e-16 with 0 off-lattice breakpoints (60 fresh cells); fully revealing labels pass (20 cells). Numerical support; proof status open.
- 2026-12-20 WP3.6-3.8: `cor:finite`, `cor:sandwich` self-audited against code; no breaking gap; float tolerance now stated. Status open pending 3.15.
- 2026-12-20 WP3.9: `prop:supermart` self-audited; no breaking gap; status open pending 3.15.
- 2026-12-20 WP3.10/R03: `thm:evlattice` self-audited; 170 fresh cells match the strategy-tree LP to 1.3e-15 with 0 off-lattice breakpoints. Numerical support; status open pending 3.15.
- 2026-12-20 WP3.11: complexity of the DP checked against code; evaluation-cost bound added (counting argument, checked).
- 2026-12-20 WP6.1: draft theorems evidence2/evidence3 (B-claims, not in paper) re-derived; algebra checked symbolically; open: order of limits in evidence3(1). Status open.
- 2026-12-20 WP6.3: evidence3(1) order-of-limits gap closed by a finite-L conditional lemma (self-derived, numerically checked). Status open pending review.
- 2026-12-20 R04: evidence2(1) gate bound (both versions) verified numerically against the strategy-tree LP on 80 fresh cells; tight on 13 checks.
- 2026-12-20 WP6.6-6.8: proposed claim: explicit finite-horizon evidence-bar gap bound with minimum horizon T*; checked on development sweep (249 cells). Status open (draft, review pending).
| B9 | Alternative-promotion cap pi_bar < 1 implies liminf_B share of VOI lost >= 1 - pi_bar | WP6B | WP6B_HIERARCHY.md (self-derived) | open |
- 2026-12-20 WP6.15: evidence-ablation numbers in app:evablation reproduced exactly from stored stage A/B rows.
- 2026-12-20 WP6.19: mechanism finding (dev evidence): evidence-bar price on symmetric chains = no-promotion-after-loss; on asymmetric/boundary chains = early promotion. Not in paper; fresh grid needed before use.
- 2026-12-20 WP2A (B-claim, separation): concrete HMM with same-law breakpoints sweeping an interval; adaptive breakpoints fixed in D_1; exact arithmetic. Status: checked (exact computation), proof sketch self-derived.
- 2026-12-20 WP2B: prop:needed (H2)-(H4) slopes and breakpoints re-verified in exact LP arithmetic (wp2b_assumptions.py). The paper's statement matches. Possible refinement: H3 kink is null-determined (open whether a finer null lattice is exact).
- 2026-12-20 WP4.1: Panel 1 correctness run in progress (R06); no computational claim yet.
- 2026-12-20 WP4.1 (checked, R06): lattice RB-DP certifies the LP optimum (U - L <= 3.6e-15) on 96/96 small cells; uniform grids reach the same value with loose certificates. No speed-dominance claim from Panel 1 alone.
- 2026-12-20 WP4.2: Panel 2 running (R07); no claim yet.
- 2026-12-20 WP5: two-price sweeps running (R08); no claim yet.
- 2026-12-20 WP5 (R08, exact in-model): price of safety is driven by anti-persistence and is robust to c, k, alpha, B, T. Price of restriction against the best calibrated named gate (incl. optimal-schedule gates) is 0 except at extreme dependence (eta 0.1, 0.9). Any paper statement of Delta_G must name the comparator class; check main text for generic phrasing.
- 2026-12-20 WP5 R09: no result (memory cap). Open question stands: does Delta_G grow with B, T on synthetic chains against the opt-schedule gate.
- 2026-12-20 WP7 (R10, checked one step; induction self-derived): for a fixed K-outcome null with rational probabilities of common denominator d, breakpoints lie in L_n subset of d^-n Z, |L_n| <= d^n + 1. Extends thm:lattice's i.i.d. case; the adaptive multi-outcome (polytope) case is H3 territory and open.
- 2026-12-20 WP7 (R11, one step checked; proof self-derived): rational polytope nulls admit a null-determined finite candidate set per step (contains the cap lattice and the categorical lattice). Consequence: in prop:needed, (H3) shows 'outside L', not 'no null-fixed finite set'. Paper wording of prop:needed is consistent (it says 'outside the points generated by Theorem thm:lattice'); a stronger lattice theorem is a candidate for the appendix after review.
- 2026-12-20 WP7.9 (R12): closure step verified on 2,000 exact trials; multi-step polytope-null lattice now rests on R11 (one step) + R12 (closure) + review.
- 2026-12-20 WP7 (R13, observed): candidate-set size grows like D^B with null-dependent D (2 for q=1/2 cap, 3 for q=1/3, 8 for H3, 12 for a 3-vertex K=3 null). Supports 'exact but exponential in B with null-dependent base'; no general bound claimed.
- 2026-12-20 WP7 (R14, observed): representation cost grows with the number of null vertices and their denominators; one-vertex nulls keep the d^n+1 bound.
- 2026-12-20 WP8 (R15, registered, FAILED prediction): strength of dependence does not predict the restriction price on fitted chains. Observed: price at B >= 3, moderately anti-persistent chains. Main-text sentence (intro l.79: 'with more labels, most of all under strong dependence, restricted gates leave much of the value of information unrealised') conflicts with 'strong'; needs the user's decision before any edit.
- 2026-12-20 WP9.9: no provenance certification yet (global audit uninformative, null match 0.89).
- 2026-12-20 HIGH: intro timeout claim (3,600 s, T=16, B=3) is true only of the old exact-arithmetic solver; a float strategy-tree LP solves the cell in 2.3 s. Replace with the R06/R07 comparison (LP 58 s / 804 MB at T=16, B=4; memory failures at B>=6; RB-DP sparse 0.59 s / 53 MB) after the user decides.
- 2026-12-20 WP4.2 (checked, R07): at matched accuracy (U-L <= 1e-3) the sparse lattice solver certifies 30/32 non-trivial cells (T<=128, B<=8) at median 0.97 s; refining a uniform risk grid to 64 cells per alpha certifies 0/32 (median gap 0.084, 64 s). Supports a computational headline phrased as certification at matched accuracy. Residual U-L at T=128 is belief-grid error (G=201), to be stated.
- 2026-12-20 WP9.9 (checked): RQ2 numbers (91/102 safe and free; 11 unsafe at 1.5α–4α; Γ<=0.013) regenerate byte-identically from safety_cost_summary.py. tab:kstate row (3, 9/10, 3) is stale: add ρΓ(64)=0.1615 and set Γ=0.0430 (pending the user's go-ahead).
- 2026-12-20 WP9.9 (checked): tab:e3 (36 cells) and tab:e4 (8 rows) reproduce from e2e3_fast_cells.jsonl and e4_baselines.jsonl.
- 2026-12-20 WP9.9 (checked): tab:replay reproduces from raw replay files (13 rows; bootstrap CIs not recomputed).
- 2026-12-20 WP9.9 (checked): RQ1/RQ3 numbers in Section 7 reproduce from the 528-setting panel files.
- 2026-12-20 WP9.9 (checked): tab:envelope and the app:grid paragraph reproduce; app:grid medians use the upper-middle convention (n=40).
- 2026-12-20 WP9.9 (checked): tab:largeB reproduces except one rounding slip (Γ 1.328 -> 1.327 at η=9/10, B=12), pending the user's go-ahead.
- 2026-12-20 WP9.9 (checked): appendix primary and pooled comparison numbers reproduce from primary_stats.json.
- 2026-12-20 WP9.9 (checked): P5r longer-horizon numbers (4 intervals, 0.025 grid shift, 11-24 datasets up to 20α) reproduce from phase14/summary.md.
- 2026-12-20 WP9.9 (checked): tab:cluster and tab:robust reproduce. All main-body and appendix tables checked; four findings pending the user's go-ahead.
- 2026-12-20 WP9.9 (checked): tab:sota64 reproduces from stage4_summary.json; the (128,6,0.1) best-of-all interval should be made identical to the primary paragraph's (pending the user).
- 2026-12-20 WP9.9 (checked): the 44-stream domain split (23 texts, 5 proteins, 4 geysers, 12 challenger-wins) matches the panel.
- 2026-12-20 WP9.9 (checked): all six data figures reproduce from their scripts and committed results.
- 2026-12-20 WP5.2 (checked, R17, 19 in-model cells): repairing the i.i.d.-optimal policy after the fact (P5r) costs more than planning for the adaptive null in every anti-persistent cell (16/16), by 1.1–7.9 times the price of safety and 18–67% of RB-DP's value of information; on persistent and independent chains both are zero. Candidate sentence for the two-prices discussion, pending the user.
- 2026-12-20 WP4.3 (checked, R16): the sparse solver certifies B<=12 at T<=256 within 1 h / 3 GB (max 329 s, 1.9 GB) and B=16 at T=128 on an anti-persistent chain (370 s); B=16 on the persistent chain times out at 1 h. Consistent with the paper's '5 to 70 minutes' for B=16.
- 2026-12-20 WP6.20–6.21 (checked, R18, fresh seeds): symmetric-chain bar price is entirely latest-win (0/36 positive M1 gaps, with positive costs); evidence-free promotion always carries a positive M1 gap (23/23); on asymmetric chains the bar is free in 65/97 cells and, where it costs, early promotion is 0.55–0.73 of it. Replaces the dev claim 'mostly early promotion (0.74–1.0)'.
- 2026-12-20 WP5.3–5.4 (checked, R19, 19 in-model cells): optimal evidence-bar (BAR1) and stake-1 (S1) policies cost 0 on persistent and independent chains and 5–38% of RB-DP's VOI on anti-persistent chains; requiring one label (M1) is free in every cell. Price ordering on the base anti-persistent cell: Δ_G < BAR1 = S1 < Γ < S2 < Π_R.
- 2026-12-20 WP5.8 (checked): all comparisons share RB-DP's post-promotion controller (code path verified); the restriction prices measure the querying and first-promotion rule alone.
- 2026-12-20 WP5.6 (checked, R08 family level): with a cost-optimal query schedule, every calibrated e-process family reaches RB-DP's value on anti-persistent chains with η ≤ 3/4; at η = 9/10 adaptive WSR bets lose 5.1% of VOI against 19% for the HMM-based growth-optimal bet.
- 2026-12-20 WP5.11–5.14 (checked, R08+R20, 37 in-model cells): 'both large' not reached; where Γ is large (η ≥ 0.85: 5–24% of VOI) the best calibrated contemporary gate stays within 4% of RB-DP. Do not claim a 'both large' regime.
- 2026-12-20 WP4.4–4.11 (checked, R21): the sparse solver keeps 2–950 breakpoints per belief row against a lattice of 41–40,961 points; the count does not grow with T. This is why it reaches B = 12 at T = 256 (352 s, 976 MB) where the dense solver fails at B = 8.
- 2026-12-20 WP3.14 (checked): the numerical LP gate covers q = 1/2 (R01, 76/80), eight caps q ≠ 1/2 (R02, 60/60) and the evidence automaton (R03, 170/170); max deviation 1.5e-14.
- 2026-12-20 WP3.13 (checked, R22): exact agreement with the LP reference at B = 0, under label exhaustion, with blind randomisation up to α = 3/4, and at off-grid α (38/38). The model domain is e0 < 1/2 < e1; inputs outside it are rejected, not solved.
- 2026-12-20 WP3.13 (checked): the evidence-automaton DP matches the LP when admission states are unreachable (147 cells) or absent (9 cells).
- 2026-12-20 WP1.3 (checked): forward-citation sweep finds no prior exact finite risk-budget representation; the priority statement in WP1_VERDICT stands, limited to the audited comparisons.
- 2026-12-20 WP6.17/6.18, WP5.7 (checked, R05): with at least one observed win required of every method, RB-DP's held-out mean cost is below HZ, CR, WSR, SMT, best and mSPRT in all 24 comparisons (B = 6 at T = 64, 128; plus T = 32, B = 4); 15/24 marginal intervals exclude zero; none favour a comparator. P5r under W1 not run.
- 2026-12-20 UPDATE to the WP5.11–5.14 entry: R09b (interim) reaches 'both large' at η = 9/10, T = 64, B = 6 (Γ 28% of VOI, Δ_G 5.7%). The 'do not claim' note is superseded once R09b's outcome is recorded; until then, cite this single cell only.
- 2026-12-20 WP9.9 fixes applied: the intro no longer cites the exact-arithmetic timeout; it states the measured LP cost (58 s, 804 MB at T=16, B=4; >2 GB from B=6) against RB-DP (≤0.6 s, 53 MB).
- 2026-12-20 WP5.11–5.14 (checked, R08+R20+R09b, supersedes the 'do not claim' note): the 'both large' regime occurs on the symmetric chain with η = 9/10, B = 6, at T = 64 and T = 128 (Γ ≈ 28% of VOI, Δ_G ≈ 5.5%). The best calibrated contemporary gate always uses the cost-optimal query schedule; fixed schedules leave 8–35% of VOI there. On the η = 3/4 chain the restriction price stays at or below 2.1%.
- 2026-12-20 WP6.16 (checked, R23): with at least one label required of every method, at B = 8, T = 128 (31/32 datasets, HZ excluded) RB-DP's held-out mean cost is below SMT and mSPRT at both α (marginal intervals exclude zero), below WSR and best at α = 0.1 only, and above CR at both α (those intervals include zero). Do not extend 'below every comparator' beyond B ≤ 6.
