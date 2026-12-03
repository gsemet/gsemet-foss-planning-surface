"""Independent LFS check of the squash. Reads git objects only; writes nothing."""
import re, subprocess, sys

OLD = ["d972a0b9254f0338b4a5c7d18bc9259402c6aafc",
       "77a68d6d4ef9af552e20cfbad68c03aa314fb4c8",
       "4cd2203f05f0fa7b77ffad121ca6c41fbcdfe661"]
NEW = "146e768040e1accf25f223c748bb8f94fdb82c15"
SPEC = b"version https://git-lfs.github.com/spec/"

def git(*args, data=None):
    return subprocess.run(["git", *args], input=data, capture_output=True, check=True).stdout

def pointers(commit):
    """{path: oid} of every LFS pointer in the whole tree of a commit."""
    entries = []
    for rec in git("ls-tree", "-r", "-z", "--full-tree", commit).split(b"\0"):
        if rec:
            meta, path = rec.split(b"\t", 1)
            _mode, kind, sha = meta.split()
            if kind == b"blob":
                entries.append((sha, path.decode()))
    out = git("cat-file", "--batch", data=b"".join(s + b"\n" for s, _ in entries))
    pos, found = 0, {}
    for _sha, path in entries:
        end = out.index(b"\n", pos)
        size = int(out[pos:end].split()[2])
        blob = out[end + 1:end + 1 + size]
        pos = end + 1 + size + 1
        if blob.startswith(SPEC):
            found[path] = re.search(rb"oid sha256:([0-9a-f]{64})", blob).group(1).decode()
    return found, len(entries)

new, blobs = pointers(NEW)
base, _ = pointers(NEW + "^")
print(f"new tree: {blobs} blobs, {len(new)} LFS pointers, {len(set(new.values()))} distinct oids; "
      f"added or changed against parent: {sum(1 for p, o in new.items() if base.get(p) != o)}")
rejected_all = set()
for c in OLD:
    tree, _ = pointers(c)
    parent, _ = pointers(c + "^")
    changed = {p: o for p, o in tree.items() if parent.get(p) != o}
    differing = {p: o for p, o in changed.items() if new.get(p) != o}
    print(f"{c[:8]}: LFS pointers added or changed {len(changed)}, differing from the final file {len(differing)}")
    if c == OLD[0]:
        rejected_all = set(differing.values())
        for p, o in sorted(differing.items()):
            print(f"  {o} {p}")
print(f"rejected oids of d972a0b9: {len(rejected_all)}; referenced by a pointer of the new tree: "
      f"{len(rejected_all & set(new.values()))}")
open(sys.argv[1], "w", newline="\n").write("".join(o + "\n" for o in sorted(rejected_all)))
