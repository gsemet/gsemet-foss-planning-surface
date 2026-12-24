"""Read-only probes of the head's parser: probe.py <head tree> <changes folder>

The example of the shipped spec-writer's card as a point, and the points the parser finds in the
project's real specifications."""

import collections
import re
import sys
import tempfile
from pathlib import Path

tree, changes = Path(sys.argv[1]), Path(sys.argv[2])
sys.dont_write_bytecode = True
sys.path.insert(0, str(tree / "skills" / "chantier" / "scripts" / "cli" / "src"))
from chantier.commands.delivery import _points  # noqa: E402

card = (tree / "skills/chantier/references/spec-writer.md").read_text("utf-8")
example = re.search(r"`(- \*\*C\d+\*\*: \.\.\.)`", card)[1]
print("card example:", example, "-> points", _points(f"## Evidence\n\n{example}\n"))

found = collections.Counter()
for spec in sorted(changes.rglob("03-change-spec.md")):
    if "scratch" in spec.parts:
        continue
    found["specifications read"] += 1
    ids = _points(spec.read_text("utf-8-sig", "replace"))
    if ids:
        found["with points"] += 1
        print(f"  {spec.parent.name}: {sorted(ids)}")
print(dict(found))
