# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier (CR-624): the real `serve` of the head, with one op made slow (25 s) in its own
process, a call of it running when `server.stop` arrives. argv: the head worktree, twice."""

import sys
from pathlib import Path

source = (Path(__file__).with_name("real_stop.py")).read_text(encoding="utf-8")
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], "stop"]
exec(compile(source.split("\nlib.surface()\n")[0], "real_stop.py", "exec"))  # its helpers only

SLOW = (
    "import runpy, time\n"
    "from chantier.board.api import ops\n"
    "def slow(ctx, args):\n"
    "    time.sleep(25)\n"
    "    return ops.Result(200, {})\n"
    "ops.HANDLERS['board.get'] = slow\n"
    "runpy.run_module('chantier', run_name='__main__')\n"
)
CLI[:] = [str(head / ".venv/Scripts/python.exe"), "-c", SLOW]
lib.surface()
board = Board()
body = b"{}"
waiting = board.request("POST /api/v1/call/board.get HTTP/1.1\r\nConnection: close", body)
time.sleep(3)
start = time.monotonic()
status, _ = board.call("server.stop", {})
code = board.proc.wait(timeout=60)
say(f"a 25 s call running for 3 s: server.stop {status}; exit {code} after {time.monotonic() - start:.2f} s")
say(f"uvicorn: {[line.strip() for _, line in board.out if line.startswith('Cancel ')]}")
