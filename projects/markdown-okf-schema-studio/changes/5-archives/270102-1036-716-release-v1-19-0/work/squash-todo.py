"""Rebase todo editor: fold the docs commit 67015af into the version commit e75de23. Usage: <todo file>."""

import sys
from pathlib import Path

path = Path(sys.argv[1])
picks = [line.split() for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("pick ")]
by_start = {prefix: next(p[1] for p in picks if p[1].startswith(prefix) or prefix.startswith(p[1]))
            for prefix in ("e75de23", "67015af", "063eba6", "35f5a34")}
assert len(picks) == 4
todo = [("pick", "e75de23"), ("fixup", "67015af"), ("pick", "063eba6"), ("pick", "35f5a34")]
path.write_text("".join(f"{verb} {by_start[key]}\n" for verb, key in todo), encoding="utf-8", newline="\n")
