"""Run `chantier serve` of a checkout over a scratch surface, in the redirected environment.

    python board.py <checkout> <scratch>/<surface folder> [serve arguments...]

PROBE_NO_CLOCK=1 leaves the fixed `--clock` out (a clocked record is not read as a live board, so
`serve --restart` would not find it). PROBE_AFTER=<file> waits for that file before starting.

Run as a host background task; the board is stopped with its own `server.stop` (or the next
`serve --restart`)."""

from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402

checkout, surface = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
env = common.env(surface, surface.parent / "home")
if marker := os.environ.get("PROBE_AFTER"):
    until = time.monotonic() + 240
    while not Path(marker).exists():
        assert time.monotonic() < until, "marker never written"
        time.sleep(0.5)
cmd = ["uv", "run", "--locked", "--project", str(checkout), "chantier", "serve"]
cmd += ["--host", "127.0.0.1"]
if not os.environ.get("PROBE_NO_CLOCK"):
    cmd += ["--clock", "2026-06-18T10:30:00Z"]
cmd += sys.argv[3:]
raise SystemExit(subprocess.run(cmd, cwd=surface, env=env, check=False).returncode)
