"""Write the board.get payload of a scratch board (read by its public key) to the file named."""
import json, sys
from pathlib import Path
from chantier.board import address
rec = json.loads((Path(sys.argv[1]) / "chantier" / "server.json").read_text("utf-8"))
st, body = address.call_op(rec["server"]["host"], rec["server"]["port"], rec["read_key"], "board.get", 10)
Path(sys.argv[2]).write_text(json.dumps(body.get("data", body)), encoding="utf-8")
