"""Composite-i.i.d. split of Gamma on real fitted chains (small T). For each selected dataset's fitted HMM
(solver_params, rationalised to denominator <= 200) and T=8, B in {2,3}, alpha=0.1, c=0.01, k=0:
  V_I (boundary i.i.d.), V_C (every constant p in [0,1/2], grid 1/200), V_A (adaptive), by the sequence-form LP.
Datasets: the 12 most anti-persistent (smallest lam = 1-t01-t10) in the replay census plus the 4 most persistent.
Writes results/composite_iid_real_v1.json."""
import json, sys
from fractions import Fraction as F
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "review"))
import run_phase9 as p9  # noqa: E402
import check_b_lp as m  # noqa: E402
from common import Cell  # noqa: E402
recs = p9.census_ok()
fr = lambda x: F(x).limit_denominator(200)
rows = sorted(recs, key=lambda r: -(1 - r["solver_params"]["t01"] - r["solver_params"]["t10"]))  # most anti-persistent last
sel = rows[-12:] + rows[:4]
out = []
for r in sel:
    sp = r["solver_params"]
    for B in (2, 3):
        cell = Cell(8, B, fr(sp["t01"]), fr(sp["t10"]), fr(sp["e0"]), fr(sp["e1"]), prior=fr(sp["prior1"]), c=F(1, 100), alpha=F(1, 10))
        tree = m.Tree(cell)
        V_I = m.solve_lp(tree, [m.risk_coeff_for_null(tree, lambda st: F(1, 2))], cell.alpha)[0]
        V_A = m.solve_lp(tree, None, cell.alpha, dual=m.null_sequence_form(tree, cell))[0]
        V_C = m.solve_lp(tree, [m.risk_coeff_for_null(tree, lambda st, p=F(i, 200): p) for i in range(101)], cell.alpha)[0]
        G = V_A - V_I
        d = dict(id=r["id"], dep=1 - sp["t01"] - sp["t10"], B=B, V_I=V_I, V_C=V_C, V_A=V_A, Gamma=G,
                 history_share=(V_A - V_C) / G if G > 1e-9 else None)
        out.append(d); print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in d.items()}, flush=True)
(HERE.parents[3] / "docs/paper4_continuation/rbdp/results/composite_iid_real_v1.json").write_text(json.dumps(out, indent=1))
