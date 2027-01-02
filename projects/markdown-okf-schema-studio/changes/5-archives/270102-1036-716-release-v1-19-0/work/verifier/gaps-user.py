"""Print the known-gap bullets past the first 420 characters that are not about tests or measures. Usage: <prs.jsonl>."""

import json
import re
import sys

pulls = {}
with open(sys.argv[1], encoding="utf-8") as handle:
    for row in handle:
        for node in json.loads(row)["data"]["repository"]["object"]["history"]["nodes"]:
            for pull in node["associatedPullRequests"]["nodes"]:
                pulls[pull["number"]] = pull
skip = re.compile(r"UNVERIFIED|\bCI\b|just |\btest|\brun\b|\bruns\b|measur|campaign|acceptance|requirement|machine|security|finding|advisor|crafted|token", re.I)
for number in sorted(n for n in pulls if n >= 752):
    body = pulls[number]["body"].split("Release notes (rendered)")[0].replace("\r\n", "\n")
    match = re.search(r"^#{2,3} [^\n]*(?:Known|Limits|Not covered|Out of scope)[^\n]*\n(.*?)(?=^#{2,3} |^<details|^---|\Z)", body, re.M | re.S | re.I)
    if not match:
        continue
    seen = 0
    for bullet in re.split(r"\n(?=\s*[-*] )", match[1].strip()):
        start, seen = seen, seen + len(bullet) + 3
        text = " ".join(bullet.split())
        if start > 300 and not skip.search(text) and "Generated with" not in text:
            print(f"#{number}: {text[:200]}")
