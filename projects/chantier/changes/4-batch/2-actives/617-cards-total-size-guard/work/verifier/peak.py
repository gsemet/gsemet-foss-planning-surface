"""Role cards (top-level references/*.md) at each commit of the history: the peak before v0.16.0."""

import subprocess
import sys
from pathlib import Path

wt, hist = sys.argv[1], sys.argv[2]
REF = "skills/chantier/references"
SIZES = {}


def git(*a, **k):
    return subprocess.run(["git", "-C", wt, *a], check=True, capture_output=True, **k).stdout


best = []
for line in Path(hist).read_text().splitlines():
    rev, date = line.split()
    rows = [r.split() for r in git("ls-tree", "-l", rev, f"{REF}/").decode().splitlines()]
    size = sum(int(r[3]) for r in rows if r[1] == "blob" and r[4].endswith(".md"))
    best.append((date, rev, size))
before = [b for b in best if b[0] < "2026-11-28"]
for label, b in (("largest up to 2026-11-27", max(before, key=lambda x: x[2])),):
    print(f"{label}: {b[1]} {b[0]} {b[2]:,} bytes (blob sizes)")
