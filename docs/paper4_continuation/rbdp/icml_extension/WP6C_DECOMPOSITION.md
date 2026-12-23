# WP6.19–6.21: where the evidence-bar price comes from (2026-12-20)

Data: the 300 stored adversarial cells of `evidence_gap_v2/results/counterexamples.jsonl` (development evidence;
certified brackets from the production solver). Cells with VOI = 0 are dropped (nothing to lose), leaving 192.
Script `icml_extension/wp6c_decompose.py`; output `results/icml_extension/wp6c_decompose.json`.
Decomposition: Δ_BAR1 = Δ_M1 + (Δ_BAR1 − Δ_M1). Δ_M1 is the price of forbidding promotion before any label (early
promotion). The remainder is the extra price of requiring the latest label to be a win (no promotion after a loss).

| Chain, costs | Cells | BAR1 gap > 0 | BAR1 gap = 0 | M1 gap > 0 | Early-promotion share of the BAR1 gap (mean / median) |
|---|---|---|---|---|---|
| symmetric, c = k = 0 | 38 | 35 | 2 | 0 | 0 / 0 |
| symmetric, c or k > 0 | 59 | 48 | 8 | 0 | 0 / 0 |
| boundary, c = k = 0 | 8 | 4 | 4 | 4 | 1.00 / 1.00 |
| boundary, c or k > 0 | 35 | 14 | 21 | 13 | 0.75 / 0.94 |
| asymmetric, c = k = 0 | 4 | 0 | 4 | 0 | n/a |
| asymmetric, c or k > 0 | 48 | 13 | 34 | 11 | 0.74 / 0.91 |

Findings:

1. **Two mechanisms, chain-dependent (6.19).** On symmetric anti-persistent chains the whole evidence-bar price is
   the latest-win part: RB-DP never promotes before a label there (M1 gap 0 in 97 of 97 cells). It does promote right
   after a loss, because on an anti-persistent chain a loss predicts that the regime flips in the challenger's
   favour. On boundary and asymmetric chains the price is mostly early promotion: three quarters of the gap on
   average, a median above 0.9.
2. **Early promotion predicts a positive M1 price exactly.** In every cell where RB-DP's unrestricted policy promotes
   before any label with positive probability (28 cells), the M1 gap is certified positive. In one further symmetric
   cell with positive cost, a positive evidence-free probability comes with a zero M1 gap; that is a tie between
   optimal policies.
3. **Costs and asymmetry (6.20, 6.21).** Positive c or k leave the symmetric picture unchanged: a positive gap in 48
   of 59 cells. On asymmetric chains the BAR1 gap is certified zero in 38 of 52 cells. A separation there needs the
   chain to make evidence-free promotion worthwhile, which happens when one regime is very persistent or the prior
   is extreme (the boundary group).
4. Consequence for the paper's claims: the evidence-bar separation is a statement about the chain. It is robust on
   symmetric anti-persistent chains, through the latest-win part, and present on asymmetric chains only where
   evidence-free promotion pays. This matches the counterexamples in WP6B_HIERARCHY.md (6.14).

Status: 6.19–6.21 analysed on development evidence. A fresh registered grid on asymmetric chains with c, k > 0 is
the remaining step if these findings go into the manuscript.
