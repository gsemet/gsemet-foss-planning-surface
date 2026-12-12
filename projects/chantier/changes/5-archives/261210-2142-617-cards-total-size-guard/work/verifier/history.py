"""Measures before the cleanup (4d12a5b), and the per-topic figures raised between 511b6e37 and a80a694e."""

import json
import re
import subprocess
import sys

wt = sys.argv[1]
REF = "skills/chantier/references"


def git(*a):
    return subprocess.run(["git", "-C", wt, *a], check=True, capture_output=True).stdout


def blob(rev, name):
    return git("cat-file", "blob", f"{rev}:{name}").replace(b"\r\n", b"\n")


for rev in ("4d12a5b", "v0.16.0", "511b6e37", "db66052"):
    names = git("ls-tree", "-r", "--name-only", rev, "--", f"{REF}/topics").decode().split()
    cards = [n for n in git("ls-tree", "--name-only", rev, f"{REF}/").decode().split() if n.endswith(".md")]
    print(f"{rev}: topics {sum(len(blob(rev, n)) for n in names):,}; role cards (top-level .md) {sum(len(blob(rev, n)) for n in cards):,}")


def figures(rev):
    text = git("show", f"{rev}:skills/chantier/scripts/cli/tests/test_help_topics.py").decode()
    block = re.search(r'_FIGURES = """(.*?)"""', text, re.S).group(1)
    return {w.split("=")[0]: int(w.split("=")[1]) for w in block.split()}


a, b = figures("511b6e37"), figures("a80a694e")
print("figures raised 511b6e37..a80a694e:", sum(1 for k in a if k in b and b[k] > a[k]), "; lowered:", sum(1 for k in a if k in b and b[k] < a[k]))
for rev in ("511b6e37", "db66052"):
    n = [t for t in json.loads(git("show", f"{rev}:{REF}/topics.json"))["topics"].values() if "review_by" in t]
    print(f"{rev}: {len(n)} topics with review_by")
