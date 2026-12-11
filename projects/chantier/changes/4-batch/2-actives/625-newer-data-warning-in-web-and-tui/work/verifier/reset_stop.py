"""Reset a few connections mid-answer, ask the board to stop at once, and say whether it ended.
A hang shows a pre-existing CPython fault: on Windows, `_call_connection_lost` skips the server's
detach when `shutdown` raises ConnectionResetError.   reset_stop.py <surface>"""

import runpy
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402

surface = Path(sys.argv[1]).resolve()
common.ready(surface)
pid = common.record(surface)["server"]["pid"]
runpy.run_path(str(Path(__file__).with_name("reset.py")), run_name="__main__")
print("server.stop:", common.said(common.call(surface, "server.stop")))
until = time.monotonic() + 60
while "server" in common.record(surface) and time.monotonic() < until:
    time.sleep(0.5)
print("server entry gone after 60 s:", "server" not in common.record(surface), "| pid", pid)
