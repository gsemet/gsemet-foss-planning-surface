"""Print the folded and bullet lines over 20 words and the visible word count of release notes. Usage: <notes>."""

import re
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding="utf-8")


def words(value: str) -> int:
    value = re.sub(r"<[^>]+>|\]\([^)]*\)", " ", value)
    return len([w for w in value.split() if re.search(r"\w", w)])


for line in text.splitlines():
    if re.match(r"(- |Changed:|Known issue:)", line) and words(line) - (line.startswith("- ")) * 0 > 20:
        print(words(line), line)

visible = text.split("<details>")[0].split("---", 1)[1]
visible = re.split(r"(?=^## 🛠)", visible, maxsplit=1, flags=re.M)
header = text.split("<p align", 2)[1]
print("smaller-changes section words:", words(visible[1]))
print("subtitle words:", words(re.search(r"<b>(.*?)</b>", text)[1]))
