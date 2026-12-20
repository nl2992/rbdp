# R16: WP4.3 Panel 3 (envelope), registered 2026-12-20 before any run

## Cells
- T ∈ {128, 256}, B ∈ {8, 12, 16}, η ∈ {0.1, 0.75}; e0 = 0.2, e1 = 0.8; α = 0.1; c = k = 0; adaptive null.
- 12 (T, B, η) cells.
- Sparse lattice solver at G = 201 on all 12.
- Sparse at G = 401 on the 4 cells with B = 8, to measure how the belief grid drives U − L. R07 attributed its
  residual U − L to the belief grid.
- Not run: dense, grids, LP. R07 already shows them failing or uncertified at B = 8, T ≤ 128.

## Caps
3,600 s and 3 GB peak RSS per solve (R05 shares the machine; about 3.3 GB free). Failures are kept.

## Metrics
Wall time, peak RSS, U, L, U − L, and risk − α. "Envelope" is the largest (T, B) solved within the caps for each η,
reported as is.

Runner: `wp4_panel3.py` (the R07 child and cap logic). Output: `results/icml_extension/wp4_panel3.jsonl`.
