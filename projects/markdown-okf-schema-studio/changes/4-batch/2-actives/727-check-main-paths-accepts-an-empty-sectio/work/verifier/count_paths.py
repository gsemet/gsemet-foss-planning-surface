import sys
from pathlib import Path
from ruamel.yaml import YAML

total = strs = 0
for path in sorted((Path(sys.argv[1]) / "tiers" / "strs").rglob("*.md")):
    lines = path.read_text(encoding="utf-8").split("\n")
    if lines[0] != "---":
        continue
    meta = YAML(typ="safe").load("\n".join(lines[1:lines.index("---", 1)]))
    if meta.get("type") != "StRS":
        continue
    strs += 1
    total += len(meta.get("scenarios") or [])
print(f"{strs} StRS declare {total} paths")
