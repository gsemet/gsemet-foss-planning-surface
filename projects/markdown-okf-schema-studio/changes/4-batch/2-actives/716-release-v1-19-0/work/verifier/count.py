"""Word and sentence counts of the release notes' bullets and visible lines. Usage: <release-notes.md>."""

import re
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding="utf-8")
for row in text.splitlines():
    if row.startswith(("- ", "Changed:", "Known issue:", "Removed:")):
        words = [w for w in re.sub(r"<[^>]+>|\*\*", " ", row.lstrip("- ")).split() if re.search(r"\w|[\[\]%`+{}]", w)]
        sentences = len(re.findall(r"[.!?](?=\s|$)", row))
        if len(words) > 20 or sentences != 1:
            print(len(words), "words", sentences, "sentence(s):", row[:130])
