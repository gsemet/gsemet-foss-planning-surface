"""C5: compare the two built sites of one Python version, HTML and every other file."""

from __future__ import annotations

import difflib
import filecmp
import re
import sys
from collections import Counter
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "scratch" / "site"
LISTED = [
    "index.html",
    "reference/api.html",
    "reference/cli.html",
    "tutorials/okfreq-traceability.html",
    "explanation/okfreq-coverage-boundaries.html",
    "requirements-report/index.html",
]


def files(root: Path) -> set[str]:
    return {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}


def lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


python = sys.argv[1]
base, head = SITE / f"{python}-base", SITE / f"{python}-head"
fb, fh = files(base), files(head)
print("files base", len(fb), "head", len(fh))
print("only base:", sorted(fb - fh))
print("only head:", sorted(fh - fb))
different = sorted(f for f in fb & fh if not filecmp.cmp(base / f, head / f, shallow=False))
print("different non-HTML:", [f for f in different if not f.endswith(".html")])
html = [f for f in different if f.endswith(".html")]
print("HTML pages:", sum(f.endswith(".html") for f in fh), "different:", len(html))
print("listed pages that differ:", [f for f in LISTED if f in html])
print("report pages that differ:", [f for f in html if f.startswith("requirements-report/")])

kinds: Counter[str] = Counter()
out = []
for name in html:
    a, b = lines(base / name), lines(head / name)
    diff = list(difflib.unified_diff(a, b, f"base/{name}", f"head/{name}", n=0, lineterm=""))
    out += diff
    minus = [x[1:] for x in diff if x.startswith("-") and not x.startswith("---")]
    plus = [x[1:] for x in diff if x.startswith("+") and not x.startswith("+++")]
    # Normalise what may legitimately differ: anchor targets and added ids.
    norm = lambda t: re.sub(r'href="[^"]*"', 'href="H"', t)
    left = Counter(norm(x) for x in minus)
    right = Counter(norm(x) for x in plus)
    rest_minus, rest_plus = left - right, right - left
    hrefs = sum(1 for x in minus if 'href="' in x)
    print(f"  {name}: -{len(minus)} +{len(plus)}; beyond href: -{sum(rest_minus.values())} +{sum(rest_plus.values())}")
(SITE.parents[1] / "verifier" / f"html-diff-py{python}.diff").write_text(
    "\n".join(out) + "\n", encoding="utf-8"
)
