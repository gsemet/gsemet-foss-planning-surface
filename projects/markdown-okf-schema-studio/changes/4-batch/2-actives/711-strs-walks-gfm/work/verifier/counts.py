"""Verifier's own counts for C1, C8, C9 and the marker repairs, on a given git ref."""
import re
import subprocess
import sys

REPO = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-711"


def git(*args):
    return subprocess.run(["git", "-C", REPO, *args], capture_output=True, check=True).stdout.decode("utf-8", "replace")


def main(head, base):
    for ref in (base, head):
        files = git("ls-tree", "-r", "--name-only", ref).splitlines()
        markers = {"tests_req": {}, "accepts_req": {}}
        for name in files:
            if not (name.startswith("test/") or name.startswith("tests/")) or not name.endswith((".ts", ".py", ".js", ".mjs")):
                continue
            text = git("show", f"{ref}:{name}")
            for number, line in enumerate(text.splitlines(), 1):
                for verb, rid in re.findall(r"^\s*(?://|#)\s*@(tests_req|accepts_req)\s+([A-Za-z]+-MDOKFSTUDIO-[A-Z]+-\d+(?:#S\d+)?)", line):
                    markers[verb].setdefault(rid, []).append(f"{name}:{number}")

        paths, scen = [], []
        for name in files:
            found = re.match(r"requirements/tiers/(strs|swrs)/[^/]+/(\w+-MDOKFSTUDIO-[A-Z]+-\d+)\.md$", name)
            if not found:
                continue
            text = git("show", f"{ref}:{name}")
            front = text.split("\n---", 1)[0]
            if re.search(r"^(status|req_lifecycle):\s*(superseded|retired|deprecated|obsolete)", front, re.M):
                continue
            block = re.search(r"^scenarios:\s*\n((?:(?:- |  ).*\n?)+)", front + "\n", re.M)
            ids = re.findall(r"^- id:\s*(S\d+)", block.group(1), re.M) if block else []
            (paths if found.group(1) == "strs" else scen).extend((found.group(2), s) for s in ids)

        gfm = [p for p in paths if "-GFM-" in p[0]]
        walked = [p for p in gfm if any(w.startswith("test/walks/") for w in markers["tests_req"].get(f"{p[0]}#{p[1]}", []))]
        accepted = [p for p in gfm if markers["accepts_req"].get(f"{p[0]}#{p[1]}")]
        no_test = [p for p in paths if not [w for w in markers["tests_req"].get(f"{p[0]}#{p[1]}", []) if not w.startswith("test/integration/")]]
        no_accept = [p for p in paths if not markers["accepts_req"].get(f"{p[0]}#{p[1]}")]
        gfm_scen = [s for s in scen if "-GFM-" in s[0]]
        unmarked = [f"{r.split('STUDIO-')[1]}#{s}" for r, s in gfm_scen if not markers["tests_req"].get(f"{r}#{s}")]
        visual = [w for rid, where in markers["tests_req"].items() if rid.startswith("StRS-MDOKFSTUDIO-GFM") for w in where if w.startswith("test/visual/")]
        print(f"== {ref}")
        print(f"paths declared {len(paths)}, gfm {len(gfm)}, gfm walked {len(walked)}, gfm accepted {len(accepted)}")
        print(f"paths without Tested by {len(no_test)}, without Accepted by {len(no_accept)}")
        print(f"gfm SwRS live {len({r for r, _ in gfm_scen})}, scenarios {len(gfm_scen)}, unmarked {len(unmarked)}: {' '.join(unmarked)}")
        print(f"StRS GFM markers under test/visual: {visual}")
        if ref == head:
            for p in gfm:
                key = f"{p[0]}#{p[1]}"
                print(f"  {key}: tests {markers['tests_req'].get(key)} accepts {markers['accepts_req'].get(key)}")
            known = {f"{r}#{s}" for r, s in scen}
            bad = sorted(k for k in markers["tests_req"] if k.startswith("SwRS-MDOKFSTUDIO-GFM") and "#" in k and k not in known)
            print(f"gfm markers naming no live scenario: {bad}")
            for key in ("GFM-015#S2", "GFM-009#S4"):
                print(f"  {key}: {markers['tests_req'].get('SwRS-MDOKFSTUDIO-' + key)}")


main(*sys.argv[1:3])
