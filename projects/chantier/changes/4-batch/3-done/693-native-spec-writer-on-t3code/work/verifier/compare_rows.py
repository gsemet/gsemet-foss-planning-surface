"""Compare two host row files: argv[1] the base's, argv[2] the head's."""

import json
import sys
from pathlib import Path

base, head = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3])
b, h = base["rows"], head["rows"]
print("other top-level keys equal:", {k: v for k, v in base.items() if k != "rows"} == {k: v for k, v in head.items() if k != "rows"})
print("rows base/head:", len(b), len(h))
print("same order of capabilities:", [r["capability"] for r in b] == [r["capability"] for r in h])
changed = [y["capability"] for x, y in zip(b, h) if x != y]
print("changed rows:", changed)
for x, y in zip(b, h):
    if x != y:
        print(y["capability"], "capability/name/roles unchanged:", all(x[k] == y[k] for k in ("capability", "name", "roles")))
