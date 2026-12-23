# WP9.9: regenerating the paper's cited summaries (2026-12-20)

The paper's `% Source:` comments name a file, and usually a script, for each results block. Each summary script
cited there was rerun on the committed raw results, and its output compared with the committed file.

| Script | Output | Result |
|---|---|---|
| real_data/safety_cost_summary.py | safety_cost_summary.json (RQ2: 91 of 102, Γ ≤ 0.013, 1.5α–4α) | byte-identical |
| phase13/two_price.py | phase13/two_price.json | identical |
| phase13/heldout_two_price.py | phase13/heldout_two_price.json | identical |
| phase13/primary_stats.py | phase13/primary_stats.json | identical |
| phase13/paper_numbers.py | phase13/paper_numbers.json | identical |
| evidence_ablation/multiplicity.py | evidence_ablation/multiplicity.json | identical |
| real_data/run_phase12_summary.py | phase12b_summary.md | identical |
| kstate/make_kstate_table.py | tables/kstate_rows.tex (pasted into tab:kstate) | **one row differs** |

## The stale row: tab:kstate, K = 3, η = 9/10, B = 3
- In the paper: the T = 64 cell is "--" and Γ = 0.0515, which is Γ at T = 48.
- Regenerated: ρΓ(64) = 0.1615 and Γ = 0.0430. Γ is defined as the value at the row's largest horizon.
- The T = 64 row is in `kstate_premium_v3.jsonl`, but the table was generated before that row was added. Both
  files were last touched in the same commit.
- Neither number is quoted in the text. The row's trend (ρΓ falling with T) is unchanged.
- Fix: paste the regenerated row, which is kept in `kstate_rows_regenerated.tex`. The paper is not edited; the
  tracked `tables/kstate_rows.tex` was restored to its committed state.

## Other findings this pass
- The intro's 3,600 s timeout sentence: see TIMEOUT_CLAIM_CHECK.md.
- RESULTS.md describes phase 8/9 replays with 5 violating datasets of 100. These are older runs; the paper's RQ2
  correctly uses the 102-dataset census.
- `paper/p4_icml/main.bbl` has an uncommitted change that adds shafer2019game, which main.tex cites. It comes from
  an earlier build, not from this pass, and is left as is.

Not yet checked: sources given only as markdown write-ups (REAL_CHAINS.md, E1_E4, E2_E3), which have no script to
rerun. Those need a number-by-number comparison.

## Markdown-sourced tables, recomputed from raw results (2026-12-20, second pass)
- tab:e3 (ρΓ and Γ at the largest horizon): 36/36 cells match `results/e2e3_fast_cells.jsonl` to 4 decimals. The
  largest horizon per cell is T = 100, or T = 200 for η = 3/4 with B ≤ 5, as the caption states.
- tab:e4 (VOI, repair share, e-gate share, i.i.d.-optimal risk/α): 8/8 rows match `results/e4_baselines.jsonl`.
  Shares are (C0 − cost)/VOI and the e-gate uses `e_best_cost`. The row "asym" is asym(9/10, 2/3).
Still to compare: REAL_CHAINS.md-sourced replay rows (main.tex 351, 354, 555) and the appendix tables.
- tab:replay: all 13 rows reproduce from `real_data/results/phase9_replay.jsonl` (P1–P7, P3c, P4c, P5r, never)
  and `phase11_msprt_replay.jsonl` (P8, P8c). The checks: 100 datasets, 9,525 windows, mean realised cost to 3
  decimals, paired mean difference to RB-DP, and dataset counts with exact adaptive risk > α (21, 12 and 5 for P3,
  P4 and P5; 0 elsewhere). The bootstrap intervals were not recomputed.
