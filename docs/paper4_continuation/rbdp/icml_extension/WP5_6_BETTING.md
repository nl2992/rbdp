# WP5.6: adaptive betting schedules (2026-12-20, analysis of R08 results; no new run)

R08's 42 calibrated contemporary variants contain the adaptive-betting e-processes:
- HZ: growth-optimal bet using the fitted HMM's one-step prediction.
- WSR-aG and WSR-PE: aGRAPA and predictable plug-in bets, inside the WSR family.
- The CR confidence-sequence family and SMT.
Each is run on the front, hmm and opt query schedules, with calibration to exact adaptive risk ≤ α. R08 stored the
best safe cost per family per cell (`fam`). The individual variants were not stored, so WSR-aG and WSR-PE cannot be
separated here.

Family price (best family cost − V_A) / VOI_A on the 18 R08 cells with results:

| cell | HZ | CR | WSR | SMT |
|---|---|---|---|---|
| η = 0.1 (persistent) | 0.017 | 0.017 | 0.017 | 0.144 |
| η = 0.25 (persistent) | 0.035 | 0 | 0 | 0.107 |
| η = 0.5 (independent, VOI = 0) | 0 | 0 | 0 | 0 |
| η = 9/10 | 0.192 | 0.051 | 0.051 | 0.095 |
| the other 14 cells (η = 2/3 or 3/4, all variations) | 0 | 0 | 0 | 0 |

Reading:
- On anti-persistent chains with η ≤ 3/4, every family's best calibrated variant reaches RB-DP's value. With the
  opt schedule (a cost-optimal query controller and the statistic as gate), the choice of betting rule does not
  matter there.
- The families separate at the edges. At η = 9/10 the adaptive WSR bets and CR come within 5.1% of VOI, while HZ's
  model-based bet loses 19% and SMT 9.5%. At η = 0.25, CR and WSR are exact and HZ loses 3.5%.
- No family closes the 1.7% gap at η = 0.1.
- So adaptive betting helps against the model-based growth-optimal bet on the most anti-persistent chain, and is
  never worse than it in these cells.

Scope: family-level results only; the α = 0.2 cell is missing because of R08's KeyError, kept as an error.
Status: 5.6 [x] at family level.
