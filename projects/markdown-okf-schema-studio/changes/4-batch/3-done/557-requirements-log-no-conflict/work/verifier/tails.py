"""Verifier probe: how often the shipped log's entries share their last or first body line.

Usage: python -I tails.py <log.md>
"""

import collections
import re
import sys

text = open(sys.argv[1], encoding="utf-8").read()
entries = []
for chunk in re.split(r"(?m)^(?=##)", text):
    lines = [line for line in chunk.split("\n") if line.strip()]
    if chunk.startswith("### ") and len(lines) > 1:
        entries.append(lines)
for label, index in (("last", -1), ("first body", 1)):
    counts = collections.Counter(entry[index] for entry in entries)
    shared = {line: n for line, n in counts.items() if n > 1}
    print(f"{len(entries)} entries; {sum(shared.values())} share their {label} line with another entry")
    for line, n in sorted(shared.items(), key=lambda item: -item[1])[:6]:
        print(f"  {n}x {line[:130]}")
