# Supplementary experiments (not yet in the manuscript)

Cells: symmetric anti-persistent chains eta in {2/3, 3/4, 9/10}, e0=1/10, e1=9/10, alpha=1/10, c=k=0, T=8 (T=7 at B=4).
Scripts: scripts/paper4_continuation/rbdp/review/{composite_iid_decomposition.py, supplement_zero_label_and_grid.py}.

## 1. Composite i.i.d. decomposition of Gamma (results/composite_iid_v1.json)
Gamma = (V_C - V_I) [unknown constant bias] + (V_A - V_C) [history dependence]; share of Gamma owed to history:

| eta | B=1 | B=2 | B=3 | B=4 |
|---|---|---|---|---|
| 2/3 | 0% | 24% | 76% | 100% |
| 3/4 | 0% | 51% | 100% | 93% |
| 9/10 | 0% | 100% | 77% | 97% |

B=1 is all unknown bias; from B=3 history dependence is 76-100% of Gamma.

## 2. Finer p-grid (step 1/1000) for V_C at B=2,3
Matches the 1/200 grid to 6 digits in all six cells, so the grid does not drive the shares.

## 3. Zero-label benchmark
On these symmetric chains (prior 1/2) the best label-free safe policy equals never-promote, so all savings
C0 - V_A come from labels (label-free share 0% in all nine cells). Not computed on real data.

## Proposed next experiments (not run)
- Composite-i.i.d. share on one real-data fitted chain at small T (needs cell construction from fitted HMM).
- Coarse-grid vs lattice ablation at matched compute (exists partly: uniform-grid stress runs, Table in App. on dyadic grid).
- Label-cost c sensitivity on real replay (c in {0.01, 0.05, 0.2}).
- Complete the (T=256, B=8) cell on a larger-memory machine.
