"""C1, C2, C5, C7 at a restacked head: its trace against its scenarios and the posted table."""

import pathlib
import re
import sys

from count import load

tree, trace, comment = sys.argv[1], sys.argv[2], sys.argv[3]
scen, markers = load(tree, trace)
unmarked = [(k[-3:], s) for k, (body, _, _) in scen.items() for s in body if (k, s) not in markers]
print("swrs", len(scen), "scenarios", sum(len(b) for b, _, _ in scen.values()), "unmarked", sorted(unmarked))
print("declared/body mismatch", [(k, sorted(b ^ d)) for k, (b, d, _) in scen.items() if b != d])
print("markers naming no scenario", sorted((k, f) for (k, f) in markers if k in scen and f not in scen[k][0]))


def short(path):
    return re.sub(r"(\.test)?\.ts$", "", path[len("test/"):])


rows = {}
for line in pathlib.Path(comment).read_text(encoding="utf-8").splitlines():
    m = re.match(r"\| EDIT-(\d{3}) (S\d+) \|(.*)\|\s*$", line)
    if m:
        rows[(m[1], m[2])] = m[3].split(" | ")[0]
print("table rows", len(rows))
different = []
for (number, s), tests in sorted(rows.items()):
    actual = {short(f) for f, _ in markers.get(("SwRS-MDOKFSTUDIO-EDIT-" + number, s), [])}
    listed = {t.strip() for t in tests.split(",") if t.strip()}
    if actual != listed:
        different.append((number, s, "only table", sorted(listed - actual), "only tree", sorted(actual - listed)))
print("rows whose tests differ from the markers", len(different))
for row in different:
    print("  ", row)
