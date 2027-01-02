"""Print each merged pull request's known-gap lines. Usage: <prs.jsonl>."""

import json
import re
import sys

pulls = {}
with open(sys.argv[1], encoding="utf-8") as handle:
    for row in handle:
        history = json.loads(row)["data"]["repository"]["object"]["history"]
        for node in history["nodes"]:
            for pull in node["associatedPullRequests"]["nodes"]:
                pulls[pull["number"]] = pull
# Only the pull requests of the release range: 1.18.0 was PR numbers below 750.
numbers = sorted(n for n in pulls if n >= 752)
print(len(numbers), "pull requests")
for number in numbers:
    body = pulls[number]["body"].split("Release notes (rendered)")[0].replace("\r\n", "\n")
    match = re.search(r"^#{2,3} [^\n]*(?:Known|Limits|Not covered|Out of scope)[^\n]*\n(.*?)(?=^#{2,3} |^<details|^---|\Z)", body, re.M | re.S | re.I)
    if not match:
        continue
    text = " | ".join(line.strip() for line in match[1].splitlines() if line.strip())
    print(f"#{number}: {text[:420]}")
