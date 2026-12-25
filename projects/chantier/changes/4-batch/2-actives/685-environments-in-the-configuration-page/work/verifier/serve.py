"""Run the board of the worktree over a scratch surface, with a made-up home. A host background
task. `python serve.py <name>`."""

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
base = HERE.parent / "scratch" / sys.argv[1]
WORKTREE = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-685"
env = {
    **{k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "CHANTIER_PROJECT")},
    "HOME": str(base / "home"),
    "USERPROFILE": str(base / "home"),
    "CHANTIER_ROOT": str(base / "s"),
    "CHANTIER_CLAUDE_PROJECTS": str(base / "home" / "t"),
    "PYTHONUTF8": "1",
    "PYTHONUNBUFFERED": "1",
    "UV_CACHE_DIR": subprocess.run(
        ["uv", "cache", "dir"], capture_output=True, text=True, check=True
    ).stdout.strip(),
}
cmd = ["uv", "run", "--no-sync", "--project", WORKTREE, "chantier", "board",
       "--host", "127.0.0.1", "--port", "0", "--stop-idle"]
sys.exit(subprocess.call(cmd, cwd=base / "s", env=env))