- Section 7 panel prose (main.tex 351–354), recomputed from `phase9_panel.jsonl` + `phase10_baselines_panel9.jsonl` +
  `phase10c_baselines_panel9.jsonl` (528 settings, 44 chains) and `phase11_msprt_panel.jsonl`:
  - RB-DP and the repaired policies are safe in 528/528.
  - P3/P4/P5 break the budget on 40 of 44 chains, at most 8α (F:geyser).
  - RB-DP is cheaper than the best safe baseline in 268, and costlier in 0.
  - Median VOI shares: P3c 0.2853, P4c 0.3315, P5r 0.5989, P8c 0.4509. These match the paper's 0.29, 0.33, 0.60
    and 0.45.
  - Chains: 32 anti-persistent and 12 persistent, by fitted λ.
  All numbers match. REAL_CHAINS.md's "P4c 0.34" is the 35-chain (420-setting) figure; the paper correctly uses the
  44-chain one.
  Not checked: the domain split (23 texts, 5 proteins, 4 geysers, 12 challenger-wins). The chain-id prefixes alone
  do not settle it.
- tab:envelope (T = 32, B = 1…12): 7/7 rows match `results/envelope_v1.json` (dense and sparse time and memory,
  sparse U − L).
- Appendix uniform-grid paragraph, from `uniform_grid_baseline_random_v1.jsonl` (40 cells):
  - The counts of cells where the grid policy costs more (4, 7, 4, 4) match, and so do the maxima (2.0%, 19.0%,
    0.6% and 4.7% of VOI).
  - RB-DP's gap matches: median 1.8e-15, max 3.9e-7. So do the maximum grid gaps, 3.0 to 0.53.
  - The quoted medians are the upper middle value, the 21st of 40: time ratios 0.44, 0.71, 1.28 and 2.82, and grid
    gaps 0.13, 0.083, 0.045 and 0.023. The mean of the two middle values would give 0.42, 0.69, 1.25 and 2.76, and
    0.12, 0.079, 0.042 and 0.022.
  - Optional fix: say "median (upper)" or switch to the averaged medians. Nothing claimed changes.
- tab:largeB (T = 100, B = 6…16): 29/30 cells match `premium_largeB_sparse_v1.jsonl`. The exception is Γ at
  η = 9/10, B = 12: the data has 1.32747, which rounds to 1.327, and the paper prints 1.328, a double rounding
  through 1.3275. A one-character fix, pending the user.
- "Primary and pooled comparison" (appendix), against `phase13/primary_stats.json`, which regenerates identically:
  - Primary: −0.587 [−1.191, −0.066], relative −1.09% [−2.20%, −0.13%], p = 0.026.
  - 7/7 negative point estimates; pooled −0.48% [−0.87%, −0.15%], p = 0.003.
  - Never promoting costs 71.341; RB-DP saves 18.260. Extra savings: 3.3% over the best comparator, and 7.5%,
    14.0%, 2.1% and 3.9% over HZ, CR, WSR and SMT.
  - Price of safety 0.023; ratio 0.587/0.0228 ≈ 26.
  All match.
- "Repaired i.i.d. planner at longer horizons" (appendix), against `phase14/summary.md` (G = 201 blocks):
  - The four RB-DP − P5r_lex intervals match: −0.039 [−0.073, −0.009], −0.035 [−0.084, 0.008],
    −0.318 [−0.810, −0.015] and −0.462 [−1.012, −0.073].
  - The largest G = 401 − G = 201 shift in RB-DP's held-out cost is 0.0249, within the stated "at most 0.025", and
    all four intervals cover 0.
  - Unrepaired P5 breaks the budget on 11, 15, 23 and 24 datasets, at most 20α.
  All match.
- tab:cluster: 6/6 rows match `phase12a_cluster.md` (window-weighted and equal-weighted intervals, dataset counts).
- tab:robust: 9/9 rows match `phase12b_summary.md` (means, P7 − P5r intervals, dataset counts, max risk/α).

