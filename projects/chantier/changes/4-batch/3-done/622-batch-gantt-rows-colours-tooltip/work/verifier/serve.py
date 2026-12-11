"""Verifier launcher: a board of <checkout> over a scratch copy of its demo in <dir>/s, no origin.

Run as a host background task: `python serve.py <checkout> <dir>`. It prints the board's lines and
ends when the board is stopped with `server.stop`.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

checkout, where = Path(sys.argv[1]), Path(sys.argv[2])
surface, home = where / "s", where / "h"
shutil.copytree(checkout / "docs" / "demo", surface)
(home / "none").mkdir(parents=True)
repo = surface / "projects" / "shop-api" / ".repo"
repo.mkdir()
(repo / "chantier.yaml").write_text(
    "hosts:\n  copilot:\n    roles:\n      debugger:\n        model: gpt-6.1-terra\n",
    encoding="utf-8",
)
git = ["git", "-c", "core.autocrlf=false", "-c", "user.name=demo", "-c", "user.email=demo@example.com"]
subprocess.run([*git, "init", "-q", "-b", "main"], cwd=surface, check=True)
subprocess.run([*git, "add", "-A"], cwd=surface, check=True)
subprocess.run([*git, "commit", "-q", "-m", "demo"], cwd=surface, check=True)

env = {
    k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV" and not k.startswith("CHANTIER")
}
env.update(
    HOME=str(home),
    USERPROFILE=str(home),
    CHANTIER_ROOT=str(surface),
    CHANTIER_CONFIG_HOME=str(home / "cfg"),
    CHANTIER_CLAUDE_PROJECTS=str(home / "none"),
    PYTHONUTF8="1",
)
cmd = ["uv", "run", "--locked", "--project", str(checkout), "chantier", "serve"]
cmd += ["--host", "127.0.0.1", "--port", "0", "--stop-idle", "--clock", "2026-06-18T10:30:00Z"]
proc = subprocess.Popen(
    cmd, cwd=surface, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    text=True, encoding="utf-8",
)
for line in proc.stdout:
    print(line, end="", flush=True)
sys.exit(proc.wait())
