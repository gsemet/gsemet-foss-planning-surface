"""Verifier probe for the description pass: the body read from the forge.

usage: python body.py <posted body, saved from `gh pr view`> <work/pr-body.md>
Private words (the user's name, home prefixes) are read from the environment, never written here.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path


def read(path: str) -> str:
    return Path(path).read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n")


posted, local = read(sys.argv[1]), read(sys.argv[2])
lines = posted.split("\n")


def bullets(section: str) -> int:
    text = posted.split(f"## {section}\n")[1].split("\n## ")[0]
    return sum(line.startswith("- ") for line in text.split("\n"))


print("posted body equals work/pr-body.md:", posted == local)
print("sections:", ", ".join(line[3:] for line in lines if line.startswith("## ")))
print("mermaid blocks:", posted.count("```mermaid"),
      "| images:", posted.count("![") + posted.count("<img"),
      "| STALE:", posted.count("STALE"),
      "| <details>/</details>:", posted.count("<details>"), posted.count("</details>"))
print("ticked boxes:", sum(line.startswith("- [x]") for line in lines),
      "| unticked:", sum(line.startswith("- [ ]") for line in lines))
print("autonomous:", bullets("Autonomous decisions"), "| known gaps:", bullets("Known gaps"),
      "| human:", bullets("Human decisions"))
print("lines with UNVERIFIED:", sum("UNVERIFIED" in line for line in lines))
home = Path.home()
private = {home.name, str(home), home.as_posix(), os.environ.get("USERNAME", "") or home.name}
print("user name or home folder in the body:",
      any(word.lower() in posted.lower() for word in private if word))
