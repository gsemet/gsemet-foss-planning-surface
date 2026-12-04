"""Compare the posted PR body with the one judged in pass 4, and search it for forbidden words and ids."""

import difflib
import json
import re
import sys
from pathlib import Path

work = Path(sys.argv[1])
r5 = work / "verifier" / "r5"


def norm(text):
    return text.replace("\r\n", "\n").rstrip("\n")


def read(path):
    return norm(path.read_text(encoding="utf-8"))


posted = read(r5 / "body-now.md")
local = read(work / "pr-body.md")
before = read(work / "verifier" / "r4" / "body-now.md")
pr = json.loads((r5 / "body-edits.json").read_text(encoding="utf-8"))["data"]["repository"]["pullRequest"]
edits = pr["userContentEdits"]["nodes"]

print("posted == work/pr-body.md:", posted == local)
print("posted == latest edit:", posted == norm(edits[0]["diff"]))
print("edit times:", [e["editedAt"] for e in edits])
print("--- diff: pass-4 body -> posted body ---")
for line in difflib.unified_diff(before.split("\n"), posted.split("\n"), lineterm="", n=2):
    print(line)

head, sep, internal = posted.partition("## Internal references")
tail_after = internal.partition("</details>")[2]
outside = head + tail_after
print("--- 'Internal references' found:", bool(sep))
print("--- inside it:", internal.partition("</details>")[0].strip())

patterns = {
    "ids and process words": r"\b(CR-?\d+|O-\d+|A-\d+|Q-\d+|r\d+|round|lease|batch|chantier|Verifier|Inspector|Coder|Driver|Foreman|Chief of Staff|steering|order|ruling|leftovers|planning)\b",
    "attribution": r"copilot|co-authored-by|generated with|claude|anthropic|assisted-by|\U0001F916",
    "stale or unverified": r"STALE|UNVERIFIED",
    "local paths": r"[A-Za-z]:[\\/]|/Users/|/home/|gaeta",
}
for name, pattern in patterns.items():
    scope = posted if name != "ids and process words" else outside
    hits = [(n, m.group(0), line) for n, line in enumerate(scope.split("\n"), 1)
            for m in re.finditer(pattern, line, re.IGNORECASE)]
    print(f"--- {name}: {len(hits)} hit(s)")
    for hit in hits:
        print("   ", hit)
