"""C1 and C11 counts over a git revision of the project. Usage: counts.py <repo> <rev>..."""
import re
import subprocess
import sys

repo, revs = sys.argv[1], sys.argv[2:]


def git(*args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, encoding="utf-8", errors="replace").stdout


for rev in revs:
    declared = {}  # (id, Sn) for StRS
    swrs = {}  # (id, Sn) for SwRS of EMBED
    tiers = [f for f in git("ls-tree", "-r", "--name-only", rev, "requirements/tiers").splitlines() if f.endswith(".md")]
    for f in tiers:
        name = f.rsplit("/", 1)[-1][:-3]
        strs = name.startswith("StRS-")
        if not (strs or name.startswith("SwRS-MDOKFSTUDIO-EMBED-")):
            continue
        front = git("show", f"{rev}:{f}").split("\n---", 1)[0]
        block = re.search(r"^scenarios:\n((?:[ -].*\n?)*)", front, re.M)
        ids = re.findall(r"^\s*-\s*id:\s*(S\d+)\b", block.group(1), re.M) if block else []
        for s in ids:
            (declared if strs else swrs)[(name, s)] = f
    marks = {"tests_req": {}, "accepts_req": {}}
    for line in git("grep", "-n", "-I", "-E", "@(tests|accepts)_req", rev, "--", "test", "src", "scripts", "sphinx").splitlines():
        _, path, _, text = line.split(":", 3)
        for verb in marks:
            if "@" + verb in text:
                for m in re.finditer(r"((?:StRS|SwRS)-MDOKFSTUDIO-[A-Z]+-\d+)#(S\d+)", text.split("@" + verb, 1)[1]):
                    marks[verb].setdefault((m[1], m[2]), []).append(path)
    tested = {k for k in declared if any(not p.startswith("test/integration/") for p in marks["tests_req"].get(k, []))}
    accepted = {k for k in declared if marks["accepts_req"].get(k)}
    print(f"rev {rev}: StRS paths {len(declared)}, without Tested by {len(declared) - len(tested)}, without Accepted by {len(declared) - len(accepted)}")
    for k in sorted(declared):
        if "-EMBED-" in k[0]:
            print(f"  {k[0]}#{k[1]} tests={sorted(set(marks['tests_req'].get(k, [])))} accepts={sorted(set(marks['accepts_req'].get(k, [])))}")
    none = sorted(k for k in swrs if not marks["tests_req"].get(k))
    print(f"  EMBED SwRS {len({k[0] for k in swrs})}, scenarios {len(swrs)}, without a test marker {len(none)} {none}")
