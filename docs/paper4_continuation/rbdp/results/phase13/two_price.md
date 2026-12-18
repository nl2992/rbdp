# Two-price decomposition, 528 cross-domain settings (fitted-model costs)

V_I = P5 i.i.d.-optimal cost; V_A = RB-DP; V_G = cheapest calibrated comparator with exact adaptive risk <= alpha. Units: one round's loss.

```json
{
 "n_settings": 528,
 "n_voi_positive": 528,
 "price_of_safety": {
  "median": 0.01830721287262982,
  "max": 0.3790746216189689,
  "n_zero": 180,
  "rel_voi_median": 0.09863918190842988,
  "rel_voi_max": 0.47141981225242635
 },
 "price_of_restriction": {
  "median": 1.4654943925052066e-14,
  "max": 0.09616953208433543,
  "n_strict": 134,
  "n_tied": 394,
  "rel_voi_median": 6.618878151210096e-14,
  "rel_voi_max": 0.07970238946168938
 },
 "normalised_gap_VG": {
  "median": 8.177479625238539e-14,
  "max": 0.08944506969155176,
  "note": "(V_G - V_A)/(C0 - V_A): share of RB-DP's achievable saving the best calibrated comparator leaves unrealised"
 },
 "restriction_exceeds_safety": 19,
 "restriction_greater_among_strict": 19
}
```


| B | T | settings | strictly cheaper RB-DP | mean safety price | mean restriction price | restriction > safety |
|---|---|---|---|---|---|---|
| 2 | 16 | 88 | 2 | 0.0136 | 0.0000 | 0 |
| 2 | 32 | 88 | 4 | 0.0129 | 0.0000 | 0 |
| 3 | 16 | 88 | 18 | 0.0351 | 0.0012 | 0 |
| 3 | 32 | 88 | 18 | 0.0528 | 0.0006 | 2 |
| 4 | 16 | 88 | 43 | 0.0601 | 0.0066 | 8 |
| 4 | 32 | 88 | 49 | 0.0877 | 0.0139 | 9 |
