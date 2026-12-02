"""Stop a scratch board by the `server.stop` op, behind its private key."""
import json, sys
from pathlib import Path
from chantier.board import address
rec = json.loads((Path(sys.argv[1]) / "chantier" / "server.json").read_text("utf-8"))
print(address.call_op(rec["server"]["host"], rec["server"]["port"], rec["key"], "server.stop", 30))
