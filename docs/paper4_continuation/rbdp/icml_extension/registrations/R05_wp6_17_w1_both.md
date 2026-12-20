# R05: WP6.17 "at least one observed win" imposed on RB-DP and every comparator

Registered 2026-12-20, before any run.

## Why
6.15 reproduced the evidence ablation byte-for-byte (summary.json, SUMMARY.md) and all 28 cells of `tab:evrules`.
6.16 (E1 on both sides) is complete for B ≤ 6, and for B = 8 only for mSPRT and P5r, as already stated in the paper.
6.17 (W1 on both sides) exists only at (T, B, α) = (32, 4, 0.1) for HZ, CR, WSR, SMT and "best"; at T ≥ 64 only
mSPRT has W1 head-to-head rows, and P5r has none anywhere.

## Run
`scripts/paper4_continuation/rbdp/evidence_ablation/masked_comparators.py --jobs=W1@T:1,W1@T:2,W1@T:3,W1@T:4,W1@H:3
--workers=1`, appending to `results/evidence_ablation/stageB.jsonl`. The code, seeds, calibration and fitted-cost
selection are unchanged from Stage B (the LW runs used the same entry point). The configurations are 1–4 =
(64, 6, 0.1), (64, 6, 0.05), (128, 6, 0.1), (128, 6, 0.05); HZ only at (128, 6, 0.1), mirroring LW. One worker,
because only about 3.4 GB of memory is free on the laptop.
Estimated cost: about 400 T-part tasks at a median 33 s plus about 40 H-part tasks at a median 131 s.

## Analysis (fixed now)
Rerun `evidence_ablation/summarize.py`; report the W1 head-to-head RB-DP-minus-comparator means with
dataset-clustered 95% intervals for every comparator and configuration. "Gap persists" (6.18) means RB-DP's mean is
below the comparator's. A comparator below RB-DP is reported as such. Tasks with status "no full window" or errors
are listed with their counts.
