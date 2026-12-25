"""The scratch board over the template surface, in the foreground of a host background task:
`board --port 0 --stop-idle`. Its lines (the private link among them) go to the task's output only."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flow import T, env_for  # noqa: E402

tree = Path(sys.argv[1])
raise SystemExit(subprocess.call(
    [sys.executable, "-u", "-m", "chantier", "--project", str(T / "surface" / "projects" / "demo"),
     "board", "--host", "127.0.0.1", "--port", "0", "--stop-idle"],
    cwd=T / "surface", env=env_for(tree, T),
))
