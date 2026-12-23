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

## Outcome (2026-12-20)
All 48 cells finished. Scored by `wp4_panel2_score.py`; output in `results/icml_extension/wp4_panel2_score.json`.

The first scoring pass keyed refine rows by their final K and so found no time-to-accuracy rows. The lookup was
fixed; the change is in the script.

Status counts:
- sparse: 48/48 ok.
- dense: 42 ok, 5 memory, 1 timeout. All 6 failures are at T = 128, B = 8 or T = 16–64 with B = 8.
- grid K = 10 and K = 50: 48/48 ok.
- LP at T = 16: 6 ok and 6 memory, at B ≥ 6.
- refine: 47 ok, 1 memory.

The 16 cells with η = 0.5 have no value of information. Every method is trivially exact there, refine stops at K = 2,
and these cells are reported apart.

Results on the 32 non-trivial cells:

| | sparse lattice | refine (K = 2 → 64) | grid K = 50 |
|---|---|---|---|
| U − L ≤ 1e-3 | 30 / 32 | 0 / 32 | n/a |
| U − L ≤ 1e-2 | 32 / 32 | 1 / 32 | n/a |
| median final U − L | ≤ 1e-4 | 0.084 | n/a |
| median time | 0.97 s | 64 s | n/a |
| max peak memory | 324 MB | 1.76 GB (+1 memory failure) | 1.47 GB |
| max relative VOI loss vs sparse U | 0 (reference) | 3.2e-5 | 3.9e-4 (13 cells > 1e-9) |

Other numbers:
- The LP agrees with the sparse U to 1.8e-15 wherever it ran.
- The lattice solvers' U − L is no longer at rounding level, as it was in R06 at T ≤ 16. It reaches 2.3e-4 at
  (64, 4, 0.1), 1.2e-3 at (64, 6, 0.1) and 3.8e-3 at (128, 8, 0.1). Dense and sparse agree, so this is the
  belief-grid interpolation at G = 201, not the risk lattice.
- The grids' policies now lose some value. Grid K = 10 loses up to 0.22% of the VOI in 12 cells.

Decision rule: "grids win" is false. Refine beat the sparse solver only on the 16 zero-VOI cells, and nowhere
reached U − L ≤ 1e-3 on a cell with something at stake.

Reading: at T ≤ 128 and B ≤ 8 the lattice solver certifies to 1e-3 in 30 of 32 cells, in under a second at the
median. A uniform grid refined to 64 cells per α leaves a median gap of 0.08 after a minute and loses a little
value. This is the "much faster for matched accuracy" case, so a computational headline is supported, stated as
certification time at matched accuracy. The two cells above 1e-3 are belief-grid limited; a larger G is the lever
there.
