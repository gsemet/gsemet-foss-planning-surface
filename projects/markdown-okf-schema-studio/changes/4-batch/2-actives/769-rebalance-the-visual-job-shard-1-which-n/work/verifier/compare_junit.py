"""Compare the JUnit reports of the breakout parts: base run against the PR run.

Usage: python -I compare_junit.py <scratch folder>
"""
import collections
import pathlib
import sys
import xml.etree.ElementTree as ET

scratch = pathlib.Path(sys.argv[1])
MOVED = ("plantUmlDrawnByHostInChromium", "plantUmlPickInChromium", "plantUmlTiesInChromium")


def cases(relative):
    """Every test case as (file below out/test, suite path, name), with its outcome."""
    found = []

    def walk(node, suites):
        for child in node:
            if child.tag == "testsuite":
                walk(child, [*suites, child.get("name")])
            elif child.tag == "testcase":
                file = (child.get("file") or "").split("/out/test/")[-1]
                outcome = ",".join(sorted(c.tag for c in child if c.tag in ("failure", "error", "skipped"))) or "pass"
                found.append(((file, " > ".join(suites), child.get("name")), outcome, float(child.get("time") or 0)))

    walk(ET.parse(scratch / relative).getroot(), [])
    return found


base = cases("artifacts-53200751152/visual/breakout/tests-breakout.xml")
part1 = cases("artifacts-53214396805/visual/breakout/tests-breakout.xml")
part4 = cases("artifacts-53214396805/visual-4/breakout-4/tests-breakout-4.xml")
part2 = cases("artifacts-53214396805/visual-2/breakout-2/tests-breakout-2.xml")
walks = cases("artifacts-53214396805/visual-3/walks/tests-walks.xml")


def stem(key):
    return key[0].rsplit("/", 1)[-1].removesuffix(".test.js")


for label, rows in (("base tests-breakout", base), ("PR tests-breakout", part1), ("PR tests-breakout-4", part4),
                    ("PR tests-breakout-2", part2), ("PR tests-walks", walks)):
    outcomes = dict(collections.Counter(o for _, o, _ in rows))
    print(f"{label}: {len(rows)} cases, {len({k[0] for k, _, _ in rows})} files, outcomes {outcomes}, "
          f"summed {sum(t for *_, t in rows):.0f} s")

print()
for name in MOVED:
    counts = [sum(stem(k) == name for k, _, _ in rows) for rows in (base, part1, part4, part2, walks)]
    print(f"{name}: base part1={counts[0]} PR part1={counts[1]} PR part4={counts[2]} PR part2={counts[3]} PR walks={counts[4]}")

keys = lambda rows: collections.Counter(k for k, _, _ in rows)
union = keys(part1) + keys(part4)
print()
print(f"PR part1 + part4 = {len(part1)} + {len(part4)} = {len(part1) + len(part4)}; base = {len(base)}")
print("in base, missing from PR part1+part4:", sum((keys(base) - union).values()))
print("in PR part1+part4, not in base:", sum((union - keys(base)).values()))
for k, n in (union - keys(base)).items():
    print("   extra", n, k)
for k, n in (keys(base) - union).items():
    print("   missing", n, k)
print("cases in both PR part1 and part4:", sum((keys(part1) & keys(part4)).values()))
print("part4 files:", sorted({stem(k) for k, _, _ in part4}))
print("part4 cases == base cases of the moved files:",
      keys(part4) == collections.Counter(k for k, _, _ in base if stem(k) in MOVED))
print("part1 cases == base cases of the other files:",
      keys(part1) == collections.Counter(k for k, _, _ in base if stem(k) not in MOVED))
print("repeated keys in base:", sum(n - 1 for n in keys(base).values()),
      "| in PR part1+part4:", sum(n - 1 for n in union.values()))
