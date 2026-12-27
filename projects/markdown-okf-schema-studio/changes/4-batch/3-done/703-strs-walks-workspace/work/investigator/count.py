"""Count StRS paths and SwRS scenarios against the markers, in the current directory or argv[1] (a git ref)."""
import re
import subprocess
import sys

import collections

ref = sys.argv[1] if len(sys.argv) > 1 else "HEAD"


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout.decode("utf-8", "replace")


files = git("ls-tree", "-r", "--name-only", ref).splitlines()
# One batch read of every file that can hold a requirement or a marker.
wanted = [f for f in files if f.startswith(("requirements/tiers/strs/", "requirements/tiers/swrs/", "test/", "src/", "scripts/", "sphinx/", "tests/"))
          and f.endswith((".md", ".ts", ".py", ".js", ".mjs"))]
proc = subprocess.run(["git", "cat-file", "--batch"], input="".join(f"{ref}:{f}\n" for f in wanted).encode(), capture_output=True, check=True).stdout
text, pos = {}, 0
for f in wanted:
    end = proc.index(b"\n", pos)
    size = int(proc[pos:end].split()[2])
    text[f] = proc[end + 1:end + 1 + size].decode("utf-8", "replace")
    pos = end + size + 2

reqs = {}
for f, body in text.items():
    if not f.startswith("requirements/tiers/") or not f.endswith(".md"):
        continue
    head = body.split("\n---", 1)[0]
    ident = re.search(r"^id: (\S+)", head, re.M)
    if not ident:
        continue
    life = re.search(r"^req_lifecycle: (\S+)", head, re.M)
    status = re.search(r"^status: (\S+)", head, re.M)
    block = re.search(r"^scenarios:\n((?:[- ] .*\n|\n)+)", head + "\n", re.M)
    reqs[ident[1]] = dict(
        scope=f.split("/")[3],
        tier=f.split("/")[2],
        life=life[1] if life else "",
        status=status[1] if status else "",
        scen=re.findall(r"^- id: (S\d+)", block[1], re.M) if block else [],
        exempt="acceptance_exemption: true" in head,
    )

marks = collections.defaultdict(list)  # (kind, req#S) -> files
for f, body in text.items():
    if f.startswith("requirements/"):
        continue
    for m in re.finditer(r"@(tests_req|accepts_req)\s+([^\n]*)", body):
        for ident, s in re.findall(r"((?:StRS|SwRS)-MDOKFSTUDIO-[A-Z]+-\d+)#(S\d+)", m[2]):
            marks[(m[1], f"{ident}#{s}")].append(f)


def live(r):
    return r["life"] not in ("retired", "deprecated", "removed", "rejected") and r["status"] not in ("retired", "deprecated", "removed")


print("lifecycle values:", collections.Counter((r["tier"], r["life"], r["status"]) for r in reqs.values()))
for label, sel in (("all", lambda r: True), ("workspace", lambda r: r["scope"] == "workspace")):
    strs = {k: r for k, r in reqs.items() if r["tier"] == "strs" and live(r) and sel(r)}
    paths = [f"{k}#{s}" for k, r in strs.items() for s in r["scen"]]
    no_t = [p for p in paths if not [f for f in marks[("tests_req", p)] if not f.startswith("test/integration/")]]
    no_a = [p for p in paths if not marks[("accepts_req", p)]]
    print(f"{label}: StRS {len(strs)} paths {len(paths)} without Tested by {len(no_t)} without Accepted by {len(no_a)} exempt {sum(r['exempt'] for r in strs.values())}")
    if label == "workspace":
        for p in paths:
            print("  ", p[-12:], "T", marks[("tests_req", p)], "A", marks[("accepts_req", p)])

sw = {k: r for k, r in reqs.items() if r["tier"] == "swrs" and live(r) and r["scope"] == "workspace"}
scen = [f"{k}#{s}" for k, r in sw.items() for s in r["scen"]]
missing = [p for p in scen if not marks[("tests_req", p)]]
print(f"workspace SwRS {len(sw)} scenarios {len(scen)} without @tests_req {len(missing)}")
by = collections.defaultdict(list)
for p in missing:
    k, s = p.split("#")
    by[k[-8:]].append(s)
print(dict(by))
unknown = sorted({k[1] for k, v in marks.items() if v and "WORK" in k[1] and (k[1].split("#")[0] not in reqs or k[1].split("#")[1] not in reqs[k[1].split("#")[0]]["scen"])})
print("markers naming no scenario:", unknown)
