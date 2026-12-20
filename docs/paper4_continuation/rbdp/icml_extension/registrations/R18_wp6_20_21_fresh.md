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
