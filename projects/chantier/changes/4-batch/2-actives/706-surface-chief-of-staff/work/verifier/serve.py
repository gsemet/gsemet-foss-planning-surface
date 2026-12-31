"""Serve the Board of the base or head checkout over a scratch folder, on loopback, a free port.

usage: python -I serve.py <base|head> <scratch project folder>

Stopped by its own stop (board.stop); --stop-idle is the net.
"""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import flow  # noqa: E402

which, project = sys.argv[1], sys.argv[2]
checkout = flow.BASE if which == "base" else flow.HEAD
env = flow.environment(checkout, "-")
env["PYTHONUNBUFFERED"] = "1"
subprocess.run(
    [str(flow.PYTHON), "-m", "chantier", "board", "--host", "127.0.0.1", "--port", "0", "--stop-idle"],
    cwd=project,
    env=env,
    check=False,
)
