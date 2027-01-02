"""Verifier probe: compare the cases of the equality reports of two CI runs (JUnit XML, data only).

Run: python -I junit_compare.py <before artifacts folder> <after artifacts folder>
"""

import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path


def read(folder: str):
    cases, times = {}, {}
    for report in sorted(Path(folder).glob("reports-equality-*/equality/tests-equality.xml")):
        shard = report.parts[-3].split("-")[2]
        for suite in ET.parse(report).getroot().iter("testsuite"):
            kind = "Studio" if "Studio" in suite.get("name") else "page"
            document = suite.get("name").split(": ", 1)[1]
            times[(shard, kind)] = times.get((shard, kind), 0.0) + float(suite.get("time"))
            for case in suite.findall("testcase"):
                key = (kind, document, case.get("name"))
                assert key not in cases, f"run twice: {key}"
                skipped = case.find("skipped")
                failed = case.find("failure") is not None
                state = skipped.get("type") if skipped is not None else ("failed" if failed else "passed")
                message = case.find("failure").get("message") if failed else ""
                cases[key] = (shard, state, failed, message)
    return cases, times


before, before_times = read(sys.argv[1])
after, after_times = read(sys.argv[2])
for label, cases, times in (("before", before, before_times), ("after", after, after_times)):
    print(f"{label}: {len(cases)} cases {dict(Counter((k[0], v[1]) for k, v in cases.items()))}")
    for shard in "1234":
        print(f"  shard {shard}: Studio {times.get((shard, 'Studio'), 0):.0f} s, page {times.get((shard, 'page'), 0):.0f} s")
print(f"removed: {sorted(set(before) - set(after))}")
added = sorted(set(after) - set(before))
print(f"added: {len(added)}")
for key, count in Counter((k[0], k[1]) for k in added).items():
    print(f"  {key}: {count}")
print(f"state changed: {[(k, before[k][1], after[k][1]) for k in set(before) & set(after) if before[k][1] != after[k][1]]}")
print(f"failed and not a to-do: {[k for k, v in after.items() if v[1] == 'failed']}")
for document in ("docs/how-we-test.md", "docs/user/review-comments.md"):
    for kind in ("page", "Studio"):
        rows = {k[2]: v for k, v in after.items() if k[:2] == (kind, document)}
        print(f"{kind} {document}: {len(rows)} cases, shard {sorted({v[0] for v in rows.values()})}, "
              f"{dict(Counter(v[1] for v in rows.values()))}, to-dos that failed {sum(v[2] for v in rows.values())}")
        if kind == "Studio":
            for name, v in rows.items():
                if v[2]:
                    print(f"    {name}: {v[3][:120]!r}")
