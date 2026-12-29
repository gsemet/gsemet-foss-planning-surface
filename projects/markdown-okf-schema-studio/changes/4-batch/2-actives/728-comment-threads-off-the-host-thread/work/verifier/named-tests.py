"""Prints the status of the CR-728 tests in the JUnit reports of the CI unit jobs."""

import re
import sys
import xml.etree.ElementTree as ET

WANTED = re.compile(
    r"CR-728|host thread stays free|comment job|three such deaths|is given up while it waits"
    r"|thread that cannot start|scans? the document|scanned once|onlyPassage",
    re.IGNORECASE,
)

for report in sys.argv[1:]:
    root = ET.parse(report).getroot()
    cases = list(root.iter("testcase"))
    failed = [c for c in cases if c.find("failure") is not None]
    skipped = [c for c in cases if c.find("skipped") is not None]
    print(f"== {report.split('scratch/')[-1]}: {len(cases)} cases, {len(failed)} failed, {len(skipped)} skipped")
    for case in cases:
        name = case.get("name", "")
        if not WANTED.search(name):
            continue
        status = "FAIL" if case.find("failure") is not None else "SKIP" if case.find("skipped") is not None else "pass"
        file = (case.get("file") or "").replace("\\", "/").split("/out/test/")[-1]
        print(f"{status}  {file}: {name}")
