"""Give a throwaway clone the claims table and the notes of a version: prep.py <clone> <version> <mode>.

mode: valid (claims and notes) or invalid (claims, notes with no title).
"""

import shutil
import sys
from pathlib import Path

clone, version, mode = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
claims = clone / "evals" / "results" / f"claims-v{version}.md"
claims.write_text("claims (verifier throwaway)\n", encoding="utf-8")

source = next((clone / "docs" / "release-notes").glob("*-v0.19.0"))
folder = clone / "docs" / "release-notes" / f"2026-12-23-v{version}"
if not folder.exists():
    shutil.copytree(source, folder)
for name in ("release-notes.md", "tweet.md"):
    text = (source / name).read_text(encoding="utf-8").replace("v0.19.0", f"v{version}")
    if mode == "invalid" and name == "release-notes.md":
        text = "no title here\n\n" + text
    (folder / name).write_text(text, encoding="utf-8", newline="\n")
print(f"prepared {mode} notes and claims for {version} in {clone.name}")
