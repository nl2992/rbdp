"""Supplements to composite_iid_decomposition.py (same cells).
(1) Finer p-grid (step 1/1000) for V_C on B=2,3 cells: checks the 1/200 grid result.
(2) Zero-label benchmark: C0 (never promote, alpha=0), V0 = optimum with B=0 (randomised promotion, no labels),
    V_A(B): share of RB-DP's savings C0 - V_A(B) obtainable without any label.
Output: docs/paper4_continuation/rbdp/results/supplement_zero_label_grid_v1.json
"""
import json, pathlib, sys
from fractions import Fraction as F
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import check_b_lp as m
from common import Cell
out = pathlib.Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/supplement_zero_label_grid_v1.json"
res = {"grid": [], "zero_label": []}
def VA(cell):
    tree = m.Tree(cell)
    return m.solve_lp(tree, None, cell.alpha, dual=m.null_sequence_form(tree, cell))[0] if cell.B else \
        m.solve_lp(tree, [m.risk_coeff_for_null(tree, lambda st: F(1, 2))], cell.alpha)[0]
for eta in (F(2, 3), F(3, 4), F(9, 10)):
    for B in (2, 3):
        cell = Cell(8, B, eta, eta, F(1, 10), F(9, 10), alpha=F(1, 10)); tree = m.Tree(cell)
        VC = m.solve_lp(tree, [m.risk_coeff_for_null(tree, lambda st, p=F(i, 1000): p) for i in range(501)], cell.alpha)[0]
        res["grid"].append(dict(eta=str(eta), B=B, V_C_fine=VC)); print(res["grid"][-1], flush=True)
for eta in (F(2, 3), F(3, 4), F(9, 10)):
    c0 = VA(Cell(8, 0, eta, eta, F(1, 10), F(9, 10), alpha=F(0)))
    v0 = VA(Cell(8, 0, eta, eta, F(1, 10), F(9, 10), alpha=F(1, 10)))
    for B in (1, 2, 3):
        va = VA(Cell(8, B, eta, eta, F(1, 10), F(9, 10), alpha=F(1, 10)))
        r = dict(eta=str(eta), T=8, B=B, C0=c0, V_zero_label=v0, V_A=va, savings=c0 - va,
                 zero_label_share=(c0 - v0) / (c0 - va) if c0 - va > 1e-9 else None)
        res["zero_label"].append(r); print(r, flush=True)
out.write_text(json.dumps(res, indent=1))
