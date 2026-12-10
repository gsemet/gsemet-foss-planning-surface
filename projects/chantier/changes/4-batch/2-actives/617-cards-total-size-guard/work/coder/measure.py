"""LF bytes of references/topics and references, at a git revision or on disk.

usage: python measure.py <checkout> [<rev>]
"""

import subprocess
import sys
from pathlib import Path

checkout = Path(sys.argv[1])
rev = sys.argv[2] if len(sys.argv) > 2 else None
base = "skills/chantier/references"


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", str(checkout), *args], check=True, capture_output=True).stdout


for folder in (f"{base}/topics", base):
    if rev:
        names = git("ls-tree", "-r", "-z", "--name-only", rev, "--", folder).decode().split("\0")
        blobs = [git("cat-file", "blob", f"{rev}:{n}") for n in names if n]
    else:
        blobs = [p.read_bytes() for p in (checkout / folder).rglob("*") if p.is_file()]
    size = sum(len(b.replace(b"\r\n", b"\n")) for b in blobs)
    print(f"{rev or 'disk'} {folder}: {size} bytes, {len(blobs)} files")
