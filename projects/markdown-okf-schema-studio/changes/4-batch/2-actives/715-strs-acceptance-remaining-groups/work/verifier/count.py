"""Verifier's own count, made without scripts/check_scenario_coverage.py.

Usage: count.py <repository> <git revision> <trace json of that revision>

Reads the requirements of the revision with `git show`, and the trace of okfreq.
"""

import json
import subprocess
import sys

import yaml

repo, rev, trace_path = sys.argv[1:4]
RETIRED = {"deprecated", "superseded"}


def git(*args):
    return subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True).stdout.decode("utf-8-sig")


def requirements(tier):
    names = git("ls-tree", "-r", "--name-only", rev, "--", f"requirements/tiers/{tier}").split()
    names = [n for n in names if n.endswith(".md") and n.rsplit("/", 1)[1] not in ("index.md", "log.md")]
    batch = subprocess.run(
        ["git", "-C", repo, "cat-file", "--batch"],
        input="".join(f"{rev}:{n}\n" for n in names).encode(),
        check=True,
        capture_output=True,
    ).stdout
    at = 0
    out = []
    for name in names:
        end = batch.index(b"\n", at)
        size = int(batch[at:end].split()[2])
        text = batch[end + 1 : end + 1 + size].decode("utf-8-sig").replace("\r\n", "\n")
        at = end + 1 + size + 1
        meta = yaml.load(text.split("\n---\n", 1)[0].removeprefix("---\n"), Loader=yaml.CSafeLoader)
        out.append((name, meta))
    return out


trace = json.load(open(trace_path, encoding="utf-8-sig"))
marks = {}
for m in trace["scenario_markers"]:
    if m["fragment"] is not None:
        marks.setdefault((m["marker"], m["id"], str(m["fragment"])), []).append(m["file"].replace("\\", "/"))

strs = [(n, d) for n, d in requirements("strs") if d.get("req_lifecycle") not in RETIRED]
swrs_all = requirements("swrs")
swrs = [(n, d) for n, d in swrs_all if d.get("req_lifecycle") not in RETIRED]

paths = [(d["id"], str(s["id"])) for _, d in strs for s in d.get("scenarios") or []]
no_paths_declared = [d["id"] for _, d in strs if not d.get("scenarios")]
waived = [d["id"] for _, d in strs if d.get("acceptance_exemption")]
untested = [p for p in paths if ("tests", *p) not in marks]
unaccepted = [p for p in paths if ("accepts", *p) not in marks]
only_integration = [p for p in paths if p not in untested and all(f.startswith("test/integration/") for f in marks[("tests", *p)])]
scen = [(d["id"], str(s["id"]), bool(d.get("annotation_exemption"))) for _, d in swrs for s in d.get("scenarios") or []]
scen_due = [(i, s) for i, s, ex in scen if not ex]
scen_exempt = [(i, s) for i, s, ex in scen if ex]
print(f"revision {git('rev-parse', rev).strip()}")
print(f"live use cases: {len(strs)}; declared paths: {len(paths)}; use cases with no scenarios: {len(no_paths_declared)}; waived: {len(waived)}")
print(f"paths with a tests marker: {len(paths) - len(untested)}; with an accepts marker: {len(paths) - len(unaccepted)}")
print(f"paths whose only tests markers are in test/integration/: {only_integration}")
print(f"live behaviours: {len(swrs)} (all behaviour files {len(swrs_all)}); declared scenarios: {len(scen)}; of non-exempt behaviours: {len(scen_due)}; of exempt: {len(scen_exempt)}")
print(f"non-exempt scenarios with a tests marker: {sum(('tests', *s) in marks for s in scen_due)}; without: {[s for s in scen_due if ('tests', *s) not in marks][:20]}")
print(f"exempt scenarios with a tests marker: {sum(('tests', *s) in marks for s in scen_exempt)}")

# Use cases covered in each mode, live behaviours only.
tested_ids = {i for (verb, i, _f) in marks if verb == "tests"} | set(trace["tested"])
children = {}
for _, d in swrs:
    for parent in d.get("derives_from") or []:
        children.setdefault(parent, []).append(d)


def scenarios_ok(d):
    if d.get("annotation_exemption"):
        return True
    cases = [str(s["id"]) for s in d.get("scenarios") or []]
    return all(("tests", d["id"], c) in marks for c in cases) if cases else d["id"] in tested_ids


former, strict, former_no = 0, 0, []
for _, d in strs:
    kids = children.get(d["id"], [])
    ids = [str(s["id"]) for s in d.get("scenarios") or []]
    if kids and all(k.get("annotation_exemption") or k["id"] in tested_ids for k in kids) and d["id"] in tested_ids:
        former += 1
    else:
        former_no.append(d["id"])
    if kids and all(scenarios_ok(k) for k in kids) and (d.get("acceptance_exemption") or all(("accepts", d["id"], c) in marks for c in ids)):
        strict += 1
print(f"use cases covered, former mode: {former}/{len(strs)} (not covered: {former_no}); strict mode: {strict}/{len(strs)}")

if len(sys.argv) > 4:
    print("\nPaths of the table of exceptions (section 3):")
    table = "TRUST-005:S2 TRUST-006:S1 WORK-007:S1 DELIV-002:* DELIV-003:* DELIV-004:* DELIV-001:* DELIV-005:* DELIV-006:* DELIV-007:* EMBED-001:* REVIEW-008:S1 PREVIEW-014:S2"
    for item in table.split():
        short, which = item.split(":")
        full = f"StRS-MDOKFSTUDIO-{short}"
        for i, s in paths:
            if i == full and which in ("*", s):
                folders = lambda verb: sorted({f.rsplit("/", 1)[0] for f in marks.get((verb, i, s), [])})
                print(f"{short}#{s}: tested in {folders('tests')}; accepted in {folders('accepts')}")
