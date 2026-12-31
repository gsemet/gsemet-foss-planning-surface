"""Move the three small fixes of the notes into "All fixes" and print the visible word counts. Usage: <release-notes.md>."""

import re
import sys
from pathlib import Path

path = Path(sys.argv[1])
text = path.read_bytes().decode("utf-8")
nl = "\r\n" if "\r\n" in text else "\n"
lines = [
    "- Fixed: **Replace** now shows the next match and keeps the one you moved to.",
    "- Fixed: a **comment** or reply is no longer lost when the document changes while you write it.",
    "- Fixed: one **Undo** now takes back a whole typing session in a block, beside a text editor.",
]
block = nl.join(lines) + nl + nl
head = "<details><summary><b>🐞 All fixes</b></summary>" + nl + nl
assert text.count(block) == 1 and text.count(head) == 1
text = text.replace(block, "")
text = text.replace(head, head + "".join(line.replace("**", "") + nl for line in lines))
path.write_bytes(text.encode("utf-8"))


def words(value: str) -> int:
    value = re.sub(r"<a [^>]*>.*?</a>|<[^>]+>|\]\([^)]*\)|\*\*", " ", value, flags=re.S)
    return len([w for w in value.split() if re.search(r"\w", w)])


parts = re.split(r"(?m)^(?=## )", text.split("<details>")[0])
kept = [(words(p), p.split(nl)[0][:30]) for p in parts if p.startswith(("<h1", "## Embedding", "## 🛠"))]
print(kept, "total", sum(n for n, _ in kept))
