"""Split the price of safety Gamma = V_A - V_I using the composite i.i.d. class {constant p in [0, 1/2]}.

V_I: constraint under the single boundary law p = 1/2 (as in the paper's i.i.d. problem).
V_C: constraint under every constant p on a grid {0, 1/200, ..., 1/2}; a grid gives a slight LOWER bound on V_C.
V_A: constraint under the adaptive null (sequence-form dual LP, check_b_lp.py).
V_I <= V_C <= V_A, so Gamma = (V_C - V_I) [unknown constant bias] + (V_A - V_C) [history dependence].
Cells: symmetric anti-persistent chains eta in {2/3, 3/4, 9/10}, e0 = 1/10, e1 = 9/10, alpha = 1/10, c = k = 0.
Output: docs/paper4_continuation/rbdp/results/composite_iid_v1.json
"""
import json
import pathlib
import sys
from fractions import Fraction as F

here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import check_b_lp as m  # noqa: E402
from common import Cell  # noqa: E402

out = pathlib.Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/composite_iid_v1.json"
rows = []
for eta in (F(2, 3), F(3, 4), F(9, 10)):
    for B in (1, 2, 3, 4):
        T = 8 if B <= 3 else 7
        cell = Cell(T, B, eta, eta, F(1, 10), F(9, 10), alpha=F(1, 10))
        tree = m.Tree(cell)
        V_I, _ = m.solve_lp(tree, [m.risk_coeff_for_null(tree, lambda st: F(1, 2))], cell.alpha)
        V_A, _ = m.solve_lp(tree, None, cell.alpha, dual=m.null_sequence_form(tree, cell))
        V_C, _ = m.solve_lp(tree, [m.risk_coeff_for_null(tree, lambda st, p=F(i, 200): p) for i in range(101)],
                            cell.alpha)
        G = V_A - V_I
        r = dict(eta=str(eta), T=T, B=B, V_I=V_I, V_C=V_C, V_A=V_A, Gamma=G, bias=V_C - V_I, history=V_A - V_C,
                 history_share=(V_A - V_C) / G if G > 1e-9 else None)
        rows.append(r)
        print(r, flush=True)
out.write_text(json.dumps(rows, indent=1))
