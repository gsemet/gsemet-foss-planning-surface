"""Checks the tables of the PR body against the base and head of the branch (read as git blobs)."""
import re
import subprocess
import sys

REPO = sys.argv[1]
BODY = sys.argv[2]
BASE = "5f1d5c26ac35be6b16622db01ec3e330406d22f8"
HEAD = "451b8963f0f17778fc2f895f6353d834396d202a"


def git(*args):
    return subprocess.run(["git", "-C", REPO, *args], capture_output=True, text=True, encoding="utf-8").stdout


FILES = [f for f in git("diff", "--name-only", BASE, HEAD, "--", "test").split("\n") if f]
DECL = re.compile(
    r"""^\s*(?:export\s+)?(?:(?:test|it)\(\s*(["'`])(?P<t>.*?)\1|(?:async\s+)?function\s+(?P<f>\w+)|def\s+(?P<d>\w+)|id:\s*["'](?P<i>[^"']+)["'])"""
)
MARK = re.compile(r"@(?:tests|accepts)_req\s+(\S+#S\d+)")
TOP = re.compile(r"""^(?:export\s+)?(?:(?:test|it)\(|(?:async\s+)?function\s|def\s)|^\s{4}id:""")


def parse(rev, path):
    """name -> (markers, body text) of each top-level declaration."""
    lines = git("show", f"{rev}:{path}").split("\n")
    blocks, current, pending = {}, "<file>", []
    blocks[current] = [set(), []]
    for line in lines:
        stripped = line.strip()
        marks = MARK.findall(line)
        if marks and (not line[:1].isspace() or line.startswith(" *") or re.match(r"^\s{4}(//|#)", line) and path.startswith("test/visual")):
            pending += marks
            continue
        if stripped.startswith(("//", "/*", "*", "#", "@")) and not marks:
            continue
        match = DECL.match(line)
        if match and TOP.match(line):
            current = match.group("t") or match.group("f") or match.group("d") or match.group("i")
            blocks.setdefault(current, [set(), []])
            blocks[current][0].update(pending)
            pending = []
        if marks:
            blocks[current][0].update(marks)
            continue
        if stripped:
            blocks[current][1].append(stripped)
    return blocks


base = {f: parse(BASE, f) for f in FILES}
head = {f: parse(HEAD, f) for f in FILES}
body = open(BODY, encoding="utf-8").read()

section = body.split("<summary>The 70 scenarios that had no test</summary>")[1].split("</details>")[0]
problems, rows = [], 0
for line in section.split("\n"):
    row = re.match(r"\| (\d{3}#S\d+) \| (.*) \|$", line)
    if not row:
        continue
    rows += 1
    scenario = "SwRS-MDOKFSTUDIO-TABLE-" + row.group(1)
    for part in row.group(2).split("<br>"):
        item = re.match(r"(marked|written|completed \(and renamed\)|completed): `(.+?)` \((\S+)\)", part)
        if not item:
            problems.append(f"{row.group(1)}: unparsed {part}")
            continue
        kind, name, path = item.groups()
        blocks = head.get(path)
        if blocks is None:
            problems.append(f"{row.group(1)}: {path} not in the diff")
            continue
        if name not in blocks:
            problems.append(f"{row.group(1)}: no declaration '{name}' in {path}")
            continue
        if scenario not in blocks[name][0]:
            problems.append(f"{row.group(1)}: '{name}' has no marker ({path})")
        before = base[path].get(name)
        same = before is not None and before[1] == blocks[name][1]
        if kind == "marked" and not same:
            problems.append(f"{row.group(1)}: 'marked' but the test {'is new' if before is None else 'changed'}: {name}")
        if kind == "written" and before is not None:
            problems.append(f"{row.group(1)}: 'written' but exists on base: {name}")
        if kind == "completed" and (before is None or same):
            problems.append(f"{row.group(1)}: 'completed' but {'new' if before is None else 'body unchanged'}: {name}")
        if kind == "completed (and renamed)" and before is not None:
            problems.append(f"{row.group(1)}: 'renamed' but the name exists on base: {name}")
print("70-table rows:", rows)
print("\n".join(problems) or "70-table: no problem")
print("\n== marker changes per declaration (base -> head), table SwRS only")
for f in FILES:
    for name in sorted(set(base[f]) | set(head[f])):
        old = {m for m in base[f].get(name, [set()])[0] if "SwRS-MDOKFSTUDIO-TABLE" in m}
        new = {m for m in head[f].get(name, [set()])[0] if "SwRS-MDOKFSTUDIO-TABLE" in m}
        lost = sorted(m.split("TABLE-")[1] for m in old - new)
        gained = sorted(m.split("TABLE-")[1] for m in new - old)
        if lost:
            print(f"{f[5:]} | {name[:80]} | -{lost} +{gained}")
