"""Check that the commit each 1.19.0 line names has a headline of the line's pull request. Usage: <match-refs.out> <prs.json>."""

import json
import re
import sys
from pathlib import Path

pulls = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
line = None
prs: list[str] = []
checked = 0
bad = []
for row in Path(sys.argv[1]).read_text(encoding="utf-8").split("== PROBLEMS")[0].splitlines():
    if row.startswith("L"):
        line = row.split()[0]
        prs = re.findall(r"\d+", re.search(r"PR=\[([^\]]*)\]", row)[1])
    elif row.startswith("      "):
        match = re.match(r"\s+(\w+) \[[^\]]*\] (.*)", row)
        sha, subject = match[1], match[2]
        checked += 1
        heads = [c["commit"]["messageHeadline"].rstrip("…") for n in prs if n in pulls for c in pulls[n]["commits"]["nodes"]]
        if not any(subject.startswith(h) for h in heads):
            bad.append(f"{line} {sha} {prs} {subject}")
print("references checked:", checked, "not in the line's pull request:", len(bad))
print("\n".join(bad))
