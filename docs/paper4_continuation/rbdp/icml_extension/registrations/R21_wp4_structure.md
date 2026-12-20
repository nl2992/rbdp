# R21: WP4.4–4.11, retained breakpoints and state counts (registered 2026-12-20, before any run)

Panels 1–3 did not log the sparse solver's structural counts. This run re-solves the R07 (Panel 2) cells with the
sparse lattice solver and keeps those counts. U and L must reproduce R07; any difference is reported.

## Cells
- The 48 R07 cells: T ∈ {16, 32, 64, 128}, B ∈ {2, 4, 6, 8}, η ∈ {0.1, 0.5, 0.75}.
- e = 0.2/0.8, α = 0.1, G = 201, adaptive mode.
- Plus the 13 solved R16 (Panel 3) cells, at their G.
Caps: 600 s and 3 GB, using the R16 child-process runner.

## Metrics
n_w (risk-lattice size), max_vertices (largest number of breakpoints retained in any belief row), n_pre_nodes and
n_post_nodes (states), time, peak RSS, |U − U_R07| and |L − L_R07|.

## Reading
- The ratio max_vertices / n_w is the fraction of the risk lattice the sparse solver keeps.
- Report how max_vertices grows with B and T, against n_w = 10·2^B + 1.
Runner: `icml_extension/wp4_structure.py`. Output: `results/icml_extension/wp4_structure.jsonl`.
