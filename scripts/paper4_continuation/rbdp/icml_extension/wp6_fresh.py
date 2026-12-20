"""R18 / WP6.20-6.21: fresh evidence-bar decomposition grid (seeds 70000+), generator from counterexample_search."""
import json, multiprocessing as mp, sys, traceback
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts/paper4_continuation/rbdp/evidence_gap_v2"))
import counterexample_search as cs  # noqa: E402

OUT = ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp6_fresh.jsonl"
N, SEED0 = 240, 70000


class _RNG:
    """Wraps numpy's Generator so cs.task draws from the fresh seed, with R18's cost and kind overrides."""
    def __init__(self, i):
        self.g, self.i, self.calls = np.random.default_rng(SEED0 + i), i, 0

    def choice(self, xs):
        self.calls += 1
        xs = list(xs)
        if self.i < 120 and xs == [0, 0, 0.001, 0.01, 0.05]:
            return self.g.choice([0.001, 0.01, 0.05])
        if self.i < 120 and xs == [0, 0, 0.01, 0.05, 0.1]:
            return self.g.choice([0.01, 0.05, 0.1])
        return self.g.choice(xs)

    def uniform(self, a, b):
        return self.g.uniform(a, b)


def one(i):
    orig = cs.np.random.default_rng
    cs.np.random.default_rng = lambda s: _RNG(i)
    kinds = cs.task.__globals__
    try:
        # Part B forces the asymmetric branch: cs.task picks kind = [...][i % 3]; index 1 is asym.
        j = i if i < 120 else 3 * i + 1
        o = cs.task(j)
        o.update(r18_index=i, part="A" if i < 120 else "B", status="ok")
    except AssertionError as e:
        o = dict(r18_index=i, status="assertion", err=repr(e)[:400])
    except Exception as e:
        o = dict(r18_index=i, status="error", err=repr(e)[:300], tb=traceback.format_exc()[-300:])
    finally:
        cs.np.random.default_rng = orig
    return o


if __name__ == "__main__":
    done = {json.loads(l)["r18_index"] for l in open(OUT)} if OUT.exists() else set()
    todo = [i for i in range(N) if i not in done]
    w = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--workers=")), 3))
    with mp.Pool(w, maxtasksperchild=8) as pool, open(OUT, "a") as fh:
        for o in pool.imap_unordered(one, todo):
            fh.write(json.dumps(o) + "\n"); fh.flush()
