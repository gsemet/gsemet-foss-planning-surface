"""Match the 1.19.0 CHANGELOG lines against the commits since v1.18.0. Usage: <CHANGELOG> <prs.jsonl> <commits.txt>."""

import json
import re
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding="utf-8")
body = re.split(r"^## 1\.19\.0[^\n]*\n", text, maxsplit=1, flags=re.M)[1]
body = re.split(r"^## 1\.18\.0", body, maxsplit=1, flags=re.M)[0]
lines = [x for x in body.splitlines() if x.startswith("- ")]

history = {}
for raw in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines():
    for node in json.loads(raw)["data"]["repository"]["object"]["history"]["nodes"]:
        history[node["oid"]] = node
in_range = {}
for row in Path(sys.argv[3]).read_text(encoding="utf-8").splitlines():
    sha, author, subject = row.split("|", 2)
    full = [o for o in history if o.startswith(sha)]
    assert len(full) == 1, (sha, full)
    node = history[full[0]]
    pulls = [p["number"] for p in node["associatedPullRequests"]["nodes"]]
    in_range[full[0]] = (author, subject, pulls)

named = {}
problems = []
for number, line in enumerate(lines, 1):
    group = line[line.rfind("(") :]
    commits = re.findall(r"(?:commits? |, )([0-9a-f]{7,40})\b", group)
    prs = [int(x) for x in re.findall(r"#(\d+)", " ".join(re.findall(r"PRs? #\d+(?:,? (?:and )?#\d+)*", group)))]
    crs = re.findall(r"CR-(\d+)", group)
    found = []
    for c in commits:
        hit = [o for o in in_range if o.startswith(c)]
        if len(hit) != 1:
            problems.append(f"L{number}: commit {c} not in range")
        else:
            found.append(hit[0])
            named.setdefault(hit[0], []).append(number)
    if not commits:
        problems.append(f"L{number}: no commit: {group[:120]}")
    if not prs:
        problems.append(f"L{number}: no PR: {group[:120]}")
    for o in found:
        if in_range[o][2] and prs and not set(in_range[o][2]) & set(prs):
            problems.append(f"L{number}: commit {o[:9]} is of PR {in_range[o][2]}, line says {prs}")
    for pr in prs:
        if not any(pr in v[2] for v in in_range.values()):
            problems.append(f"L{number}: PR #{pr} has no commit in range")
    print(f"L{number} CR={crs} PR={prs} | {line[:110]}")
    for o in found:
        print(f"      {o[:9]} {in_range[o][2]} {in_range[o][1]}")

print("\n== PROBLEMS")
print("\n".join(problems) or "none")
print("\n== feat/fix/perf commits no line names (by sha)")
line_prs = set()
for line in lines:
    group = line[line.rfind("(") :]
    line_prs.update(int(x) for x in re.findall(r"#(\d+)", group))
for o, (author, subject, pulls) in in_range.items():
    if re.match(r"(feat|fix|perf)(\(|!|:)", subject) and o not in named:
        print(o[:9], pulls, "PR-on-a-line" if set(pulls) & line_prs else "PR-ON-NO-LINE", subject)
