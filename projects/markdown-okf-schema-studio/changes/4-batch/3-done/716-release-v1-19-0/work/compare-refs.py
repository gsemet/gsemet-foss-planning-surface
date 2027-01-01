"""Compare each Unreleased line's PR number with the PR its change request records. Usage: <CHANGELOG> <changes-dir>."""

import re
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding="utf-8").split("## Unreleased", 1)[1]
text = re.split(r"^## \d", text, maxsplit=1, flags=re.M)[0]

statuses: dict[str, set[str]] = {}
for stage in Path(sys.argv[2]).glob("*"):
    for status in [*stage.glob("*/STATUS.json"), *stage.glob("*/*/STATUS.json")]:
        match = re.match(r"(\d+)-", status.parent.name)
        if match:
            found = re.findall(r"/pull/(\d+)", status.read_text(encoding="utf-8"))
            statuses.setdefault(match[1], set()).update(found)

for number, line in enumerate((x for x in text.splitlines() if x.startswith("- ")), 1):
    group = line[line.rfind("(") :]
    crs = re.findall(r"CR-(\d+)", group)
    prs = re.findall(r"PR #(\d+)", group)
    recorded = set().union(*(statuses.get(cr, set()) for cr in crs)) if crs else set()
    if not prs or (recorded and not set(prs) & recorded):
        print(number, "|", crs, "| line", prs, "| recorded", sorted(recorded), "|", line[:60])
