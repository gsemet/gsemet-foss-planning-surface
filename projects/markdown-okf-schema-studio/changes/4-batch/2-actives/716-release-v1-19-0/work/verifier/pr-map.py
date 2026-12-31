"""Map each feat/fix/perf commit since v1.18.0 to a pull request a 1.19.0 line names, by headline.

Usage: <CHANGELOG> <commits.txt> <prs-out.json>. Reads the pull requests with `gh api graphql`.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding="utf-8")
body = re.split(r"^## 1\.19\.0[^\n]*\n", text, maxsplit=1, flags=re.M)[1]
body = re.split(r"^## 1\.18\.0", body, maxsplit=1, flags=re.M)[0]
named = set()
for line in body.splitlines():
    if line.startswith("- "):
        named.update(int(x) for x in re.findall(r"#(\d+)", line[line.rfind("(") :]))
named.discard(828)  # an issue

numbers = sorted(named)
pulls = {}
for start in range(0, len(numbers), 20):
    fields = " ".join(
        f"p{n}: pullRequest(number:{n}) {{ number title body merged commits(first:100) {{ totalCount nodes {{ commit {{ messageHeadline }} }} }} }}"
        for n in numbers[start : start + 20]
    )
    query = f'query {{ repository(owner:"gsemet",name:"markdown-okf-schema-studio") {{ {fields} }} }}'
    out = subprocess.run(["gh", "api", "graphql", "-f", f"query={query}"], capture_output=True, check=True).stdout
    for pull in json.loads(out.decode("utf-8"))["data"]["repository"].values():
        pulls[pull["number"]] = pull
Path(sys.argv[3]).write_text(json.dumps(pulls), encoding="utf-8")

print("pull requests named:", len(named), "read:", len(pulls), "not merged:", [n for n, p in pulls.items() if not p["merged"]])
print("truncated:", [n for n, p in pulls.items() if p["commits"]["totalCount"] > 100])
total = 0
missing = []
for row in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines():
    sha, _, subject = row.split("|", 2)
    if not re.match(r"(feat|fix|perf)(\(|!|:)", subject):
        continue
    total += 1
    hits = [
        n
        for n, p in pulls.items()
        if any(subject.startswith(c["commit"]["messageHeadline"].rstrip("…")) for c in p["commits"]["nodes"])
    ]
    if not hits:
        missing.append(f"{sha} {subject}")
    else:
        print(sha, hits, subject[:80])
print("feat/fix/perf commits:", total, "with no named pull request:", len(missing))
print("\n".join(missing))
