"""Count the declared paths of the StRS at a revision, and those with a Tested by / Accepted by marker.

usage: python -I count_paths.py <repository> <revision>
"""

import re
import subprocess
import sys
from collections import defaultdict

repo, rev = sys.argv[1], sys.argv[2]


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, encoding="utf-8", check=True).stdout


files = git("ls-tree", "-r", "--name-only", rev).splitlines()
paths: dict[str, list[str]] = {}
scope_of: dict[str, str] = {}
exempt = []
for name in files:
    match = re.fullmatch(r"requirements/tiers/strs/([^/]+)/(StRS-[^/]+)\.md", name)
    if not match:
        continue
    front = git("show", f"{rev}:{name}").split("\n---", 1)[0]
    if re.search(r"^req_lifecycle: (retired|superseded|deprecated)", front, re.M):
        continue
    if re.search(r"^acceptance_exemption: true", front, re.M):
        exempt.append(match[2])
    block = re.search(r"^scenarios:\n((?:[- ].*\n?)+)", front, re.M)
    paths[match[2]] = re.findall(r"^\s*- id: (S\d+)", block[1], re.M) if block else []
    scope_of[match[2]] = match[1]

# Markers: comment lines of test folders only.
found = subprocess.run(
    ["git", "-C", repo, "grep", "-nE", r"@(tests|accepts)_req StRS-[A-Z0-9-]+#S[0-9]+", rev, "--", "test", "tests", "sphinx/tests"],
    capture_output=True, text=True, encoding="utf-8",
).stdout
tested, accepted = defaultdict(set), defaultdict(set)
for line in found.splitlines():
    _, file, _, text = line.split(":", 3)
    comment = re.match(r"\s*(?://|#|\*)\s*@(tests|accepts)_req (StRS-[A-Z0-9-]+)#(S\d+)", text)
    if not comment:
        continue
    kind, key = comment[1], f"{comment[2]}#{comment[3]}"
    if kind == "tests":
        if not file.startswith("test/integration/"):
            tested[key].add(file)
    else:
        accepted[key].add(file)

all_keys = [f"{sid}#{s}" for sid, ss in paths.items() for s in ss]
delivery = sorted(f"{sid}#{s}" for sid, ss in paths.items() if scope_of[sid] == "delivery" for s in ss)
print(f"rev {rev}: delivery StRS {sum(1 for s in scope_of.values() if s == 'delivery')}, paths {len(delivery)}, "
      f"tested {sum(1 for k in delivery if tested[k])}, accepted {sum(1 for k in delivery if accepted[k])}")
for key in delivery:
    print(f"  {key}: tested={sorted(tested[key]) or '-'} accepted={sorted(accepted[key]) or '-'}")
print(f"all scopes: paths {len(all_keys)}, without Tested by {sum(1 for k in all_keys if not tested[k])}, "
      f"without Accepted by {sum(1 for k in all_keys if not accepted[k])}")
print(f"acceptance_exemption: true: {exempt or 'none'}")
