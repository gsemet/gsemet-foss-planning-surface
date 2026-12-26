"""Verifier count: live StRS paths with @tests_req (outside test/integration/) and @accepts_req, at two revisions.

Usage: python -I count_paths.py <repository> <base revision> <head revision>
Reads committed files only (git show, git grep); writes nothing.
"""
import collections
import re
import subprocess
import sys

REPO, BASE, HEAD = sys.argv[1], sys.argv[2], sys.argv[3]
MARKER = re.compile(r"@(tests_req|accepts_req)\s+((?:StRS|SwRS)-[A-Z0-9-]+#S\d+)")


def git(*args):
    return subprocess.run(["git", "-C", REPO, *args], check=True, capture_output=True, text=True, encoding="utf-8").stdout


def scenarios(rev, tier):
    found, lifecycles = {}, collections.Counter()
    for path in git("ls-tree", "-r", "--name-only", rev, "--", f"requirements/tiers/{tier}").splitlines():
        text = git("show", f"{rev}:{path}")
        if not text.startswith("---"):
            continue
        front = text.split("\n---", 1)[0]
        ident = re.search(r"^id: (\S+)$", front, re.M)
        if not ident or not ident.group(1).lower().startswith(tier[:-1]):
            continue
        life = re.search(r"^req_lifecycle: (\S+)", front, re.M)
        life = life.group(1) if life else "?"
        lifecycles[life] += 1
        if life in ("retired", "deprecated", "rejected", "superseded", "removed", "obsolete"):
            continue
        block = re.search(r"^scenarios:\n((?:[- ].*\n?)+)", front, re.M)
        for number in re.findall(r"^- id: (S\d+)", block.group(1) if block else "", re.M):
            found[f"{ident.group(1)}#{number}"] = path
    return found, lifecycles


def markers(rev):
    tested, tested_integration, accepted = collections.defaultdict(set), collections.defaultdict(set), collections.defaultdict(set)
    for line in git("grep", "-n", "-E", "@(tests_req|accepts_req)", rev, "--", ".", ":!requirements", ":!.agents").splitlines():
        _, path, _, code = line.split(":", 3)
        for verb, ident in MARKER.findall(code):
            if verb == "accepts_req":
                accepted[ident].add(path)
            elif path.startswith("test/integration/"):
                tested_integration[ident].add(path)
            else:
                tested[ident].add(path)
    return tested, tested_integration, accepted


for label, rev in (("base", BASE), ("head", HEAD)):
    paths, life = scenarios(rev, "strs")
    tested, integration, accepted = markers(rev)
    trust = sorted(p for p in paths if "-TRUST-" in p)
    print(f"== {label} {git('rev-parse', '--short', rev).strip()} StRS lifecycles {dict(life)}")
    print(f"all scopes: {len(paths)} paths, without Tested by {sum(p not in tested for p in paths)}, "
          f"without Accepted by {sum(p not in accepted for p in paths)}")
    print(f"trust: {len(trust)} paths in {len({p.split('#')[0] for p in trust})} StRS, "
          f"with tests_req outside test/integration/ {sum(p in tested for p in trust)}, "
          f"with accepts_req {sum(p in accepted for p in trust)}")
    for p in trust:
        print(f"  {p}: tested {sorted(tested.get(p, []))} accepted {sorted(accepted.get(p, []))}")

# C12: every scenario of the live trust SwRS has a test, and no trust test marker names a missing scenario.
for label, rev in (("base", BASE), ("head", HEAD)):
    paths, life = scenarios(rev, "swrs")
    tested, integration, accepted = markers(rev)
    trust = {p for p in paths if "-TRUST-" in p}
    marked = {i for d in (tested, integration, accepted) for i in d if i.startswith("SwRS-") and "-TRUST-" in i}
    covered = {i for d in (tested, integration) for i in d}
    print(f"== {label} trust SwRS: {len({p.split('#')[0] for p in trust})} live, {len(trust)} scenarios, "
          f"with tests_req {len(trust & covered)}, without {sorted(trust - covered)}, "
          f"markers naming no live scenario {sorted(marked - trust)}")
