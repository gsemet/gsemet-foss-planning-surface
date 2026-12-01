"""Copy (read-only on the source) the live planning surface's records into two scratch surfaces,
one for the base code and one for the head code, each with a shared clone of the code repository.

usage: copy_live.py <live surface root> <code repository> <destination>
"""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

LIVE, CODE, DEST = (Path(a).resolve() for a in sys.argv[1:4])
PROJECT = Path("projects/chantier")
SKIP_DIRS = {"scratch", "evidence", "coder", "inspector", "debugger", "investigator", "verifier",
             "driver", "node_modules", "__pycache__"}


def wanted(rel: Path) -> bool:
    parts = rel.parts
    if any(p in SKIP_DIRS for p in parts[:-1]) or rel.name.endswith(".lock"):
        return False
    if parts[0] == "5-archives":
        return parts[1] == "batches"
    return parts[0] != "6-trash"


def sources() -> list[Path]:
    changes = LIVE / PROJECT / "changes"
    found = [LIVE / n for n in ("AGENTS.md", ".gitattributes", ".gitignore")]
    found += [LIVE / PROJECT / n for n in ("chantier.yaml", "checkout.yml", "project.md")]
    for top in sorted(changes.iterdir()):
        if top.is_file():
            if not top.name.endswith(".lock"):
                found.append(top)
            continue
        for f in sorted(top.rglob("*")):
            rel = f.relative_to(changes)
            if wanted(rel) and f.is_file():
                found.append(f)
    return [f for f in found if f.is_file()]


files = sources()
digest = {f: hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
for side in ("b", "h"):
    surface = DEST / side / "surface"
    for f in files:
        to = surface / f.relative_to(LIVE)
        to.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, to)
    for name in ("1-pending", "2-actives", "3-done"):
        (surface / PROJECT / "changes" / "4-batch" / name).mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "--quiet", "--initial-branch=main", str(surface)], check=True)
    clone = DEST / side / "chantier"
    subprocess.run(["git", "clone", "--quiet", "--shared", "--no-checkout", str(CODE), str(clone)],
                   check=True)
    subprocess.run(["git", "-C", str(clone), "checkout", "--quiet",
                    "b600ec4f93ff5b137bcc294d4c045165de3215e5", "--", "AGENTS.md",
                    "chantier.yaml"], check=True)
    subprocess.run(["git", "-C", str(clone), "remote", "set-url", "origin",
                    str(DEST / side / "no-remote")], check=True)

changed = [f for f in files if hashlib.sha256(f.read_bytes()).hexdigest() != digest[f]]
print(f"copied {len(files)} files to each of 2 scratch surfaces")
print(f"longest destination path: {max(len(str(DEST / 'h' / 'surface' / f.relative_to(LIVE))) for f in files)}")
print(f"source files changed while copying (by the running batch, not by this script): "
      f"{[str(f.relative_to(LIVE)) for f in changed]}")
