# RB-DP ICML extension: open to-dos (2026-12-20, 23:54 UTC)

Repo `rbdp-v3`, branch `research/icml-structural-extension` (local commits only, nothing pushed).
Tracker: `docs/paper4_continuation/rbdp/ICML_EXTENSION_TRACKER.md`. Registrations: `icml_extension/registrations/`.
Every item below says who or what it waits on.

## A. Needs you now

### A1. Phase 15 Colab runs
- Plan C: finished and committed to `results/phase15/colab_scaling_C.jsonl` (done).
- Plan A: restarted by you. When it finishes, download `colab_scaling.jsonl` into `~/Downloads` (too big for the Drive connector).
- Plan B (`colab_scaling_B.jsonl`) is empty. Say whether it should run at all.
- Drive check at 23:54 UTC: Plan A's saved file is 8,944,769 bytes, last modified at 01:56 UTC. The restart has no newer saved output in this folder. Plan B is still zero bytes.

### A2. Remaining WP9 items
- 9.5 Put a validated separation theorem in the body. The hold is lifted: the author reports the human proof check (A4) done, 2026-12-21. It is a manuscript edit, so it needs the author's approval (with 7.1).
- 9.10 done (subagents). Left from the audits:
  - `tab:realscale`: replaced 2026-12-22 by the two complete sub-grids (B<=6 x four T, 81 datasets; B<=8 x T<=128, 98) with the fitted-headroom >= 1% subset and complement (`results/phase15/realscale.json`, `phase15/realscale.py`), plus Figure `fig:realscale` in the body. (256,8) has 9 datasets only, so the registered primary grid stays incomplete. Open: registration date of the headroom rule (TODO comments in main.tex).
  - Proofs: human check done (author, 2026-12-21).
- Done: 9.2-9.4 (body), 9.6 and 9.7 (appendix figures), 9.8. The main body is still 8 pages.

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

### A4. Independent proof review (tracker 3.15) DONE: author reports the human check complete, 2026-12-21
Self-derived proofs stay [~] until someone other than me checks them. Hand a reviewer these files, in priority
order:
1. `icml_extension/WP3_4_LATTICE_AUDIT.md`: dyadic lattice theorem (3.4) and rational caps (3.5).
2. `icml_extension/WP3_1_2_REDUCTION_AUDIT.md`: risk recursion and state sufficiency (3.1, 3.2).
3. `icml_extension/WP3_3_CONVEX_AUDIT.md`, `WP3_6_8_BOUNDS_AUDIT.md`, `WP3_9_SUPERMART_AUDIT.md`,
   `WP3_10_EVIDENCE_AUDIT.md` (3.3, 3.6–3.10).
4. `icml_extension/WP6_1_DERIVATION.md` and `WP6B_HIERARCHY.md`: evidence separation and comparator hierarchy
   (6.1–6.4, 6.9–6.14).
5. WP2 (2.3, 2.4, 2.9, 2.10) and WP7 (7.1–7.19) self-derived results.

## D. Mine to do when Phase 15 finishes (after A1)
1. Download both files to `docs/paper4_continuation/rbdp/results/phase15/` on `main`.
2. Run the frozen `analyze.py`. Do not change it.
3. Done 2026-12-22: `tab:realscale` and `fig:realscale` filled from `results/phase15/realscale.json` (two complete sub-grids). Close tracker 8.6.
4. Rebuild the PDF and check the 8-page limit.

## E. Open items with no action possible until A2 or A4
- 6.19 early-promotion against later-acquisition decomposition (`WP6C_DECOMPOSITION.md`): dev evidence only. It
  needs a registered fresh run if 9.5 uses it.
- 8.7 misspecification: covered by the existing app:misspec and tab:robust. No new run is planned unless you want
  one.
- 7.1–7.5 multi-step K-outcome programme: not run. It is a candidate direction only.

## Done today (for reference)
- WP6.16 closed (R23, amendment 2; `results/evidence_ablation/SUMMARY_R23.md`). RB-DP does not lead CR at B = 8.
- WP1.3, 3.13, 3.14, 4.4–4.11, 5.6, 5.7, 5.8, 5.11–5.14, 6.17, 6.18 and 9.9.
- Paper fixes for findings 1, 2, 3 and 5 (`8f217ac`).
- Runs R05, R09b, R20, R21 and R22 have outcomes recorded in their registrations.
