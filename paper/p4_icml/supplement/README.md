# RB-DP code supplement (anonymised)

Exact risk-budget dynamic programme for causal-null-safe promotion, with the tests, the exact-rational constant audits
and the experiment scripts behind the paper's tables.

```
src/shiftlab/paper4/   risk_budget_dp.py (reference solver, delay 1), risk_budget_dp_fast.py (vectorised),
                       risk_budget_dp_d2.py (delay 2), frontier_cuts*.py (certified exact reference),
                       risk_budget_dp_sparse.py (vertex-list solver, large B), risk_budget_dp_evidence.py
                       (evidence-constrained programme, Theorem 5 / App. F)
src/shiftlab/dive/     game and regime-model definitions used by the reference
theory_C/gamma_lib.py  exact premium cells used by the tests
tests/                 158 tests: sandwich [L, U] against the exact reference, fast-vs-reference agreement, delay 2,
                       sparse-vs-dense agreement, evidence programme vs independent strategy-tree LP (exact_lp.py)
audits/                leaf_certificate.py: exact rational certificate for Theorem 3(3), B = 3-6 (constant_audit.py, b4_/b5_constant_audit.py: earlier, looser enumerations for B = 3, 4, 5)
experiments/rbdp/      experiment and analysis scripts, grouped by study
experiments/figures/   figure scripts
```

Run the tests (about 3 minutes):

```
pip install numpy scipy pytest
PYTHONPATH=src:theory_C OPENBLAS_NUM_THREADS=1 python -m pytest tests -q
```

Run an audit: `python audits/leaf_certificate.py` (output committed beside it as `*.txt`).

The experiment scripts read result and data paths from the full repository layout; they are included for inspection and
for the exact procedures, not as a self-contained rerun of the real-data panel.

## Script behind each table and figure

Tables with no numbers (positioning and specification tables) are not listed.

| Item | Script |
|---|---|
| Main-text comparison table | `experiments/rbdp/phase13/summarize_stage4.py`, `experiments/rbdp/phase13/summarize.py` |
| Table 2 | `experiments/rbdp/phase13/two_price.py` |
| Table 3 | `experiments/rbdp/phase15/realscale.py`, `experiments/rbdp/phase15/analyze.py` |
| Table 4 | `experiments/rbdp/e2e3_run.py`, `experiments/rbdp/e2e3_report.py` |
| Table 5 | `experiments/rbdp/e4_baselines.py`, `experiments/rbdp/analyze_e4.py` |
| Table 6 | `experiments/rbdp/e2e3_run.py`, `experiments/rbdp/e2e3_report.py` |
| Table 7 | `experiments/rbdp/real_data/run_phase8.py`, `experiments/rbdp/real_data/run_phase9.py` |
| Table 9 | `experiments/rbdp/kstate/run_derandomise.py` |
| Table 10 | `audits/leaf_certificate.py` |
| Table 11 | `experiments/rbdp/phase15/synthetic.py` |
| Table 12 | `experiments/rbdp/evidence_ablation/summarize.py` |
| Table 13 | `experiments/rbdp/evidence_ablation/multiplicity.py`, `experiments/rbdp/evidence_ablation/masked_comparators.py` |
| Table 18 | `experiments/rbdp/kstate/make_kstate_table.py` |
| Table 21 | `experiments/rbdp/baselines/run_betting.py` |
| Table 22 | `experiments/rbdp/evidence_gap/post_ablation.py` |
| Table 23 | `experiments/rbdp/misspec/run_misspec_mix.py` |
| Table 24 | `experiments/rbdp/sparse/profile_envelope.py` |
| Table 25 | `experiments/rbdp/sparse/run_premium_largeB.py` |
| Table 26 | `experiments/rbdp/phase13/summarize.py` |
| Table 27 | `experiments/rbdp/phase13/summarize_stage4.py`, `experiments/rbdp/phase13/primary_stats.py` |
| Table 28 | `experiments/rbdp/real_data/run_phase12_cluster.py` |
| Table 29 | `experiments/rbdp/real_data/run_phase12_robust.py`, `experiments/rbdp/real_data/run_phase12_summary.py` |
| Figure 1 | `experiments/figures/fig_two_prices.py` |
| Figure 2 | `experiments/figures/compose_overview.py` |
| Figure 3 | `experiments/figures/fig_gap.py` |
| Figure 4 | `experiments/figures/fig_realscale.py` (reads the output of `experiments/rbdp/phase15/realscale.py`) |
| Figure 5 | `experiments/figures/fig_split.py` |
| Figure 6 | `experiments/figures/fig_lattice.py` |
| Figure 7 | `experiments/figures/fig_bites.py` |
| Figure 8 | `experiments/figures/fig_premium.py` |
| Figure 9 | `experiments/figures/compose_screen.py` |
| Figure 10 | `experiments/rbdp/evidence_gap/fig_stake1_gap.py` |
| Figure 11 | `experiments/figures/fig_scaling_regimes.py` |
| Figure 12 | `experiments/figures/fig_scaling_regimes.py` |
