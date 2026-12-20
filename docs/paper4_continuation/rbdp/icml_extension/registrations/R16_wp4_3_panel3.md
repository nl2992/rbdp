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

## Outcome (2026-12-20)
16 solves: 13 ok, 2 timeouts and 1 memory failure. All three failures are kept. Every solved policy has adaptive
risk exactly α.

Times are for the persistent chain (η = 0.1) / the anti-persistent chain (η = 0.75), at G = 201:

| B | T = 128 | T = 256 |
|---|---|---|
| 8 | 22 s, 283 MB / 5 s, 100 MB | 42 s, 333 MB / 7 s, 138 MB |
| 12 | 182 s, 1.36 GB / 57 s, 827 MB | 329 s, 1.91 GB / 37 s, 575 MB |
| 16 | timeout (3,600 s, 2.88 GB) / 370 s, 2.65 GB | timeout (2.88 GB) / memory (3.1 GB at 312 s) |

- Envelope under 1 h and 3 GB on this machine:
  - Persistent chain: B ≤ 12 at T ≤ 256.
  - Anti-persistent chain: B ≤ 16 at T = 128, and B ≤ 12 at T = 256.
- Time roughly doubles from T = 128 to T = 256 on the persistent chain, consistent with linear growth in T. Memory
  grows about 5–7× from B = 8 to B = 12.
- U − L at G = 201 reaches 3.8e-3, 2.1e-3 and 5.5e-3 on the persistent chain, and stays ≤ 2.7e-4 on the
  anti-persistent one.
- At G = 401 (B = 8), U − L falls from 3.8e-3 to 1.8e-3 at T = 128 and from 3.5e-4 to 2.3e-4 at T = 256, and is
  unchanged on the anti-persistent chain. The residual gap is belief-grid error, as R07 concluded.

Reading: the paper's statement that B = 16 cells take "5 to 70 minutes" fits. Here one B = 16 cell finished in about
6 minutes and two hit the 60-minute cap. Memory, not time, is the binding limit at B = 16, T = 256.
Status: 4.3 [x].
