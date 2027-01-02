"""CR-741 Verifier: compare two requirements reports (C1, C2).

Usage: compare.py <before-report.json> <after-report.json>
"""

import collections
import json
import sys

PREFIX = "StRS-MDOKFSTUDIO-"
SIX = {PREFIX + n for n in ("GFM-001", "PREVIEW-001", "DELIV-002", "TRUST-005", "TRUST-006", "WORK-001")}
REPLACED = {"SwRS-MDOKFSTUDIO-GFM-004", "SwRS-MDOKFSTUDIO-GFM-012"}


def load(path):
    with open(path, encoding="utf-8") as handle:
        report = json.load(handle)
    cases = {r["id"]: r["stakeholder_test_coverage"] for r in report["requirements"] if r["tier"] == "StRS"}
    return report, cases


(before, old), (after, new) = load(sys.argv[1]), load(sys.argv[2])
for name, report, cases in (("before", before, old), ("after", after, new)):
    statuses = collections.Counter(c["status"] for c in cases.values())
    links = {i: sorted(s["id"] for s in c["linked_swrs"] if s["id"] in REPLACED) for i, c in cases.items()}
    print(f"{name}: generated_by={json.dumps(report['generated_by'])}")
    print(f"{name}: use cases={len(cases)} statuses={dict(statuses)}")
    print(f"{name}: requirements total={report['totals']['requirements']} "
          f"fully_traceable={report['totals']['fully_traceable']}/{report['totals']['coverage_target_requirements']}")
    print(f"{name}: use cases linking GFM-004/GFM-012={ {i: v for i, v in links.items() if v} }")

changed = {i: (old.get(i, {}).get("status"), new.get(i, {}).get("status")) for i in set(old) | set(new)}
changed = {i: v for i, v in changed.items() if v[0] != v[1]}
for i in sorted(changed):
    print(f"changed: {i} {changed[i][0]} -> {changed[i][1]}")
print("changed set is exactly the six, each missing -> covered:",
      set(changed) == SIX and set(changed.values()) == {("missing", "covered")})
print("same use case ids in both:", set(old) == set(new))
