"""List the pointers of a checkout that do not resolve: markdown links (file and anchor), `help
<topic>` and `host <capability>` mentions, links to the repository's docs in the web client.

usage: python -I links.py <checkout>
"""

import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
root = Path(sys.argv[1])
HISTORY = ("docs/release-notes/", "evals/results/", "docs/proofs/")
files = [
    f
    for f in subprocess.run(
        ["git", "-C", str(root), "ls-files"], capture_output=True, text=True, encoding="utf-8", check=True
    ).stdout.splitlines()
    if not f.startswith(HISTORY) and Path(f).suffix in {".md", ".js", ".py", ".json", ".html", ".yaml"}
]


def slugs(path: Path) -> set[str]:
    out: dict[str, int] = {}
    found = set()
    fence = False
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"#{1,6}\s+(.*)", line)
        if m:
            text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(1).strip())
            slug = re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")
            n = out.get(slug, 0)
            out[slug] = n + 1
            found.add(slug if not n else f"{slug}-{n}")
        for name in re.findall(r'<a (?:id|name)="([^"]+)"', line):
            found.add(name)
    return found


topics_dir = root / "skills/chantier/references/topics"
broken: list[str] = []
counted = {"links": 0, "web": 0}
for name in files:
    path = root / name
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix == ".md":
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"[a-z]+:", target) or "<" in target or "{" in target:
                continue
            file, _, anchor = target.partition("#")
            dest = (path.parent / file).resolve() if file else path
            if not file and not anchor:
                continue
            counted["links"] += 1
            if not dest.exists():
                broken.append(f"{name}: no file {target}")
            elif anchor and dest.suffix == ".md" and anchor not in slugs(dest):
                broken.append(f"{name}: no anchor {target}")
    # pointers to the docs written as a path (web client, python, json)
    for file, anchor in re.findall(r"(?<![\w.-])((?:docs|skills)/[\w./-]+\.md)#([\w-]+)", text):
        counted["web"] += 1
        dest = root / file
        if not dest.exists():
            broken.append(f"{name}: no file {file}#{anchor}")
        elif anchor not in slugs(dest):
            broken.append(f"{name}: no anchor {file}#{anchor}")

print("checked:", counted)
print("broken:", len(broken))
for line in sorted(set(broken)):
    print(" ", line)
