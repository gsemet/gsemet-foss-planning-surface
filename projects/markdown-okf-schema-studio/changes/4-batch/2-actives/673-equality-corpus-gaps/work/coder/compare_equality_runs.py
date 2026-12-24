"""Per shard, the seconds of the Studio and page suites of two runs, and the test case names that differ.

Usage: python -I compare_equality_runs.py <reports of the old run> <reports of the new run>
"""

import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

STUDIO = "an edited Studio is the loaded Studio"


def read(root, shard):
    report = Path(root) / f"reports-equality-{shard}-attempt-1" / "equality" / "tests-equality.xml"
    tree = ET.parse(report).getroot()
    seconds, cases = Counter(), Counter()
    for suite in tree.iter("testsuite"):
        kind = "Studio" if suite.get("name").startswith(STUDIO) else "other"
        seconds[kind] += float(suite.get("time", 0))
    # Cases at any depth, those outside a suite included, with the file that runs them.
    parents = {child: parent for parent in tree.iter() for child in parent}
    for case in tree.iter("testcase"):
        parent = parents[case]
        suite = parent.get("name", "") if parent.tag == "testsuite" else ""
        file = (case.get("file") or "").replace("\\", "/").rsplit("/", 1)[-1]
        cases[(file, suite, case.get("name"))] += 1
    return seconds, cases


def main(old_root, new_root):
    for shard in range(1, 5):
        old_seconds, old_cases = read(old_root, shard)
        new_seconds, new_cases = read(new_root, shard)
        print(f"== shard {shard}")
        for label, seconds, cases in (("old", old_seconds, old_cases), ("new", new_seconds, new_cases)):
            print(f"  {label}: Studio {seconds['Studio']:.1f} s, other suites {seconds['other']:.1f} s, {sum(cases.values())} cases")
        for sign, difference in (("-", old_cases - new_cases), ("+", new_cases - old_cases)):
            for (file, suite, name), count in sorted(difference.items()):
                print(f"  {sign} {count}x {file} | {suite} | {name}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
