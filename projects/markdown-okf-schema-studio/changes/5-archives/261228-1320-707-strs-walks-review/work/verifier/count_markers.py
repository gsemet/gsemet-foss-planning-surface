"""Counts, at one git revision, the StRS paths and SwRS scenarios with and without a test marker."""
import re
import subprocess
import sys

repo, rev = sys.argv[1], sys.argv[2]


def git(*args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, encoding="utf-8").stdout


paths = {}  # (id, "S1") for every live StRS
scenarios = {}  # for every live review SwRS
acceptance_exempt = []
for name in git("ls-tree", "-r", "--name-only", rev, "requirements/tiers").split("\n"):
    m = re.search(r"/(StRS|SwRS)-MDOKFSTUDIO-([A-Z]+)-(\d+)\.md$", name)
    if not m:
        continue
    text = git("show", f"{rev}:{name}")
    front = text.split("\n---", 1)[0]
    if re.search(r"^status: (deprecated|superseded|retired)|^req_lifecycle: (deprecated|superseded|retired|rejected)", front, re.M):
        continue
    ident = name.rsplit("/", 1)[1][:-3]
    if "acceptance_exemption: true" in front:
        acceptance_exempt.append(ident)
    block = re.search(r"^scenarios:\n((?:(?:[ -].*)?\n)+)", front + "\n", re.M)
    ids = re.findall(r"^\s*- id: (S\d+)\s*$", block.group(1), re.M) if block else []
    for sid in ids:
        if m.group(1) == "StRS":
            paths[(ident, sid)] = m.group(2)
        elif m.group(2) == "REVIEW":
            scenarios[(ident, sid)] = True

marked = {"tests_outside_integration": set(), "accepts": set(), "tests_any": set()}
out = git("grep", "-I", "-E", "@(tests|accepts)_req", rev, "--", "test", "tests", "sphinx")
for line in out.split("\n"):
    m = re.match(r"^[^:]+:([^:]+):(.*)$", line)
    if not m:
        continue
    file, body = m.group(1), m.group(2)
    tag = re.search(r"@(tests|accepts)_req\s+(.*)$", body)
    if not tag:
        continue
    for ident, refs in re.findall(r"((?:StRS|SwRS)-MDOKFSTUDIO-[A-Z]+-\d+)((?:#S\d+)(?:(?:,\s*#?|#)S\d+)*)?", tag.group(2)):
        for sid in re.findall(r"S\d+", refs or ""):
            if tag.group(1) == "accepts":
                marked["accepts"].add((ident, sid))
            else:
                marked["tests_any"].add((ident, sid))
                if not file.startswith("test/integration/"):
                    marked["tests_outside_integration"].add((ident, sid))

review = [p for p, scope in paths.items() if scope == "REVIEW"]
print(f"rev {git('rev-parse', rev).strip()}")
print(f"review StRS paths: {len(review)}")
print(f"  with tests_req outside test/integration: {sum(p in marked['tests_outside_integration'] for p in review)}")
print(f"  with accepts_req: {sum(p in marked['accepts'] for p in review)}")
print(f"all scopes: paths {len(paths)}; without Tested by {sum(p not in marked['tests_outside_integration'] for p in paths)}; "
      f"without Accepted by {sum(p not in marked['accepts'] for p in paths)}")
missing = sorted(s for s in scenarios if s not in marked["tests_any"] and s not in marked["accepts"])
print(f"review SwRS scenarios: {len(scenarios)} on {len({s[0] for s in scenarios})} SwRS; with no test marker: {len(missing)}")
print(f"  with no tests_req at all: {len([s for s in scenarios if s not in marked['tests_any']])}")
for ident, sid in missing[:80]:
    print(f"    {ident}#{sid}")
dangling = sorted(x for x in (marked["tests_any"] | marked["accepts"])
                  if "-REVIEW-" in x[0] and x not in scenarios and x not in paths)
print(f"markers naming a review scenario or path that does not exist: {dangling}")
print(f"acceptance_exemption: true on: {acceptance_exempt}")
