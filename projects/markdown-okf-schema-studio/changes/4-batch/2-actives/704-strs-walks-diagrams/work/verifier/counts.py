"""Count declared StRS paths and their walk markers at one commit, read with git only."""
import re, subprocess, sys, collections

def git(*args):
    return subprocess.run(["git", "-C", sys.argv[1], *args], capture_output=True, text=True, encoding="utf-8").stdout

def docs(commit, prefix):
    for f in git("ls-tree", "-r", "--name-only", commit, "--", "requirements/tiers").split():
        if re.search(rf"/{prefix}-MDOKFSTUDIO-[A-Z]+-\d+\.md$", f):
            yield f, git("show", f"{commit}:{f}")

def markers(commit):
    found = collections.defaultdict(lambda: collections.defaultdict(set))
    out = git("grep", "-nE", "@(tests_req|accepts_req)", commit, "--", ".", ":(exclude)requirements", ":(exclude)*.md")
    for line in out.splitlines():
        _, path, _, text = line.split(":", 3)
        m = re.search(r"@(tests_req|accepts_req)\s+(.*)", text)
        if not m:
            continue
        for ident in re.findall(r"(?:StRS|SwRS)-MDOKFSTUDIO-[A-Z]+-\d+(?:#S\d+)?", m.group(2)):
            found[m.group(1)][ident].add(path)
    return found

for commit in sys.argv[2:]:
    mk = markers(commit)
    allp, diag = [], []
    exempt = []
    for f, text in docs(commit, "StRS"):
        fm = text.split("\n---", 1)[0]
        if re.search(r"^status:\s*(deprecated|retired|superseded)", fm, re.M) or re.search(r"^req_lifecycle:\s*(retired|deprecated|rejected)", fm, re.M):
            continue
        if re.search(r"^acceptance_exemption:\s*true", fm, re.M):
            exempt.append(f)
        ident = re.search(r"^id:\s*(\S+)", fm, re.M).group(1)
        block = re.search(r"^scenarios:\n((?:[ -].*\n)+)", fm + "\n", re.M)
        for sid in re.findall(r"^- id:\s*(S\d+)", block.group(1), re.M) if block else []:
            p = f"{ident}#{sid}"
            allp.append(p)
            if "/strs/diagrams/" in f:
                diag.append(p)
    tested = lambda p: any(not x.startswith("test/integration/") for x in mk["tests_req"].get(p, ()))
    accepted = lambda p: bool(mk["accepts_req"].get(p))
    print(commit[:9], "diagrams paths", len(diag), "tested", sum(map(tested, diag)), "accepted", sum(map(accepted, diag)))
    print(commit[:9], "all paths", len(allp), "gap tested", sum(not tested(p) for p in allp), "gap accepted", sum(not accepted(p) for p in allp), "exemptions", exempt)
    # SwRS scenarios of the diagrams area with no test marker
    total, none, live = 0, [], 0
    for f, text in docs(commit, "SwRS"):
        if "/swrs/diagrams/" not in f:
            continue
        live += 1
        ident = re.search(r"^id:\s*(\S+)", text, re.M).group(1)
        fm = text.split("\n---", 1)[0]
        ids = re.findall(r"^\|\s*(S\d+)\b", text, re.M)
        block = re.search(r"^scenarios:\n((?:[ -].*\n)+)", fm + "\n", re.M)
        if block:
            ids = re.findall(r"^- id:\s*(S\d+)", block.group(1), re.M)
        for sid in dict.fromkeys(ids):
            total += 1
            if not (mk["tests_req"].get(f"{ident}#{sid}") or mk["accepts_req"].get(f"{ident}#{sid}")):
                none.append(f"{ident[-8:]} {sid}")
    print(commit[:9], "diagram SwRS", live, "scenarios", total, "unmarked", len(none), "; ".join(none))
