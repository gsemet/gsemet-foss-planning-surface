"""Stop a scratch board with its own `server.stop` and confirm it ended.   stop.py <surface>"""

import sys
import time
import urllib.error
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402

surface = Path(sys.argv[1]).resolve()
pid, base = common.record(surface)["server"]["pid"], common.base(surface)
print("server.stop:", common.said(common.call(surface, "server.stop")))
for _ in range(120):
    if "server" not in common.record(surface):
        break
    time.sleep(0.5)
print("server entry gone:", "server" not in common.record(surface))
import urllib.request  # noqa: E402

try:
    urllib.request.urlopen(base + "/api/v1/call/board.get", timeout=5)
    print("address still answers")
except urllib.error.HTTPError as e:
    print("address answers", e.code)
except OSError as e:
    print("address silent:", type(e).__name__, "| pid was", pid)
