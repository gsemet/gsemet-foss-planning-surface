"""What differs, base to head, in each StRS file; and the waivers and approvals at the head.

Usage: strs_diff.py <repository> <base> <head>
"""

import collections
import subprocess
import sys

import yaml

repo, base, head = sys.argv[1:4]


def git(*args):
    return subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True).stdout.decode("utf-8")


def names(rev):
    listed = git("ls-tree", "-r", "--name-only", rev, "--", "requirements/tiers/strs").split()
    return {n for n in listed if n.endswith(".md") and n.rsplit("/", 1)[1] not in ("index.md", "log.md")}


def split(rev, name):
    text = git("show", f"{rev}:{name}").replace("\r\n", "\n")
    front, body = text.removeprefix("---\n").split("\n---\n", 1)
    return yaml.safe_load(front), body, front


before, after = names(base), names(head)
print(f"StRS files: base {len(before)}, head {len(after)}; added {sorted(after - before)}; removed {sorted(before - after)}")
keys = collections.Counter()
unexpected = []
approved = 0
waivers = []
for name in sorted(after):
    old, new = split(base, name), split(head, name)
    meta_old, meta_new = old[0], new[0]
    changed = sorted(k for k in set(meta_old) | set(meta_new) if meta_old.get(k) != meta_new.get(k) or (k in meta_old) != (k in meta_new))
    keys.update(changed)
    other = [k for k in changed if k not in ("tested_in_files", "accepted_in_files")]
    if other or old[1] != new[1]:
        removed = [line for line in old[1].split("\n") if line not in new[1].split("\n")]
        added = [line for line in new[1].split("\n") if line not in old[1].split("\n")]
        unexpected.append((name.rsplit("/", 1)[1], other, {"body_added": added, "body_removed": removed}))
    if meta_new.get("req_lifecycle") == "approved":
        approved += 1
        assert all(meta_old.get(k) == meta_new.get(k) for k in ("approved_by", "approved_at")), name
    if meta_new.get("acceptance_exemption"):
        waivers.append(name)
    # no line of the old frontmatter is rewritten
    lost = [line for line in old[2].split("\n") if line not in new[2].split("\n")]
    if lost:
        unexpected.append((name.rsplit("/", 1)[1], "old frontmatter lines gone", lost))
print(f"frontmatter keys that differ, with the number of files: {dict(keys)}")
print(f"approved StRS at head: {approved}, approved_by and approved_at unchanged in each")
print(f"StRS with acceptance_exemption at head: {waivers}")
print("differences other than the two generated fields:")
for item in unexpected:
    print(f"  {item}")
