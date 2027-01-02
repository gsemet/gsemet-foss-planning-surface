"""Print one pull request body's "Known gaps" section. Usage: <prs.json> <number>."""

import json
import re
import sys
from pathlib import Path

body = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))[sys.argv[2]]["body"]
match = re.search(r"^## Known gaps.*?(?=^## |^<details|\Z)", body, re.M | re.S)
print(match[0][:1800] if match else "none")
