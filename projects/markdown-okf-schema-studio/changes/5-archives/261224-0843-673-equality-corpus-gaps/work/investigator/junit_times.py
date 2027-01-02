"""Print, per shard, the seconds of each top-level test (one per document and runner) of a JUnit report."""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path(sys.argv[1])
for report in sorted(root.glob("*/equality/tests-equality.xml")):
    tree = ET.parse(report).getroot()
    print("==", report.parts[-3])
    for suite in tree:
        if suite.tag not in ("testsuite", "testcase"):
            continue
        cases = suite.findall("testcase")
        names = sorted({c.get("name") for c in cases})
        print(f"  {float(suite.get('time', 0)):8.1f} s  {len(cases):3d} cases  {suite.get('name')}")
