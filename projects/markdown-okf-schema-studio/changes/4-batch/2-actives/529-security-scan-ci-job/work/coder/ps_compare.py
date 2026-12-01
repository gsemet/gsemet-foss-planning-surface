"""Print the findings of one or two plugin-scanner JSON reports and compare them.

Usage: python -I ps_compare.py <report.json> [<other-report.json>]
"""

import json
import sys
from collections import Counter


def load(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def keys(report):
    return sorted(
        (f["severity"], f["ruleId"], str(f.get("filePath")), str(f.get("lineNumber")))
        for f in report["findings"]
    )


first = load(sys.argv[1])
print("tool_version:", first.get("tool_version"))
print("top-level keys:", sorted(first))
print("grade:", first.get("grade"), "score:", first.get("score"))
print("summary:", json.dumps(first.get("summary")))
print("skippedTargets:", json.dumps(first.get("skippedTargets")))
print("findings:", len(first["findings"]), dict(Counter(f["severity"] for f in first["findings"])))
for key in keys(first):
    print("  ", " | ".join(key))
if len(sys.argv) > 2:
    other = load(sys.argv[2])
    print("same findings:", keys(first) == keys(other))
    print("same finding objects:", first["findings"] == other["findings"])
    differing = sorted(k for k in set(first) | set(other) if first.get(k) != other.get(k))
    print("top-level keys that differ:", differing)
