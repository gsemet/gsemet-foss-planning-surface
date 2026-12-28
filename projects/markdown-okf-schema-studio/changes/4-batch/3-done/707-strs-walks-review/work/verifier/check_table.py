"""Checks the PR table of review scenarios that had no test against the two trees.

python -I check_table.py <repository> <base rev> <head rev> <file holding the PR body>
"""
import re
import subprocess
import sys

repo, base, head, body_file = sys.argv[1:5]


def git(*args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, encoding="utf-8", errors="replace").stdout


def scenarios(rev):
    found = set()
    names = git("ls-tree", "-r", "--name-only", rev, "requirements/tiers/swrs").split("\n")
    for name in names:
        m = re.search(r"SwRS-MDOKFSTUDIO-REVIEW-(\d+)\.md$", name)
        if not m:
            continue
        front = git("show", f"{rev}:{name}").split("\n---", 1)[0]
        if re.search(r"^(status|req_lifecycle): (deprecated|superseded|retired|rejected)", front, re.M):
            continue
        for sid in re.findall(r"^\s*- id: (S\d+)\s*$", front, re.M):
            found.add((m.group(1), sid))
    return found


def markers(rev):
    by_file = {}
    for line in git("grep", "-I", "-E", "@(tests|accepts)_req", rev, "--", "test", "tests", "sphinx").split("\n"):
        m = re.match(r"^[^:]+:([^:]+):(.*)$", line)
        if not m:
            continue
        for number, refs in re.findall(r"SwRS-MDOKFSTUDIO-REVIEW-(\d+)((?:#S\d+)(?:(?:,\s*#?|#)S\d+)*)", m.group(2)):
            for sid in re.findall(r"S\d+", refs):
                by_file.setdefault(m.group(1), set()).add((number, sid))
    return by_file


head_markers = markers(head)
marked = lambda by_file: set().union(*by_file.values())
unmarked_base = scenarios(base) - marked(markers(base))
rows = []
for line in open(body_file, encoding="utf-8"):
    m = re.match(r"^\| (\d{3})#(S\d+) \| ([^:|]+): (.*?) *\|\s*$", line)
    if m:
        rows.append(((m.group(1), m.group(2)), m.group(3).strip(), m.group(4)))
listed = {row[0] for row in rows}
print(f"base review scenarios with no marker: {len(unmarked_base)}; table rows: {len(rows)}; distinct: {len(listed)}")
print(f"unmarked at base, not in the table: {sorted(unmarked_base - listed)}")
print(f"in the table, marked at base or unknown: {sorted(listed - unmarked_base)}")
bad = []
for ident, file, title in rows:
    path = file if file.startswith(("test/", "tests/", "sphinx/")) else f"test/{file}"
    if not path.endswith((".ts", ".py", ".js", ".mjs")):
        path += ".test.ts"
    if ident not in head_markers.get(path, set()):
        bad.append((ident, path, "no marker of this scenario in the file"))
        continue
    text = git("show", f"{head}:{path}")
    wanted = re.sub(r" \(\+\d+ more\)$", "", title).strip()
    if wanted.replace('"', "") not in text.replace('\\"', "").replace('"', ""):
        bad.append((ident, path, f"name not found: {wanted}"))
print(f"rows that the head tree does not bear out: {len(bad)}")
for item in bad:
    print("  ", item)
