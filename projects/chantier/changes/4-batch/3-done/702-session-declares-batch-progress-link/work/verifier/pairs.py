"""Cut the before and after files of CR-702 out of the pair log of evidence.py.

usage: python -I pairs.py <pair log> <evidence folder>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

LOG, OUT = Path(sys.argv[1]), Path(sys.argv[2])
NAMES = {
    "board (started)": "board-started",
    "open": "open",
    "board (already running)": "board-already-running",
    "seat take": "seat-take",
}
blocks: dict[tuple[str, str, str], list[str]] = {}
cell = key = None
for line in LOG.read_text("utf-8", errors="replace").splitlines():
    if line.startswith("===== cell "):
        cell, key = line.split()[2].rstrip(":"), None
        continue
    head = re.match(r"--- (base|head) (.+?): (chantier .*) \(exit (.+)\)$", line)
    if head:
        side, name, command, code = head.groups()
        key = (cell, side, name)
        tail = "running in the foreground" if code == "None" else f"exit {code}"
        blocks[key] = [f"$ {command}    ({tail})"]
    elif key and line.startswith(("  | ", "  ! ")):
        blocks[key].append(line[4:])
    else:
        key = None

OUT.mkdir(parents=True, exist_ok=True)
for (cell, side, name), lines in blocks.items():
    if cell not in ("t3-env", "claude-env"):
        continue
    if cell == "claude-env" and name != "open":
        continue
    when = "before" if side == "base" else "after"
    host = "t3code" if cell == "t3-env" else "claude"
    path = OUT / f"{when}-{host}-{NAMES[name]}.txt"
    text = "\n".join(lines) + "\n"
    text = text.replace("\\s\\projects\\mobile-app\\changes\\3-ready\\barcode-scan", "/s/projects/mobile-app/changes/3-ready/barcode-scan")
    path.write_text(text, encoding="utf-8", newline="\n")
    print(path.name, len(lines))
