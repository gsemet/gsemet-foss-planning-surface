"""Count the scenarios of the delivery SwRS at a revision, and those with no `@tests_req` marker.

usage: python -I count_scenarios.py <repository> <revision>
"""

import re
import subprocess
import sys

repo, rev = sys.argv[1], sys.argv[2]


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, encoding="utf-8").stdout


scenarios, without_scenarios, retired = {}, [], []
for name in git("ls-tree", "-r", "--name-only", rev, "requirements/tiers/swrs/delivery").splitlines():
    match = re.search(r"(SwRS-[A-Z0-9-]+)\.md$", name)
    if not match:
        continue
    front = git("show", f"{rev}:{name}").split("\n---", 1)[0]
    if re.search(r"^req_lifecycle: (retired|superseded)", front, re.M):
        retired.append(match[1])
        continue
    block = re.search(r"^scenarios:\n((?:[- ].*\n?)+)", front, re.M)
    ids = re.findall(r"^\s*- id: (S\d+)", block[1], re.M) if block else []
    if not ids:
        without_scenarios.append(match[1])
    for sid in ids:
        scenarios[f"{match[1]}#{sid}"] = False

found = git("grep", "-hE", r"@tests_req SwRS-MDOKFSTUDIO-DELIV-[0-9]+#S[0-9]+", rev, "--", "test", "tests", "sphinx/tests")
for line in found.splitlines():
    comment = re.match(r"\s*(?://|#|\*)\s*@tests_req (SwRS-[A-Z0-9-]+#S\d+)", line)
    if comment and comment[1] in scenarios:
        scenarios[comment[1]] = True

missing = sorted(key for key, marked in scenarios.items() if not marked)
behaviours = {key.split("#")[0] for key in scenarios}
print(f"rev {rev}: delivery behaviours with scenarios {len(behaviours)}, retired {retired or 'none'}, without a scenarios list {without_scenarios or 'none'}")
print(f"scenarios {len(scenarios)}, without a @tests_req {len(missing)}: {missing}")
