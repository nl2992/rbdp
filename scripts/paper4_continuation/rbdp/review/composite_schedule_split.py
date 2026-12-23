"""Three-way split of Gamma = V_A - V_I with a precommitted-schedule null class.
V_I <= V_C <= V_S <= V_A:
 V_I  boundary i.i.d. (p = 1/2);   V_C  every constant p in [0, 1/2] (grid 1/200);
 V_S  every schedule (p_1..p_B), p_j in [0, 1/2], the win probability of the j-th queried label fixed in advance
      (risk is multilinear in p, so the 2^B endpoint schedules {0, 1/2}^B are exact);
 V_A  adaptive null (history-dependent).
Gamma = (V_C - V_I) constant bias + (V_S - V_C) schedule + (V_A - V_S) reaction to observed labels.
Cells as composite_iid_decomposition.py. Output: results/composite_schedule_v1.json"""
import itertools, json, pathlib, sys
from fractions import Fraction as F
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import check_b_lp as m  # noqa: E402
from common import Cell  # noqa: E402
out = pathlib.Path(__file__).resolve().parents[4] / "docs/paper4_continuation/rbdp/results/composite_schedule_v1.json"
rows = []
for eta in (F(2, 3), F(3, 4), F(9, 10)):
    for B in (1, 2, 3, 4):
        T = 8 if B <= 3 else 7
        cell = Cell(T, B, eta, eta, F(1, 10), F(9, 10), alpha=F(1, 10))
        tree = m.Tree(cell)
        V_I = m.solve_lp(tree, [m.risk_coeff_for_null(tree, lambda st: F(1, 2))], cell.alpha)[0]
        V_A = m.solve_lp(tree, None, cell.alpha, dual=m.null_sequence_form(tree, cell))[0]
        V_C = m.solve_lp(tree, [m.risk_coeff_for_null(tree, lambda st, p=F(i, 200): p) for i in range(101)], cell.alpha)[0]
        rowsS = []
        for sch in itertools.product((F(0), F(1, 2)), repeat=B):
            rowsS.append(m.risk_coeff_for_null(tree, lambda st, s=sch: s[min(sum(x is not None for x in st), B - 1)]))
        V_S = m.solve_lp(tree, rowsS, cell.alpha)[0]
        G = V_A - V_I
        r = dict(eta=str(eta), T=T, B=B, V_I=V_I, V_C=V_C, V_S=V_S, V_A=V_A, Gamma=G, bias=V_C - V_I, schedule=V_S - V_C,
                 feedback=V_A - V_S, feedback_share=(V_A - V_S) / G if G > 1e-9 else None,
                 schedule_share=(V_S - V_C) / G if G > 1e-9 else None)
        rows.append(r); print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
out.write_text(json.dumps(rows, indent=1))
