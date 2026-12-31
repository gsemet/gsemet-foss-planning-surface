"""Check that each quoted proof pointer of docs/protective-rules.md resolves in the file it names.

usage: python check_pointers.py <repo> [<git rev>]   (read-only; with a rev, reads that tree)
"""
from __future__ import annotations

import ast
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(sys.argv[1])
REV = sys.argv[2] if len(sys.argv) > 2 else None
REFS = "skills/chantier/references/"
CLI = "skills/chantier/scripts/cli/src/chantier/"


def git(*args: str) -> str:
    out = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, check=True)
    return out.stdout.decode("utf-8")


def read(path: str) -> str | None:
    if REV:
        try:
            return git("show", f"{REV}:{path}")
        except subprocess.CalledProcessError:
            return None
    file = REPO / path
    return file.read_text("utf-8") if file.is_file() else None


def flat(text: str) -> str:
    return " ".join(text.split())


def literals(tree: ast.AST) -> list[str]:
    out = []
    for node in ast.walk(tree):
        if isinstance(node, ast.JoinedStr):
            out.append("".join(v.value if isinstance(v, ast.Constant) else "{}" for v in node.values))
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            out.append(node.value)
    return out


files = git("ls-tree", "-r", "--name-only", REV) if REV else git("ls-files", "-co", "--exclude-standard")
all_files = files.splitlines()
messages = [
    flat(s)
    for f in all_files
    if f.startswith(CLI) and f.endswith(".py") and (text := read(f)) is not None
    for s in literals(ast.parse(text))
]
floor = flat(" ".join(read(f) or "" for f in all_files if f.endswith("floor.md")))

POINTER = re.compile(
    r'(?P<src>floor \d+|refusal of `[^`]+`(?: and `[^`]+`)?|`[^`]+`(?: \([^)]*\))?) '
    r'"(?P<quote>.+?)"(?=;|\)| \(|, |\. | \||$)'
)

doc = read("docs/protective-rules.md")
assert doc is not None
count = 0
broken = []
for number, line in enumerate(doc.splitlines(), 1):
    if not line.startswith("|"):
        continue
    home = line.rstrip(" |").split("| ", 4)[-1]
    for m in POINTER.finditer(home):
        src, quote = m["src"], flat(m["quote"])
        count += 1
        if src.startswith("floor"):
            found = quote in floor
        elif src.startswith("refusal"):
            found = any(quote in s for s in messages)
        else:
            name = src.split("`")[1]
            places = [REFS + name, name, REFS + "topics/" + name]
            text = next((t for p in places if (t := read(p)) is not None), None)
            if text is None:
                found = False
            else:
                found = quote in flat(text)
        if not found:
            broken.append(f"  :{number} {src} \"{quote}\"")

print(f"{REV or 'worktree'}: {count} quoted pointers, {len(broken)} unresolved")
print("\n".join(broken))
