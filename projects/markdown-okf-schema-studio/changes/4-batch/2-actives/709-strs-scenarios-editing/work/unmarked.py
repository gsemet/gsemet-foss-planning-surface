"""List the editing SwRS scenarios with no tests marker.

Usage: python -I unmarked.py <worktree> <trace.json> [EDIT-numbers...]
With numbers, print the whole SwRS text and the markers of each.
"""

import json
import re
import sys
from pathlib import Path

worktree = Path(sys.argv[1])
trace = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))

markers = {}
for m in trace["scenario_markers"]:
    if m["marker"] != "tests":
        continue
    markers.setdefault(m["id"], {}).setdefault(m["fragment"], []).append(f"{m['file']}:{m['line']}")

reqs = {}
for path in sorted((worktree / "requirements/tiers/swrs/editing").glob("SwRS-*.md")):
    text = path.read_text(encoding="utf-8")
    rid = path.stem
    heads = re.findall(r"^### Scenario (S\d+)(?: \((\w+)\))?: (.*)$", text, re.M)
    reqs[rid] = (path, text, heads)

total = 0
unmarked = {}
for rid, (path, text, heads) in reqs.items():
    total += len(heads)
    missing = [(s, k, t) for s, k, t in heads if s not in markers.get(rid, {})]
    if missing:
        unmarked[rid] = missing

wanted = sys.argv[3:]
if not wanted:
    count = sum(len(v) for v in unmarked.values())
    print(f"SwRS {len(reqs)} scenarios {total} unmarked {count} on {len(unmarked)} SwRS")
    kinds = {}
    for v in unmarked.values():
        for _, k, _t in v:
            kinds[k] = kinds.get(k, 0) + 1
    print(kinds)
    for rid, v in unmarked.items():
        print(rid.split("-")[-1], " ".join(s for s, _, _ in v))
else:
    for number in wanted:
        rid = f"SwRS-MDOKFSTUDIO-EDIT-{int(number):03d}"
        path, text, heads = reqs[rid]
        body = text.split("<!-- okf:links:start -->")[0]
        body = re.sub(r"\A---\n.*?\n---\n", "", body, flags=re.S)
        miss = " ".join(s for s, _, _ in unmarked.get(rid, []))
        print(f"===== EDIT-{int(number):03d} UNMARKED: {miss}")
        print(re.sub(r"\n{2,}", "\n", body).strip())
        print("--- markers")
        for s, _k, _t in heads:
            if s in markers.get(rid, {}):
                print(f"  {s}: " + ", ".join(x.replace('test/', '').replace('.test.ts', '') for x in markers[rid][s]))