## Summary of the number check
Recomputed or regenerated from raw results, or matched against generated summaries:
- abstract and introduction safety numbers;
- RQ1 and RQ3 (Section 7);
- tab:e3, tab:e4, tab:replay, tab:envelope, tab:largeB, tab:cluster and tab:robust;
- the app:grid paragraph;
- the primary and pooled comparison;
- the P5r longer-horizon paragraph;
- the 7 summary scripts.

Findings:
1. The intro timeout sentence: true only of the old exact-arithmetic solver; a float LP solves the cell in 2.3 s.
2. tab:kstate row (3, 9/10, 3): stale. The T = 64 cell is missing, and Γ should be 0.0430, not 0.0515.
3. tab:largeB, Γ(9/10, B = 12): 1.328 should be 1.327.
4. app:grid medians use the upper-middle convention.

Not checked: figure-embedded numbers, the stream domain split (23/5/4/12), and tab:sota64 and the other Phase 13
tables beyond the regenerated JSONs.
- tab:sota64: 8/8 rows match `phase13/stage4_summary.json` (n, RB-DP mean, point differences, and the 95% intervals
  for HZ, CR, WSR, SMT and best-of-all).
5. One comparison, three intervals. RB-DP against the best fit-selected comparator at (128, 6, 0.1) has the point
   estimate −0.587 everywhere, but:
   - tab:sota64 prints [−1.195, −0.098] (stage4_summary);
   - the appendix primary paragraph prints [−1.191, −0.066] (primary_stats "primary", 10,000 clustered draws);
   - primary_stats "family" gives [−1.194, −0.087].
   Each comes from a different bootstrap run. Fix: print the primary_stats interval in the table cell, or note that
   the table uses the stage-4 bootstrap. No conclusion changes: every interval excludes 0.
- Stream domain split (Section 7), from the 44 chain ids of the panel files. Every count matches the paper:
  - 23 texts: T 10, L 6, L2 2, E 5.
  - 5 proteins: S 2, S2 1, S3 2.
  - 4 geysers: D 2, F 2.
  - 12 challenger-wins streams: A 10, plus covtype and electricity.
- Figures: fig_two_prices, fig_gap, fig_premium, fig_bites, fig_lattice and fig_split were regenerated from their
  scripts on the committed results. Each renders pixel-identically to the committed PDF at 100 dpi; the bytes
  differ only in metadata. fig_overview and fig_screen are schematic and have no data. The committed PDFs were
  restored.
- Side note, not in the paper: `heldout_two_price.json` gives the restriction gain's interval as [0.070, 1.189],
  a fourth bootstrap of the same primary comparison (see finding 5). It also records that, dataset by dataset,
  RB-DP is cheaper on 35, ties on 22 and is costlier on 41 of 98, with a positive mean gain. The paper reports
  only pooled and clustered quantities, by the user's earlier decision.

Coverage: every table, the numeric prose of the main body and appendix results sections, and every data figure.
Findings 1–5 stand. 9.9 closes once the user decides on the fixes.

## Fixes applied (2026-12-20, on the user's instruction "Apply them")
1. Intro timeout sentence replaced by the measured comparison: the full sequence-form LP needs up to 58 s and 804 MB
   at T = 16, B = 4 and exceeds 2 GB from B = 6 (R06/R07); RB-DP certifies the same cells in at most 0.6 s and 53 MB.
2. tab:kstate row (3, 9/10, 3): T = 64 cell 0.1615 added, and Γ changed from 0.0515 to 0.0430 (main.tex and
   tables/kstate_rows.tex, from kstate_rows_regenerated.tex).
3. tab:largeB Γ(9/10, B = 12): changed from 1.328 to 1.327.
5. The primary-comparison paragraph now says the two tables print [−1.195, −0.098] for the same difference, from the
   2,000-draw bootstrap used for every table cell. Its own [−1.191, −0.066] comes from 10,000 draws.
Finding 4 (median convention) was not applied: it was optional and not requested.
After the rebuild: no LaTeX errors, no undefined references, and page 9 starts with the Impact Statement.
