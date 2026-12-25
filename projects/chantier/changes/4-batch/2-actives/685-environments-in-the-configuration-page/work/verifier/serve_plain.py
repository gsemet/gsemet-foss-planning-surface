"""C1: a scratch code repository with no planning surface (its own git repository under scratch/p),
and the worktree's board run from inside it. A host background task."""

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
base = HERE.parent / "scratch" / "p"
repo = base / "plain"
WORKTREE = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-685"
(base / "home" / "t").mkdir(parents=True, exist_ok=True)
if not repo.exists():
    repo.mkdir(parents=True)
    git = ["git", "-c", "user.name=demo", "-c", "user.email=demo@example.com",
           "-c", "core.autocrlf=false"]
    subprocess.run([*git, "init", "-q", "-b", "main"], cwd=repo, check=True)
    (repo / "README.md").write_text("demo\n", encoding="utf-8")
    subprocess.run([*git, "add", "-A"], cwd=repo, check=True)
    subprocess.run([*git, "commit", "-q", "-m", "demo"], cwd=repo, check=True)
env = {
    **{k: v for k, v in os.environ.items()
       if k not in ("VIRTUAL_ENV", "CHANTIER_PROJECT", "CHANTIER_ROOT")},
    "HOME": str(base / "home"),
    "USERPROFILE": str(base / "home"),
    "CHANTIER_CLAUDE_PROJECTS": str(base / "home" / "t"),
    "PYTHONUTF8": "1",
    "PYTHONUNBUFFERED": "1",
    "UV_CACHE_DIR": subprocess.run(
        ["uv", "cache", "dir"], capture_output=True, text=True, check=True
    ).stdout.strip(),
}
cmd = ["uv", "run", "--no-sync", "--project", WORKTREE, "chantier", "board",
       "--host", "127.0.0.1", "--port", "0", "--stop-idle"]
sys.exit(subprocess.call(cmd, cwd=repo, env=env))
