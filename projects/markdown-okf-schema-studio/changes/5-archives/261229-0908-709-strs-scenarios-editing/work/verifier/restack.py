"""Compare the CR's patch before and after a restack: the added and removed lines of each file."""

import collections
import subprocess
import sys

REPO = sys.argv[1]
OLD = (sys.argv[2], sys.argv[3])
NEW = (sys.argv[4], sys.argv[5])


def patch(base, head):
    text = subprocess.run(
        ["git", "-C", REPO, "diff", "--no-renames", "-U0", base, head],
        capture_output=True, check=True, encoding="utf-8", errors="replace",
    ).stdout
    files = collections.defaultdict(collections.Counter)
    name = None
    header = False
    for line in text.split("\n"):
        if line.startswith("diff --git "):
            name = line.split(" b/", 1)[1]
            files[name]
            header = True
        elif line.startswith("@@"):
            header = False
        elif not header and line[:1] in ("+", "-"):
            files[name][line] += 1
    return files


old, new = patch(*OLD), patch(*NEW)
print("files: old", len(old), "new", len(new))
print("only old", sorted(set(old) - set(new)))
print("only new", sorted(set(new) - set(old)))
differ = [f for f in sorted(set(old) & set(new)) if old[f] != new[f]]
print("files whose added or removed lines differ:", differ)
for f in differ:
    for label, delta in (("only old", old[f] - new[f]), ("only new", new[f] - old[f])):
        for line, count in delta.items():
            if f == "package.json" or f.endswith("test_workflows.py"):
                before = set(line.replace('"', " ").replace(",", " ").split())
                print(f"  {f} [{label}] x{count}: {len(line)} chars, {len(before)} words")
            else:
                print(f"  {f} [{label}] x{count}: {line[:220]}")


def names(rev, path, anchor):
    text = subprocess.run(
        ["git", "-C", REPO, "show", f"{rev}:{path}"],
        capture_output=True, check=True, encoding="utf-8",
    ).stdout
    line = next(l for l in text.split("\n") if anchor in l)
    return set(line.replace('"', " ").replace(",", " ").replace("(", " ").split())


for path, anchor in (("package.json", '"test:breakout"'), ("test/build/test_workflows.py", 'for name in ("tableBreakout"')):
    ob, oh = names(OLD[0], path, anchor), names(OLD[1], path, anchor)
    nb, nh = names(NEW[0], path, anchor), names(NEW[1], path, anchor)
    print(path, "old added", sorted(oh - ob), "removed", sorted(ob - oh))
    print(path, "new added", sorted(nh - nb), "removed", sorted(nb - nh))

markers = subprocess.run(
    ["git", "-C", REPO, "grep", "-nE", "^(<<<<<<<|>>>>>>>)( |$)", NEW[1], "--", "."],
    capture_output=True, encoding="utf-8", errors="replace",
)
print("conflict markers:", markers.stdout.strip() or "none")
