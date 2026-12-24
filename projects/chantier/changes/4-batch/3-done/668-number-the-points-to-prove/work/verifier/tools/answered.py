"""Read-only: the points the head's parser finds unanswered: answered.py <tree> <spec> <note>"""

import sys
from pathlib import Path

tree, spec, note = map(Path, sys.argv[1:4])
sys.dont_write_bytecode = True
sys.path.insert(0, str(tree / "skills" / "chantier" / "scripts" / "cli" / "src"))
from chantier.commands.delivery import _points, unanswered_points  # noqa: E402

print("points:", sorted(_points(spec.read_text("utf-8"))))
print("unanswered:", unanswered_points(spec, note))
