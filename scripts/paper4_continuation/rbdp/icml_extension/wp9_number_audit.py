"""WP9.9 provenance audit: every decimal number and every integer >= 10 in the main body of paper/p4_icml/main.tex
(before the Impact Statement) is matched against all numbers in committed result files (JSON/JSONL/MD/TXT under
docs/paper4_continuation/rbdp). A decimal matches if some stored float rounds to it at the stated precision (also as a
percentage); an integer matches if it occurs as a stored integer or count. Unmatched numbers are listed for a manual check.
Writes results/icml_extension/wp9_number_audit.json."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
tex = (ROOT / "paper/p4_icml/main.tex").read_text()
body = tex[tex.index("\\begin{abstract}"):tex.index("Impact Statement")]
body = re.sub(r"%.*", "", body)
body = re.sub(r"\\(cite[tp]?|ref|label|eqref|citep|citet|includegraphics|input|begin|end|usepackage)\*?(\[[^\]]*\])?\{[^}]*\}", " ", body)
nums = []
for m in re.finditer(r"(?<![\w.])(\d+\.\d+|\d{2,})(?![\w.])", body):
    s = m.group(1)
    ctx = body[max(0, m.start() - 60):m.end() + 40].replace("\n", " ")
    nums.append((s, ctx))

store_f, store_i = set(), set()
num_re = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")
for p in (ROOT / "docs/paper4_continuation/rbdp").rglob("*"):
    if p.suffix not in (".json", ".jsonl", ".md", ".txt") or p.stat().st_size > 60_000_000:
        continue
    try:
        txt = p.read_text(errors="ignore")
    except Exception:
        continue
    for t in num_re.findall(txt):
        try:
            v = float(t)
        except ValueError:
            continue
        store_f.add(v)
        if v.is_integer():
            store_i.add(int(v))


def match(s):
    if "." in s:
        d = len(s.split(".")[1]); x = float(s)
        tol = 0.5 * 10 ** -d + 1e-12
        return any(abs(v - x) <= tol or abs(100 * v - x) <= tol or abs(abs(v) - x) <= tol for v in store_f)
    return int(s) in store_i


rows = [dict(num=s, ok=match(s), ctx=c) for s, c in nums]
un = [r for r in rows if not r["ok"]]
out = dict(n_numbers=len(rows), n_matched=len(rows) - len(un), n_unmatched=len(un), unmatched=un)
(ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp9_number_audit.json").write_text(json.dumps(out, indent=1))
print(out["n_numbers"], out["n_matched"], out["n_unmatched"])
for r in un:
    print(r["num"], "|", r["ctx"])

# Discriminating power: share of random numbers, with the same digit pattern as each paper number, that also match.
import random
rng = random.Random(1)
null = []
for s, _ in nums:
    if "." in s:
        a, b = s.split(".")
        fake = f"{rng.randint(0, 10 ** len(a) - 1)}.{rng.randint(0, 10 ** len(b) - 1):0{len(b)}d}"
    else:
        fake = str(rng.randint(10 ** (len(s) - 1), 10 ** len(s) - 1))
    null.append(match(fake))
out["null_match_rate"] = sum(null) / len(null)
(ROOT / "docs/paper4_continuation/rbdp/results/icml_extension/wp9_number_audit.json").write_text(json.dumps(out, indent=1))
print("null match rate", out["null_match_rate"])
