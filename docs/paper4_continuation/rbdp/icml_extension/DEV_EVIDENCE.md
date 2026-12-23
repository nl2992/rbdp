# Development evidence (WP0.5)

Everything below has already been examined while the paper was written. It is **development evidence**: it may
motivate hypotheses, choose parameter regions and debug code, but a new claim in the extension cannot rest on it
alone. Confirmatory evidence must come from a grid registered in `registrations/` before it runs, or from a proof.

## Synthetic configurations already examined

- Symmetric anti-persistent chains η ∈ {2/3, 3/4, 9/10}, persistent η = 1/4, asymmetric (1/4, 3/4); e = 1/10,
  prior 1/2; T up to 256; B up to 16 (E1–E4, E2/E3 premium curves, `tab:e3`, `tab:e4`, `tab:largeB`).
- K = 3, 4 regime premium cells (`R/kstate_premium_v{1,2,3}.jsonl`).
- Misspecification grids (`R/misspec_*`).
- Proof stress runs, seed 20261114 and 20261127 (`R/proof_stress_v1.json`, `app:stress`, `app:grid`).
- Evidence-gap sweeps (`S/evidence_gap/`, `S/evidence_gap_v2/results/`), stake-1 grid
  (`R/phase15/stake1_scaling.jsonl`, all 72 cells).
- Lattice-assumption counterexamples (`R/lattice_assumptions.json`).
- 528 cross-domain fitted-model settings (`R/phase13/two_price.json`).

## Datasets already examined

- The 114-dataset promotion inventory and its held-out replays (Phases 8–15), including every (T, B) cell run in
  Stage 4, Stage 5, Phase 14 and Phase 15 (laptop and Colab plans A and C).
- The 44 structured streams of the panel (`REAL_CHAINS.md`, Phases 4b–9).

## Implications

- WP8 validation must use fit-period information only and pre-registered predictions; datasets in the inventory are
  development data for any new mechanism claim unless the prediction is registered before their held-out halves are
  re-examined for it.
- WP4, WP5 and WP7 grids must be registered with seeds that differ from those above.
