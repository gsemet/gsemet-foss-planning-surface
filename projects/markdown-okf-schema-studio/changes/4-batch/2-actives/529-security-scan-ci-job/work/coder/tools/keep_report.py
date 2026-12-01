"""Copy a scan report into the CR folder with the absolute path of the scanned checkout replaced.

Usage: python -I keep_report.py <root> <source> <destination> [<other-root> <name>]...
Every spelling of <root> (forward slashes, backslashes, JSON-escaped backslashes, /c/ form) becomes
"<root>".
"""

import sys
from pathlib import Path


def spellings(root: str) -> list[str]:
    forward = root.replace("\\", "/").rstrip("/")
    back = forward.replace("/", "\\")
    posix = "/" + forward[0].lower() + forward[2:] if forward[1:2] == ":" else forward
    return [back.replace("\\", "\\\\"), back, forward, posix]


root, source, destination, *more = sys.argv[1:]
text = Path(source).read_text(encoding="utf-8")
pairs = [(root, "<root>")] + list(zip(more[::2], more[1::2]))
for path, name in pairs:
    for spelling in spellings(path):
        text = text.replace(spelling, name)
target = Path(destination)
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(text, encoding="utf-8", newline="\n")
left = text.lower().count("\\users\\") + text.lower().count("/users/")
print(f"{target.name}: {len(text)} characters, home paths left: {left}")
