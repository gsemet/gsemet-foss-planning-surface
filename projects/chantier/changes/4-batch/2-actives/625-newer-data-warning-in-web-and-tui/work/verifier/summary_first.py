"""A direct API write that is the first read of a newer summary.json: no client is connected, the
item's record is given a higher schema, then two writes.   summary_first.py <surface> <old PID>"""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402

surface = Path(sys.argv[1]).resolve()
held = common.ready(surface, int(sys.argv[2]), 200)  # a keyless call: it reads no record
path = surface / "projects" / "shop-api" / "changes" / "1-inbox" / "rate-limit-public-api" / "summary.json"
original = path.read_bytes()
data = json.loads(original)
data["schema"] = 99
path.write_text(json.dumps(data, indent=2), "utf-8")
print("board PID", held["server"]["pid"], "| wrote schema 99 into 1-inbox/rate-limit-public-api/summary.json, no client connected")
MOVE = {"project": "shop-api", "to": "P4", "items": ["typo-confirmation-email"]}
try:
    print("first direct write (move to P4):", common.said(common.call(surface, "backlog.move", MOVE))[:200])
    print("newer:", common.newer(surface))
    print("next write (move back):", common.said(common.call(surface, "backlog.move", {**MOVE, "to": "inbox"}))[:260])
finally:
    path.write_bytes(original)
    print("summary.json written back")
