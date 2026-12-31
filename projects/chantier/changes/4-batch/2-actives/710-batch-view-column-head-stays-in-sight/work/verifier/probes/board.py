"""board.py <checkout> <work>: run that checkout's board over <work>/surface, in the foreground."""
import os
import subprocess
import sys
from pathlib import Path

checkout, work = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
home = work / "home"
env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "CHANTIER")}
env |= {
    "HOME": str(home),
    "USERPROFILE": str(home),
    "CHANTIER_ROOT": str(work / "surface"),
    "CHANTIER_CLAUDE_PROJECTS": str(home / "no-transcripts"),
    "PYTHONUTF8": "1",
    "PYTHONUNBUFFERED": "1",
}
cmd = ["uv", "run", "--locked", "--project", str(checkout), "chantier", "board",
       "--host", "127.0.0.1", "--port", "0", "--stop-idle", "--clock", "2026-06-18T10:30:00Z"]
sys.exit(subprocess.run(cmd, cwd=work / "surface", env=env).returncode)
