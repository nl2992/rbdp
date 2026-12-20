# RB-DP ICML extension: open to-dos (2026-12-20, 22:45 UTC)

Repo `rbdp-v3`, branch `research/icml-structural-extension` (local commits only, nothing pushed).
Tracker: `docs/paper4_continuation/rbdp/ICML_EXTENSION_TRACKER.md`. Registrations: `icml_extension/registrations/`.
Every item below says who or what it waits on.

## A. Needs you now

### A1. Phase 15 Colab runs
- Plan C: finished and committed to `results/phase15/colab_scaling_C.jsonl` (done).
- Plan A: restarted by you. When it finishes, download `colab_scaling.jsonl` into `~/Downloads` (too big for the Drive connector).
- Plan C (`colab_scaling_C.jsonl`, Drive id `18eTz8-ZwsDSjEEuVNqJE51UdjHUxy7rS`): last write 21:29 UTC,
  1,564,205 bytes. Reconnect the runtime in the Plan C notebook and rerun the runner cell. It resumes from the rows
  already written.
- Plan A (`colab_scaling.jsonl`, id `1xDbKh_fpGTzLHVsGg0nOvzZQ_7CgQLjv`): last write 01:56 UTC, 8,944,769 bytes.
  Reconnect and rerun, or tell me to treat Plan A as final at its current rows.
- Plan B (`colab_scaling_B.jsonl`) is empty. Say whether it should run at all.

### A2. Decide the WP9 manuscript items (tracker 9.2–9.8, 9.10). None has been started.
- 9.2 Lead the paper with the exact risk representation and the two prices.
- 9.3 Put the moving-breakpoint counterexample in the main body.
- 9.4 Add a paragraph on why constrained-planning results do not imply the dyadic lattice.
- 9.5 Put a validated separation theorem in the body. Candidate: the finite-horizon lower bound from WP6 (6.7).
- 9.6 Add a scalability figure. Data exists: R06/R07/R16 panels and R21 breakpoint counts.
- 9.7 Add a regime map. Data exists: R08 + R20 + R09b; all four classes are now reached.
- 9.8 Mark synthetic against real results throughout.
- 9.10 Three reviewer audits (math, empirical, novelty): run them as subagents, or get external readers.
- Constraint: the main body stays at 8 pages (page 9 must start with "Impact Statement").

### A3. Wording and citation decisions you passed over (I won't ask again unless you raise them)
- Intro phrase "most of all under strong dependence". R09b now supports it at η = 9/10 for B ≤ 6, but not at
  η = 3/4. Options: keep it, or qualify it to "under strong anti-persistence".
- Cite two uncited related papers from the WP1.3 sweep, or not:
  - arXiv 2501.13187, one-sided sequential testing of Markov chains;
  - arXiv 2503.10966, sequential policy comparison with near-optimal stopping.
- Number-check finding 4: the app:grid medians use the upper-middle convention. It is optional.
- R09 follow-up at B = 8, T = 128: both cells failed on memory (8 GB). Rerun on a bigger machine or leave them as
  failures.
- Bootstrap seeding in `evidence_ablation/summarize.py`. Seeding per comparison would stop new rows from shifting
  old intervals, but it changes every interval in tab:evrules and tab:evsame once.

### A4. Independent proof review (tracker 3.15, [U])
Self-derived proofs stay [~] until someone other than me checks them. Hand a reviewer these files, in priority
order:
1. `icml_extension/WP3_4_LATTICE_AUDIT.md`: dyadic lattice theorem (3.4) and rational caps (3.5).
2. `icml_extension/WP3_1_2_REDUCTION_AUDIT.md`: risk recursion and state sufficiency (3.1, 3.2).
3. `icml_extension/WP3_3_CONVEX_AUDIT.md`, `WP3_6_8_BOUNDS_AUDIT.md`, `WP3_9_SUPERMART_AUDIT.md`,
   `WP3_10_EVIDENCE_AUDIT.md` (3.3, 3.6–3.10).
4. `icml_extension/WP6_1_DERIVATION.md` and `WP6B_HIERARCHY.md`: evidence separation and comparator hierarchy
   (6.1–6.4, 6.9–6.14).
5. WP2 (2.3, 2.4, 2.9, 2.10) and WP7 (7.1–7.19) self-derived results.

## B. Running now (no action needed)

### B1. R23: label rule (E1) on every method at B = 8, T = 128 (tracker 6.16)
- Registration `R23_wp6_16_b8.md` (amended: E1 only; W1 at B = 8 dropped by your decision).
- 13 of 63 tasks done, no errors, 10–16 min per task. Expected to finish in roughly 9–13 h.
- Log: `/private/tmp/claude-501/s/626416580872/r23.log`. Rows are appended to `results/evidence_ablation/stageB.jsonl`.

## C. Mine to do when B1 finishes
1. Run `summarize.py` and save the output as `SUMMARY_R23.md` / `summary_R23.json`. Restore the paper-source
   `SUMMARY.md` and `summary.json`, and check that their first-1,339-row reproduction still holds.
2. Report RB-DP minus CR, WSR, SMT, best and mSPRT under E1 at (128, 8, 0.1) and (128, 8, 0.05), on the 31/32
   datasets with stored rows, with dataset-clustered 95% intervals. Write the outcome into R23 and close 6.16.
3. Update the tracker log and CLAIMS.md, and commit.

## D. Mine to do when Phase 15 finishes (after A1)
1. Download both files to `docs/paper4_continuation/rbdp/results/phase15/` on `main`.
2. Run the frozen `analyze.py`. Do not change it.
3. Fill `tab:realscale` (B ≤ 8 only), marking partial cells as partial. Close tracker 8.6.
4. Rebuild the PDF and check the 8-page limit.

## E. Open items with no action possible until A2 or A4
- 6.19 early-promotion against later-acquisition decomposition (`WP6C_DECOMPOSITION.md`): dev evidence only. It
  needs a registered fresh run if 9.5 uses it.
- 8.7 misspecification: covered by the existing app:misspec and tab:robust. No new run is planned unless you want
  one.
- 7.1–7.5 multi-step K-outcome programme: not run. It is a candidate direction only.

## Done today (for reference)
- WP1.3, 3.13, 3.14, 4.4–4.11, 5.6, 5.7, 5.8, 5.11–5.14, 6.17, 6.18 and 9.9.
- Paper fixes for findings 1, 2, 3 and 5 (`8f217ac`).
- Runs R05, R09b, R20, R21 and R22 have outcomes recorded in their registrations.
