"""Checks C1, C11, C13 and C17 against git trees. Arguments: the worktree, the specification."""

import re
import subprocess
import sys

worktree, spec = sys.argv[1:3]
HEAD, BASE = "7f437c17c60ebf99e5430b9cfe04c77fce412e35", "db8e52007b21210a1d6f0c206dcab422546edcf3"


def git(*args):
    return subprocess.run(["git", "-C", worktree, *args], capture_output=True, text=True,
                          encoding="utf-8", check=False).stdout


def tree(ref, prefix):
    return [p for p in git("ls-tree", "-r", "--name-only", ref, prefix).splitlines() if p]


def show(ref, path):
    return git("show", f"{ref}:{path}")


def front(text):
    return text.split("---", 2)[1]


def markers(ref, tag):
    out = git("grep", "-hnE", f"@{tag} +[A-Za-z0-9#-]+", ref, "--", "test", "src")
    out = git("grep", "-nE", f"@{tag} +[A-Za-z0-9#-]+", ref, "--", "test", "src")
    found = []
    for line in out.splitlines():
        _, path, number, text = line.split(":", 3)
        for match in re.finditer(r"[SwtR]{3,4}-MDOKFSTUDIO-[A-Z]+-\d+(?:#S\d+)?", text):
            found.append((match.group(0), path, int(number)))
    return found


for ref, label in ((BASE, "base"), (HEAD, "head")):
    paths = []
    for file in tree(ref, "requirements/tiers/strs"):
        if not re.search(r"StRS-.*\.md$", file):
            continue
        meta = front(show(ref, file))
        if re.search(r"^req_lifecycle: *(deprecated|retired|obsolete|superseded)", meta, re.M):
            continue
        block = re.search(r"^scenarios:\n((?:[ -].*\n)+)", meta, re.M)
        if not block:
            continue
        ident = re.search(r"(StRS-MDOKFSTUDIO-[A-Z]+-\d+)", file).group(1)
        for sid in re.findall(r"^- *(?:id: *)?(S\d+)\b", block.group(1), re.M):
            paths.append((f"{ident}#{sid}", file))
    tests = markers(ref, "tests_req")
    accepts = markers(ref, "accepts_req")
    tested = {m for m, p, _ in tests if not p.startswith("test/integration/")}
    walked = {m for m, p, _ in tests if p.startswith("test/walks/")}
    accepted = {m for m, _, _ in accepts}
    mdext = [p for p, f in paths if "/markdown-extensions/" in f]
    print(f"--- {label} {ref[:7]}: {len(paths)} paths over all scopes; "
          f"without Tested by {sum(p not in tested for p, _ in paths)}; "
          f"without Accepted by {sum(p not in accepted for p, _ in paths)}")
    print(f"    markdown-extensions paths {len(mdext)}: {mdext}; with tests_req in test/walks/ "
          f"{sum(p in walked for p in mdext)}; with accepts_req {sum(p in accepted for p in mdext)}")
    for p in mdext:
        print("   ", p, "tests:", [f"{f}:{n}" for m, f, n in tests if m == p],
              "accepts:", [f"{f}:{n}" for m, f, n in accepts if m == p])

print("--- C11: scenarios of the MDEXT SwRS and their markers at head")
tests = markers(HEAD, "tests_req")
total = missing = 0
files = [f for f in tree(HEAD, "requirements/tiers/swrs/markdown-extensions") if re.search(r"SwRS-.*\.md$", f)]
for file in files:
    text = show(HEAD, file)
    ident = re.search(r"(SwRS-MDOKFSTUDIO-MDEXT-\d+)", file).group(1)
    block = re.search(r"^scenarios:\n((?:[ -].*\n)+)", front(text), re.M)
    ids = re.findall(r"^- *(?:id: *)?(S\d+)\b", block.group(1), re.M) if block else []
    for sid in ids:
        total += 1
        where = [f"{p.removeprefix('test/')}:{n}" for m, p, n in tests if m == f"{ident}#{sid}"]
        missing += not where
        print(f"{ident[-9:]}#{sid}: {where}")
print(f"{len(files)} SwRS, {total} scenarios, {missing} with no marker")

print("--- C13: Main paths of MDEXT-001 against the fenced block of section 5")
strs = "requirements/tiers/strs/markdown-extensions/StRS-MDOKFSTUDIO-MDEXT-001.md"
body = show(HEAD, strs).replace("\r\n", "\n")
got = body.split("### Main paths\n", 1)[1].split("<!-- okf:links:start -->", 1)[0].strip("\n")
with open(spec, encoding="utf-8") as handle:
    source = handle.read().replace("\r\n", "\n")
want = source.split("```markdown\n", 1)[1].split("\n```", 1)[0].strip("\n")
print("equal:", got == want, "| characters", len(got), len(want), "| lines", len(got.split("\n")))
print("SwRS citations in the text:", len(re.findall(r"SwRS-MDOKFSTUDIO-", got)))

print("--- C17")
changed = git("diff", "--name-only", BASE, HEAD).split()
print("files under src/:", [f for f in changed if f.startswith("src/")])
print("StRS files changed:", [f.rsplit("/", 1)[1] for f in changed if "/tiers/strs/" in f])
print("acceptance_exemption: true at head:",
      git("grep", "-lE", "^acceptance_exemption: *true", HEAD, "--", "requirements/tiers").split())
print("files over 1500 lines among changed tests:",
      [(f, n) for f in changed if f.startswith("test/") for n in [show(HEAD, f).count("\n")] if n > 1500])
print("mystFeatures.test.ts lines:", show(HEAD, "test/core/render/mystFeatures.test.ts").count("\n"))
