"""Counts of C1, C9, C10 and C13 over one tree. Usage: python -I counts.py <repo> <git-ref>

Reads the files of <git-ref> (git ls-tree / git show), never the working tree."""
import re
import subprocess
import sys

repo, ref = sys.argv[1], sys.argv[2]


def git(*args):
    return subprocess.run(["git", "-C", repo, "-c", "core.quotepath=false", *args], check=True,
                          capture_output=True).stdout.decode("utf-8", "replace")


files = git("ls-tree", "-r", "--name-only", ref).split("\n")
# one batch read of every blob under test/, scripts/ and requirements/
wanted = [f for f in files if f.startswith(("test/", "tests/", "requirements/tiers/"))]
proc = subprocess.run(["git", "-C", repo, "cat-file", "--batch"],
                      input="".join(f"{ref}:{f}\n" for f in wanted).encode("utf-8"),
                      capture_output=True, check=True).stdout
blobs, pos = {}, 0
for name in wanted:
    end = proc.index(b"\n", pos)
    size = int(proc[pos:end].split()[-1])
    blobs[name] = proc[end + 1:end + 1 + size].decode("utf-8", "replace")
    pos = end + 2 + size


def front(text):
    return text.split("\n---", 1)[0]


def scenarios(text):
    block = re.search(r"^scenarios:\n((?:[- ] .*\n|  .*\n)*)", front(text) + "\n", re.M)
    return re.findall(r"^- id: (S\d+)", block.group(1), re.M) if block else []


def live(text):
    m = re.search(r"^req_lifecycle: *(\S+)", front(text), re.M)
    return m.group(1) if m else "?"


reqs = {}
for name, text in blobs.items():
    m = re.match(r"requirements/tiers/(strs|swrs)/.*/((?:StRS|SwRS)-MDOKFSTUDIO-[A-Z]+-\d+)\.md$", name)
    if m:
        reqs[m.group(2)] = {"tier": m.group(1), "life": live(text), "scen": scenarios(text), "text": text,
                            "exempt": bool(re.search(r"^acceptance_exemption: *true", front(text), re.M))}

marker = re.compile(r"^\s*(?://|#|\*|/\*)\s*@(tests_req|accepts_req)\s+(.*)$")
ident = re.compile(r"((?:StRS|SwRS)-MDOKFSTUDIO-[A-Z]+-\d+)(#S\d+)?")
marks = {"tests_req": {}, "accepts_req": {}}
for name, text in blobs.items():
    if name.startswith("requirements/"):
        continue
    for number, line in enumerate(text.split("\n"), 1):
        m = marker.match(line)
        if not m:
            continue
        for rid, frag in ident.findall(m.group(2)):
            marks[m.group(1)].setdefault(rid + frag, []).append(f"{name}:{number}")

retired = {"retired", "deprecated", "superseded", "rejected"}
strs = {r: v for r, v in reqs.items() if v["tier"] == "strs" and v["life"] not in retired}
paths = [(r, s) for r, v in sorted(strs.items()) for s in v["scen"]]


def tested(r, s):
    return [w for w in marks["tests_req"].get(f"{r}#{s}", []) if not w.startswith("test/integration/")]


def accepted(r, s):
    return marks["accepts_req"].get(f"{r}#{s}", [])


tables = [(r, s) for r, s in paths if "-TABLE-" in r]
print(f"ref {ref} = {git('rev-parse', ref).strip()}")
print("lifecycles of StRS:", sorted({v['life'] for v in reqs.values() if v['tier'] == 'strs'}))
print(f"C1 all scopes: paths {len(paths)}, without Tested by {sum(not tested(*p) for p in paths)}, "
      f"without Accepted by {sum(not accepted(*p) for p in paths)}")
print(f"C1 tables: paths {len(tables)}, with tests_req outside integration {sum(bool(tested(*p)) for p in tables)}, "
      f"with accepts_req {sum(bool(accepted(*p)) for p in tables)}")
for r, s in tables:
    print(f"  {r}#{s} tested={tested(r, s)} accepted={accepted(r, s)}")

swrs = {r: v for r, v in reqs.items() if v["tier"] == "swrs" and "-TABLE-" in r and v["life"] not in retired}
pairs = [(r, s) for r, v in sorted(swrs.items()) for s in v["scen"]]
unmarked = [(r, s) for r, s in pairs if f"{r}#{s}" not in marks["tests_req"]]
print(f"C9: table SwRS {len(swrs)}, scenarios {len(pairs)}, without tests_req {len(unmarked)} "
      f"on {len({r for r, _ in unmarked})} SwRS")
for r, s in unmarked:
    print(f"  unmarked {r}#{s}")
dangling = sorted(k for kind in marks for k in marks[kind]
                  if "-TABLE-" in k and "#" in k and (k.split("#")[0] not in reqs or k.split("#")[1] not in reqs[k.split("#")[0]]["scen"]))
print(f"markers naming a table scenario that does not exist: {dangling}")

# C10: every test path a table SwRS names (frontmatter or body) exists
named = re.compile(r"\b((?:test|tests)/[A-Za-z0-9_./\-]+\.(?:ts|py|mjs|js|md|json|sh))\b")
missing = []
total = 0
for r, v in sorted(swrs.items()):
    for path in sorted(set(named.findall(v["text"]))):
        total += 1
        if path not in files:
            missing.append((r, path))
print(f"C10: test paths named by table SwRS {total}, missing {len(missing)}")
for r, path in missing:
    print(f"  missing {r}: {path}")
# bare file names (no folder) in the notes
bare = re.compile(r"(?<![\w/.\-])([A-Za-z0-9_\-.]+\.(?:test\.ts|py))\b")
names = {f.rsplit("/", 1)[-1] for f in files}
odd = sorted({(r, n) for r, v in swrs.items() for n in bare.findall(v["text"]) if n not in names})
print(f"C10 bare test file names not found: {odd}")
print("C13: StRS with acceptance_exemption true:", [r for r, v in reqs.items() if v["tier"] == "strs" and v["exempt"]])
