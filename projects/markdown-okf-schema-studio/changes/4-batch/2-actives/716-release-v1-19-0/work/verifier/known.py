"""Print the lines of the named pull request bodies that speak of a known issue or a limit. Usage: <prs.json>."""

import json
import re
import sys
from pathlib import Path

for number, pull in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")).items():
    body = pull["body"].split("Release notes (rendered)")[0]
    hits = [x.strip() for x in body.splitlines() if re.search(r"known (issue|limit|gap)|release notes? (must|should)|not fixed|still (show|take|can|fail|stall)", x, re.I)]
    for hit in hits[:4]:
        print(f"#{number}: {hit[:260]}")
