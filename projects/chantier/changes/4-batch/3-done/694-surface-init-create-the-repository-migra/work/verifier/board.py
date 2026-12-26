"""A Chantier Board over a scratch repository only (argument: `surface` or `clone`), on a free local
port. Its output, which holds the board's key, goes to a log under the scratch folder."""

import subprocess
import sys

from h import ROOT, WORKTREE, env

where = sys.argv[1]
args = ["--project", str(ROOT / "s" / "projects" / "demo")] if where == "surface" else []
cwd = ROOT / ("s" if where == "surface" else "code")
with open(ROOT / f"board-{where}.log", "w", encoding="utf-8") as log:
    if where == "clone":
        log = subprocess.DEVNULL  # its output holds the board's key
    sys.exit(
        subprocess.call(
            ["uv", "run", "--no-sync", "--project", WORKTREE.as_posix(), "chantier", *args]
            + ["board", "--host", "127.0.0.1", "--port", "0", "--ui", "none", "--stop-idle"],
            cwd=cwd,
            env=env(),
            stdout=log,
            stderr=subprocess.STDOUT,
        )
    )
