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

## Outcome (2026-12-20)
- 59 distinct cells. R07 and R16 overlap at T = 128, B = 8, G = 201, so there are 59 rather than 61.
- 58 ok. In every one, U and L reproduce R07/R16 exactly (max |ΔU| = max |ΔL| = 0).
- One failure, kept: B = 16, T = 128, η = 3/4 hit the 3 GB cap (3,073 MB). R16 solved this cell at 2.65 GB, so it sits
  at the cap boundary.

Retained breakpoints (max_vertices) per belief row. The count is identical across T in every (η, B) pair; at B = 8 it
varies only with G:

| B | n_w | η = 0.1 (persistent) | η = 0.5 | η = 3/4 |
|---|---|---|---|---|
| 2 | 41 | 5 | 2 | 2 |
| 4 | 161 | 14 | 2 | 2 |
| 6 | 641 | 42 | 2 | 2 |
| 8 | 2,561 | 115–122 | 2 | 2–3 |
| 12 | 40,961 | 950 | (not in grid) | 8 |

Reading:
- On the persistent chain, the retained share falls from 12% of the lattice (B = 2) to 2.3% (B = 12). Retained
  breakpoints grow roughly as n_w^0.76 (fit from B = 2 to B = 12).
- On the independent and anti-persistent chains, the risk value is almost linear in the risk budget: 2–8 breakpoints.
- The number of states grows about linearly in T: 659 → 14,689 → 118,591 at T = 128, for B = 2, 8, 12 on η = 0.1.
- B = 12, T = 256, η = 0.1 took 352 s and 976 MB.
- The dense solver stores all n_w points per belief row and holds the full grid of states; it fails at B = 8 (R07).
  The sparse solver stores max_vertices per row, and that is where its memory advantage comes from.
Status: WP4.4–4.11 [x] for breakpoint and state counts on these grids.
