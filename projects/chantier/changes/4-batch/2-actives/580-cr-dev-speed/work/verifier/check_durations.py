"""Sum the pytest log's duration lines per file, then per area as test-files.tsv labels them."""
import re, sys
from collections import defaultdict
from pathlib import Path
g = Path(sys.argv[1]) / "work/gates"
log = (g / "test-132e222b.log").read_text(encoding="utf-8", errors="replace")
per, other = defaultdict(float), 0.0
for sec, node in re.findall(r"(?m)^([\d.]+)s (?:setup|call|teardown) +(\S+)", log):
    m = re.search(r"tests/\w+\.py(?=::)", node)
    if m: per[m[0]] += float(sec)
    else: other += float(sec)
rows = [l.split("\t") for l in (g / "test-files.tsv").read_text(encoding="utf-8").splitlines()[1:]]
total = sum(per.values())
print(f"log: {total:.0f} s over {len(per)} files with duration lines; outside tests/: {other:.1f} s; tsv files: {len(rows)}")
print("files differing by over 0.1 s:", sum(abs(float(r[1]) - per.get(r[0], 0)) > 0.1 for r in rows))
areas = defaultdict(float)
for r in rows:
    if r[3] != "-":
        areas["any"] += per.get(r[0], 0)
        for a in r[3].split(","): areas[a] += per.get(r[0], 0)
for a, s in areas.items(): print(f"{a}: {s:.0f} s, {100 * s / total:.1f} %")
