# Post-promotion ablation (EVIDENCE_TODO 2.2)

RB-DP against the best calibrated stake-1 gate, symmetric anti-persistent chains, e = 1/10, alpha = 1/10, T = 32 and 64,
B = 2, 4, 6 (18 cells per rule). Script: scripts/paper4_continuation/rbdp/evidence_gap/post_ablation.py. Switching uses k = 0.1.

| rule | cells with gap > 1e-6 | gap: median (max) | share of RB-DP's VOI lost: median (range) |
|---|---|---|---|
| original | 18/18 | 0.0107 (0.2071) | 8% (4-25%) |
| irreversible | 16/18 | 0.0090 (0.0201) | 27% (0-59%) |
| no_query | 18/18 | 0.0216 (0.2521) | 45% (5-69%) |
| switching | 18/18 | 0.0082 (0.0476) | 18% (2-88%) |

irreversible: gap relative to the original rule, median 0.79, range -0.00 to 1.60.

no_query: gap relative to the original rule, median 2.12, range 0.64 to 5.32.

switching: gap relative to the original rule, median 0.68, range 0.18 to 1.13.

Largest L-U bracket: 3.8e-04. Not done: the irreversible rule on held-out data.
