# R18: WP6.20–6.21, a fresh grid for the evidence-bar decomposition (registered 2026-12-20, before any run)

The dev evidence (WP6C_DECOMPOSITION.md) used the 300 stored adversarial cells (seeds 1000–1299). This grid draws
new cells with disjoint seeds and is scored by the same rules.

## Cells (n = 240, seeds 70000–70239)
The same generator as `evidence_gap_v2/counterexample_search.task`, with the same parameter ranges for B, T, α and
the chain. The seed and the costs differ:
- Part A, for 6.20 (i < 120): kinds cycle sym/asym/boundary.
  - c is drawn from {0.001, 0.01, 0.05}, always positive.
  - k is drawn from {0.01, 0.05, 0.1}, always positive, except on sym chains, where k = 0 as in the original
    generator (the theorem's setting).
- Part B, for 6.21 (i ≥ 120): asymmetric chains only, with c and k drawn as in the original, including zeros.
Rules computed: BAR1–3, S1–3 and M1, where B allows. Every assertion in the original generator stays on, and a
failed assertion is recorded as a failure.

## Scoring
Identical to `wp6c_decompose.py`: only cells with VOI > 1e-9, split by kind and by cost.

## Pre-stated predictions (from the dev evidence)
- P1: on symmetric chains, the M1 gap is 0, so the bar price is entirely the latest-win part. Prediction: all sym
  cells in Part A.
- P2: wherever RB-DP promotes evidence-free (p_evidence_free > 1e-9), the M1 gap is positive. Prediction: all such
  cells.
- P3: on asymmetric and boundary chains, the mean early-promotion share Δ_M1/Δ_BAR1 is ≥ 0.7.
- P4: on asymmetric chains, the BAR1 gap is zero in a majority of cells. Dev: 38/52.

Each prediction is reported as holding or failing with its counts. A failure is kept and not re-tuned.
Runner: `icml_extension/wp6_fresh.py`. Output: `results/icml_extension/wp6_fresh.jsonl`.

## Outcome (2026-12-20)
240/240 cells ok. Every assertion in the original generator holds, including the stake-1 and bar bounds on
symmetric chains. 150 cells have VOI > 1e-9 and are scored. Scores: `results/icml_extension/wp6_fresh_score.json`.

| Part, kind, cost | n | BAR1 gap > 0 | BAR1 gap = 0 | M1 gap > 0 | evidence-free promotion | early share (mean, over BAR1 > 0) |
|---|---|---|---|---|---|---|
| A sym, c > 0 | 36 | 30 | 3 | 0 | 0 | 0.00 (n = 30) |
| A asym, c, k > 0 | 24 | 10 | 12 | 8 | 8 | 0.73 (n = 10) |
| A boundary, c, k > 0 | 17 | 6 | 10 | 5 | 5 | 0.72 (n = 6) |
| B asym, c or k > 0 | 62 | 13 | 46 | 8 | 8 | 0.59 (n = 13) |
| B asym, c = k = 0 | 11 | 3 | 7 | 2 | 2 | 0.55 (n = 3) |

Predictions:
- P1 (sym: M1 gap 0), partly holds. No symmetric cell has a positive M1 gap (0/36) and the early share is 0 in all
  30 cells with a positive bar gap. The M1 gap is certified zero in 29/36; in the other 7 it is unresolved within
  the bracket.
- P2 (evidence-free promotion ⇒ M1 gap > 0), holds in 23/23.
- P3 (asym/boundary early share ≥ 0.7), fails in part.
  - It holds in Part A: 0.73 asym and 0.72 boundary.
  - It fails on the Part B asymmetric chains: 0.59 with costs and 0.55 without, n = 13 and 3.
  - Pooled over the 32 asym/boundary cells with a positive bar gap, the mean is 0.65 < 0.7.
  - The dev figure of 0.74–1.0 overstated the early-promotion share on asymmetric chains. Latest-win accounts for
    roughly 40% there.
- P4 (asym: BAR1 gap zero in a majority), holds pooled (65/97) and in Part B (46/62, 7/11). Part A is exactly half
  (12/24), so it is not a majority.

Reading:
- On symmetric chains, the evidence-bar price is the latest-win requirement alone. This holds with positive costs
  as well.
- On asymmetric and boundary chains, the bar is free in most cells. Where it costs something, early promotion is
  the larger part, about 0.55–0.73 of the gap, below the dev estimate.
- Forbidding evidence-free promotion always costs something when RB-DP uses it.
Status: 6.20 [x] (P1 partial, P2 hold with positive costs); 6.21 [x], with P3 failing and recorded as failing.
