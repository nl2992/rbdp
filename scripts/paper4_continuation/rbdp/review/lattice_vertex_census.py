"""Vertex census for Theorem 2: at which dyadic level do hull vertices of W(t, beta, n, .) occur?

Re-runs the exact-rational solver of check_c_lattice.py on random cells (adaptive null) and records, for each labels-left n,
the smallest j with x * 2^j integer for every hull vertex x. If vertices with j = n occur for every n, the lattice L_n = D_n
cannot be coarsened to D_{n-1} for the whole class. Writes results/lattice_vertex_census_v1.json.
"""
import json, random, sys, collections
from pathlib import Path
src = (Path(__file__).parent / "check_c_lattice.py").read_text()
src = src.split('if __name__ == "__main__":')[0]
src = src.replace('        checks["rows"] += 1\n', '        checks["rows"] += 1\n        for x, _ in H:\n            j = 0\n            while (x * 2**j).denominator != 1: j += 1\n            CENSUS[n][j] += 1\n')
CENSUS = collections.defaultdict(collections.Counter)
sys.path.insert(0, str(Path(__file__).parent))
g = {"__file__": str(Path(__file__).parent / "check_c_lattice.py"), "CENSUS": CENSUS, "__name__": "cc"}
exec(compile(src, "check_c_lattice_census", "exec"), g)
run, rand_cell = g["run"], g["rand_cell"]
sys.setrecursionlimit(100000)
rng = random.Random(777)
cells_done = 0
for i in range(int(sys.argv[1]) if len(sys.argv) > 1 else 80):
    cell = rand_cell(rng)
    for mode in ("causal",):
        checks = {"rows": 0, "chord_tests": 0, "chord_fail": [], "offlattice_vertices": [], "crossings": 0, "increasing": 0}
        run(cell, mode, checks)
        assert not checks["offlattice_vertices"] and not checks["chord_fail"]
    cells_done += 1
out = {"cells": cells_done, "census": {str(n): {str(j): c for j, c in sorted(cnt.items())} for n, cnt in sorted(CENSUS.items())}}
Path(__file__).resolve().parents[4].joinpath("docs/paper4_continuation/rbdp/results/lattice_vertex_census_v1.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
