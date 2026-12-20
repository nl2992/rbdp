# R07: WP4.2 Panel 2 (matched accuracy), registered 2026-12-20 before any run

## Grid
- T ∈ {16, 32, 64, 128}, B ∈ {2, 4, 6, 8}, α = 0.1.
- Symmetric chains η ∈ {0.1, 0.5, 0.75}, e0 = 0.2, e1 = 0.8; c = k = 0; adaptive null; G = 201.
- 48 cells. α = 0.05 and K ∈ {3, 4} states are left to Panel 3, because Panel 2 shares the laptop with R05.

## Solvers (fresh subprocess each, one BLAS thread)
1. dense lattice and sparse lattice (as in R06).
2. grid-K: uniform risk grid with K ∈ {10, 50} cells per α.
3. refine: an adaptively refined uniform grid. Solve with K = 2, 4, 8, … (doubling) and stop at the first K with
   U − L ≤ 1e-3, or at K = 64. Time and peak memory are summed (time) or maxed (memory) over the sequence. This is
   the natural "refine until certified" baseline that does not know the lattice.
4. LP (sequence-form, exact beliefs): only at T = 16. Beyond that its tree is out of reach, so it is recorded as not
   run.
5. B0: dense with B = 0, used only to compute the VOI denominator, VOI = V(B=0) − V.

## Caps
600 s per solve and 2 GB peak RSS per child, polled with psutil every 0.2 s. A breach kills the child and is recorded
as "timeout" or "memory". Kept, not retried.

## Metrics (fixed now)
For each solve: wall time, peak RSS, U, L, U − L, risk − α. Two derived quantities:
- relative VOI loss, (U_solver − U_ref)/VOI, where U_ref is the sparse solver's U whenever its U − L ≤ 1e-9;
- time and memory to reach U − L ≤ 1e-2 and ≤ 1e-3, from the refine sequence and the lattice solvers.
Decision rule as in the tracker. "Grids win" means a grid reaches U − L ≤ 1e-3 in less time than the sparse solver
on a majority of cells.

Output: `results/icml_extension/wp4_panel2.jsonl`.

## Amendment (2026-12-20, after 15 rows, before any analysis)
psutil polling every 0.2 s misses solves shorter than the poll interval (a B0 row recorded 0.5 MB). Peak memory is now
max(polled RSS, the child's own ru_maxrss). The memory cap still uses the polled value. The 15 rows of the first
start are kept in `wp4_panel2_aborted_rss_poll.jsonl` and the run restarted from scratch.
