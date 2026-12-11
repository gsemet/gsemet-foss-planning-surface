"""Run `chantier serve` of a checkout over a scratch surface, in the redirected environment.

    python board.py <checkout> <scratch>/<surface folder> [serve arguments...]

Run as a host background task; the board is stopped with its own `server.stop` (or the next
`serve --restart`)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402

checkout, surface = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
env = common.env(surface, surface.parent / "home")
cmd = ["uv", "run", "--locked", "--project", str(checkout), "chantier", "serve"]
cmd += ["--host", "127.0.0.1", "--clock", "2026-06-18T10:30:00Z", *sys.argv[3:]]
raise SystemExit(subprocess.run(cmd, cwd=surface, env=env, check=False).returncode)
