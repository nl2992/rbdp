# Grid registrations (WP0.6)

Before any new experimental grid runs, commit a file `YYYY-MM-DD_<wp>_<name>.json` here with:

- `purpose`: the claim ID(s) from `../CLAIMS.md` it tests and the WP task IDs.
- `grid`: every parameter and its values; the exact list of cells if the grid is not a full product.
- `seeds`: all random seeds (must differ from those in `../DEV_EVIDENCE.md`).
- `solvers` and their settings; `timeout_s` and `memory_gb` per cell.
- `estimands`: which of Γ, Δ_G, ρ_G, timings, brackets; whether V_G is a class optimum or a searched comparator.
- `decision_rule`: what result supports, weakens or refutes the claim, including the certification rule
  L_G − U_A > 0 where relevant.
- `output`: the results file path.

The registration commit must precede the first result line in git history. Every cell is reported, including
timeouts, memory failures and unfavourable results. A changed grid is a new registration, not an edit.
