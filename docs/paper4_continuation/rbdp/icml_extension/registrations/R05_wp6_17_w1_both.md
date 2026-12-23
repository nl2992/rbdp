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

## Outcome (2026-12-20)
- 500/500 tasks ran with no errors: 494 replayed. 6 were "no full window": FOREX gbpusd-hour and elec MT_038 at
  T = 128, B = 6, under both α, plus the HZ part at α = 0.1.
- The stageB.jsonl rows went from 1,339 to 1,839.
- `summarize.py` was rerun as registered. The output is kept as `SUMMARY_R05.md` and `summary_R05.json`.

### Bootstrap note
`summarize.py` draws every interval from one global random stream. The new W1 head-to-head cells consume extra
draws, which moves every later interval by Monte Carlo noise (up to 0.137 on the widest G intervals). Point estimates
do not move.
- The committed `SUMMARY.md` and `summary.json`, the source of the paper's Tables evrules and evsame, are left as
  they were.
- The first 1,339 rows of stageB.jsonl reproduce them byte-identically (checked).

### W1 imposed on both sides: RB-DP minus comparator, held-out cost, dataset-clustered 95% intervals

| (T, B, α) | HZ | CR | WSR | SMT | best | mSPRT |
|---|---|---|---|---|---|---|
| (32, 4, 0.1), existing | −0.011 [−0.060, 0.038] | −0.010 [−0.058, 0.038] | −0.020 [−0.068, 0.029] | −0.099 [−0.155, −0.042] | −0.012 [−0.061, 0.034] | −0.016 [−0.065, 0.035] |
| (64, 6, 0.1) | not run | −0.645 [−1.024, −0.329] | −0.059 [−0.238, 0.121] | −0.156 [−0.406, 0.049] | not run | −0.783 [−1.164, −0.437] |
| (64, 6, 0.05) | not run | −0.579 [−0.906, −0.291] | −0.586 [−0.921, −0.308] | −0.083 [−0.198, 0.013] | not run | −0.616 [−0.942, −0.338] |
| (128, 6, 0.1) | −1.294 [−2.356, −0.473] | −2.219 [−3.325, −1.227] | −0.351 [−0.925, 0.136] | −0.671 [−1.409, −0.070] | −0.597 [−1.190, −0.085] | −2.064 [−3.166, −1.060] |
| (128, 6, 0.05) | not run | −1.727 [−2.663, −0.923] | −1.668 [−2.613, −0.881] | −0.349 [−0.667, −0.032] | not run | −1.755 [−2.681, −0.973] |

Notes on the table:
- HZ and "best" were run only at (128, 6, 0.1), as registered, mirroring LW.
- P5r under W1 was not run anywhere: R05's job list did not include it.

Reading:
- RB-DP's mean is below every comparator's in all 24 comparisons.
- 15 of the 24 intervals exclude zero, all in RB-DP's favour. The intervals are marginal; no multiplicity correction
  was applied here.
- The advantage grows with T. At T = 32 only SMT is significant. At T = 128 it is significant for every comparator
  except WSR at α = 0.1.

Status:
- 6.17 [x] for B = 6 and the registered comparators. P5r and B = 8 are not run.
- 6.18 [x]: the gap persists when every method must see a win before promoting.
- 5.7 (matched evidence requirements) [x], same table.
