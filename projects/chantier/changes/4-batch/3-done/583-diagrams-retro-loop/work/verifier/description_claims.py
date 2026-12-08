"""Description pass: which changed drawings changed their <desc>, and which strings, markers and
roles each gained between the base and the head.

Usage: python -I description_claims.py <worktree> <base sha> <head sha>
"""

import re
import subprocess
import sys
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding="utf-8")
worktree, base, head = sys.argv[1:4]


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", worktree, *args], check=True, capture_output=True).stdout


def read(sha: str, path: str):
    root = ET.fromstring(git("show", f"{sha}:{path}"))
    desc = [" ".join("".join(e.itertext()).split()) for e in root.iter() if e.tag.endswith("}desc")]
    texts = [" ".join("".join(e.itertext()).split()) for e in root.iter() if e.tag.endswith("}text")]
    markers = [
        (e.get("d") or f"{e.get('x1')},{e.get('y1')}-{e.get('x2')},{e.get('y2')}", e.get("marker-start"), e.get("marker-end"))
        for e in root.iter()
        if e.get("marker-start") or e.get("marker-end")
    ]
    return desc, texts, markers


changed = git("diff", "--name-only", base, head).decode().split()
svgs = [p for p in changed if p.endswith(".svg")]
print(f"changed svg: {len(svgs)}, texts: {len([p for p in changed if p.endswith('-texts.md')])}, other: {len([p for p in changed if not (p.endswith('.svg') or p.endswith('-texts.md'))])}")
for path in svgs:
    before, after = read(base, path), read(head, path)
    print(f"{path}: desc count {len(before[0])}->{len(after[0])}, desc changed={before[0] != after[0]}")

for name in ("batch-flow", "batch-flow-server"):
    before, after = read(base, f"docs/{name}.svg"), read(head, f"docs/{name}.svg")
    print(f"== {name}")
    print("  texts removed:", [t for t in before[1] if t not in after[1]])
    print("  texts added:", [t for t in after[1] if t not in before[1]])
    print("  arrows removed:", [m for m in before[2] if m not in after[2]])
    print("  arrows added:", [m for m in after[2] if m not in before[2]])
    new_desc = " ".join(after[0])
    old_desc = " ".join(before[0])
    sentences = lambda s: re.split(r"(?<=\.) ", s)
    print("  desc sentences added:", [s for s in sentences(new_desc) if s not in sentences(old_desc)])
