"""List, per diagram SwRS, its scenarios and the tests that mark each one.

Usage: python scenario_markers.py <repository> [--text] [--only N,N] [--unmarked]
"""
import pathlib
import re
import sys

repo = pathlib.Path(sys.argv[1])
args = sys.argv[2:]
text_wanted = "--text" in args
unmarked_only = "--unmarked" in args
only = None
if "--only" in args:
    only = {int(n) for n in args[args.index("--only") + 1].split(",")}

marker = re.compile(r"@tests_req\s+(SwRS-MDOKFSTUDIO-DIAG-(\d{3}))(#S(\d+))?")
title_of = re.compile(r"""(?:\btest|\bit)(?:\.\w+)?\(\s*(["'`])((?:(?!\1).)*)\1""")

found = {}
for folder in ("test", "tests", "scripts", "sphinx"):
    root = repo / folder
    if not root.is_dir():
        continue
    for path in root.rglob("*"):
        if path.suffix not in {".ts", ".py", ".mjs", ".js"} or "node_modules" in path.parts:
            continue
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        for index, line in enumerate(lines):
            for hit in marker.finditer(line):
                name = ""
                for after in lines[index + 1 : index + 14]:
                    match = title_of.search(after)
                    if match:
                        name = match.group(2)[:110]
                        break
                    stripped = after.strip()
                    if stripped and not stripped.startswith(("//", "*", "/*", "#", "@")):
                        name = stripped[:110]
                        break
                key = (int(hit.group(2)), int(hit.group(4)) if hit.group(4) else None)
                found.setdefault(key, []).append(f"{path.relative_to(repo).as_posix()}:{index + 1} | {name}")

total = unmarked = 0
for number in range(1, 49):
    file = repo / f"requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-{number:03d}.md"
    text = file.read_text(encoding="utf-8")
    title = re.search(r"^title:\s*(.*)$", text, re.M).group(1)
    lifecycle = re.search(r"^req_lifecycle:\s*(.*)$", text, re.M).group(1)
    blocks = re.split(r"^(?=###? )", text, flags=re.M)
    scenarios = []
    for block in blocks:
        match = re.match(r"### Scenario S(\d+)([^\n]*)\n(.*)", block, re.S)
        if match:
            scenarios.append((int(match.group(1)), match.group(2).strip(), match.group(3).strip()))
    total += len(scenarios)
    missing = [s for s in scenarios if (number, s[0]) not in found]
    unmarked += len(missing)
    if only and number not in only:
        continue
    if unmarked_only and not missing:
        continue
    print(f"\n## DIAG-{number:03d} [{lifecycle}] {title}")
    for sid, head, body in scenarios:
        marks = found.get((number, sid), [])
        if unmarked_only and marks:
            continue
        print(f"  S{sid} {head}" + ("" if marks else "   <<< NO MARKER"))
        if text_wanted:
            for body_line in body.splitlines():
                if body_line.strip():
                    print(f"      {body_line}")
        for mark in marks:
            print(f"      - {mark}")
    for (n, sid), marks in found.items():
        if n == number and sid is not None and sid not in {s[0] for s in scenarios}:
            print(f"  S{sid} UNDECLARED {marks}")

print(f"\nscenarios: {total}, without a test marker: {unmarked}")
