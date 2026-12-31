"""C1 and C32: search the tracked text files of a checkout for the old name. Read only.

usage: python -I search.py <checkout> [--all]   (--all also lists release notes, results, proofs)
"""

import re
import subprocess
import sys
from collections import Counter

ROOT = sys.argv[1]
SHOW_HISTORY = "--all" in sys.argv
HISTORY = ("docs/release-notes/", "evals/results/", "docs/proofs/")

# Anything that may sit between two words of a split name: spaces and newlines, hyphen or
# underscore, comment marks, quotes of a joined string, string prefixes, XML tags (SVG tspans).
SEP = r"""(?:\\n|<[^<>]{0,200}>|[\s\-_#*>|"'`+\\]|//|(?<=\s)[fr](?=["']))*?"""
NAME = re.compile(rf"(?i)chiefs?{SEP}of{SEP}staff")
COS = re.compile(r"(?<![A-Za-z])[Cc][Oo][Ss](?![a-z])|(?<=[a-z])Cos(?![a-z])")
CHIEF = re.compile(r"(?i)chief")


def git(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", ROOT, *args], capture_output=True, text=True, encoding="utf-8", check=True
    ).stdout


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


names, coses, lone, files_named = [], [], [], []
split = 0
for path in git("ls-files", "-z").split("\0"):
    if not path:
        continue
    if NAME.search(path) or CHIEF.search(path) or COS.search(path):
        files_named.append(path)
    try:
        raw = open(f"{ROOT}/{path}", "rb").read()
    except (FileNotFoundError, IsADirectoryError, PermissionError):
        continue
    if b"\0" in raw:
        continue
    text = raw.decode("utf-8", errors="replace")
    history = path.startswith(HISTORY)
    spans = []
    for m in NAME.finditer(text):
        spans.append(m.span())
        if "\n" in m.group() and not history:
            split += 1
        names.append((path, line_of(text, m.start()), " ".join(m.group().split())))
    lines = text.split("\n")
    for m in COS.finditer(text):
        n = line_of(text, m.start())
        coses.append((path, n, lines[n - 1].strip()[:150]))
    for m in CHIEF.finditer(text):
        if any(a <= m.start() < b for a, b in spans):
            continue
        n = line_of(text, m.start())
        lone.append((path, n, lines[n - 1].strip()[:170]))

for label, hits in (("NAME", names), ("COS", coses), ("LONE-CHIEF", lone)):
    live = [h for h in hits if not h[0].startswith(HISTORY)]
    hist = [h for h in hits if h[0].startswith(HISTORY)]
    print(f"== {label}: {len(live)} outside history, in {len({h[0] for h in live})} files; "
          f"{len(hist)} in history folders")
    if label != "LONE-CHIEF":
        if len(live) <= 80:
            for h in live:
                print(f"  {h[0]}:{h[1]}: {h[2]}")
        else:
            for f, c in Counter(h[0] for h in live).most_common(8):
                print(f"  {c:4} {f}")
        if SHOW_HISTORY:
            for f, c in sorted(Counter(h[0] for h in hist).items()):
                print(f"  (history) {c:4} {f}")
print(f"== split over lines, outside history: {split}")
print(f"== file names with chief or cos: {len(files_named)}")
if len(files_named) <= 60:
    for f in files_named:
        print(f"  {f}")
if "--dump-lone" in sys.argv:
    print("== LONE")
    for h in lone:
        if not h[0].startswith(HISTORY):
            print(f"{h[0]}:{h[1]}: {h[2]}")
