"""LF bytes of the role cards (references/*.md, top level) per revision, and what guards them."""

import json
import subprocess
import sys

wt = sys.argv[1]
REF = "skills/chantier/references"


def git(*a):
    return subprocess.run(["git", "-C", wt, *a], check=True, capture_output=True).stdout


roles = git("show", "db66052:skills/chantier/roles.yaml").decode()
for rev in ("v0.16.0", "v0.17.0", "511b6e37", "a80a694e", "db66052"):
    names = git("ls-tree", "--name-only", rev, f"{REF}/").decode().split()
    sizes = {n: len(git("cat-file", "blob", f"{rev}:{n}").replace(b"\r\n", b"\n")) for n in names if n.endswith(".md")}
    print(f"{rev}: {len(sizes)} top-level .md, {sum(sizes.values()):,} bytes")

raw = json.loads(git("show", f"a80a694e:{REF}/topics.json"))["topics"]
files = set()
for t in raw.values():
    for r in t["readings"]:
        for form in r.values() if isinstance(r, dict) else [r]:
            files.add(form.split("#")[0])
print("topic readings outside topics/:", sorted(f for f in files if not f.startswith("topics/")))
