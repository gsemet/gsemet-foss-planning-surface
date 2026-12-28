"""CR-680 C6: search every tracked text file at the head, wrapped lines joined, for a text that
still sends to AGENTS.md for a moved rule. Writes nothing.

usage: python search.py <repo> <head>
"""

from __future__ import annotations

import re
import subprocess
import sys

REPO, HEAD = sys.argv[1:3]
SKIP = ("evals/results/", "docs/release-notes", "CHANGELOG", "uv.lock")
PATTERNS = {
    "part 3 (evals)": r"AGENTS\.md(\]\([^)]*\))?`?'s rule",
    "part 3 (CONTRIBUTING)": r"as \[?`?AGENTS\.md`?(\]\([^)]*\))? says",
    "part 3 (launcher)": r"AGENTS\.md`? describes",
    "the 'no setup' bullet": r"""no[- ]setup['"`]* bullet""",
    "the 'one Python package' bullet": r"""Python package['"`]* bullet""",
    "AGENTS.md near a moved subject": (
        r"AGENTS\.md.{0,160}?(no setup|launcher|dev mode|plugin mode|uv sync|launch mode|written files?|"
        r"use of the network|writes only|Python package|portable)"
    ),
}


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", REPO, *args], check=True, capture_output=True).stdout


paths = git("ls-tree", "-r", "-z", "--name-only", HEAD).decode("utf-8").split("\0")
texts = {}
for path in paths:
    if not path or path.startswith(SKIP):
        continue
    raw = git("show", f"{HEAD}:{path}")
    if b"\0" in raw:
        continue
    joined = re.sub(r"\n[ \t]*(#|//|\*)?[ \t]*", " ", raw.decode("utf-8", errors="replace").replace("\r", ""))
    texts[path] = joined
print(f"{len(texts)} text files at {HEAD[:7]} (release notes, changelog, eval results, uv.lock left out)")
for label, pattern in PATTERNS.items():
    hits = [
        (path, text[max(m.start() - 60, 0) : m.end() + 60])
        for path, text in texts.items()
        for m in re.finditer(pattern, text, re.I)
    ]
    print(f"== {label}: {len(hits)} hit(s)")
    for path, around in hits:
        print(f"   {path}: ...{around}...")
