"""Compare each Unreleased line's PR number with the PR its change request records. Usage: <CHANGELOG> <changes-dir>."""

import json
import re
import sys
from pathlib import Path

lines = Path(sys.argv[1]).read_text(encoding="utf-8").split("## Unreleased", 1)[1]
lines = re.split(r"^## \d", lines, maxsplit=1, flags=re.M)[0]
changes = Path(sys.argv[2])
for number, line in enumerate((x for x in lines.splitlines() if x.startswith("- ")), 1):
    group = line[line.rfind("(") :]
    crs = re.findall(r"CR-(\d+)", group)
    prs = re.findall(r"PR #(\d+)", group)
    recorded = []
    for cr in crs:
        for status in changes.glob(f"**/{cr}-*/STATUS.json"):
            data = json.loads(status.read_text(encoding="utf-8"))
            recorded += re.findall(r"/pull/(\d+)", json.dumps(data))
    if not prs or (recorded and not set(prs) & set(recorded)):
        print(number, "| CR", crs, "| line", prs, "| recorded", sorted(set(recorded)), "|", line[:70], "|", group)
