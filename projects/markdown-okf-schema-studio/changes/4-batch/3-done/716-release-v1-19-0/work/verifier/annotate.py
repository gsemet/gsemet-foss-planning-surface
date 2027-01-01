"""List the commits since v1.18.0 with the line naming each. Usage: <match-refs.out> <commits.txt>."""

import re
import sys
from pathlib import Path

named = {}
line = None
for row in Path(sys.argv[1]).read_text(encoding="utf-8").split("== PROBLEMS")[0].splitlines():
    if row.startswith("L"):
        line = row.split()[0]
    elif row.startswith("      "):
        named.setdefault(row.split()[0], []).append(line)
for row in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines():
    sha, _, subject = row.split("|", 2)
    print(sha, ",".join(named.get(sha[:9], [])) or "-", subject[:100])
