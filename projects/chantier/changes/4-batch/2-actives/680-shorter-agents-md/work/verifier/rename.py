"""CR-680 C4: rename one line of the scratch copy's CONSTITUTION.md, run the new test, restore.

usage: python rename.py <scratch copy> <worktree>   (the scratch copy only is written)
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

scratch, worktree = Path(sys.argv[1]), sys.argv[2]
target = scratch / "CONSTITUTION.md"
test = scratch / "skills/chantier/scripts/cli/tests/test_rules_pointers.py"
original = target.read_bytes()
newline = b"\r\n" if b"\r\n" in original else b"\n"  # git archive converts on Windows
names = ("No setup, the files written and the network", "The package and how it runs")
try:
    for name in names:
        for kind, prefix in (("heading", "## "), ("index line", "- ")):
            lines = original.split(newline)
            old = (prefix + name).encode()
            assert lines.count(old) == 1, old
            lines[lines.index(old)] = old + b" (renamed)"
            target.write_bytes(newline.join(lines))
            run = subprocess.run(
                ["uv", "run", "--no-sync", "--project", worktree, "python", "-B", "-m", "pytest",
                 "-p", "no:cacheprovider", "-q", "--tb=no", "-rf", "--rootdir", str(scratch), str(test)],
                capture_output=True, text=True, encoding="utf-8",
            )  # fmt: skip
            print(f"== {kind} renamed: {name!r}: pytest exit {run.returncode}")
            for line in run.stdout.splitlines():
                if line.startswith("FAILED") or " passed" in line or " failed" in line:
                    print("   " + line.replace(scratch.as_posix(), "<scratch>")[:200])
finally:
    target.write_bytes(original)
    print(f"restored: {target.read_bytes() == original}")
