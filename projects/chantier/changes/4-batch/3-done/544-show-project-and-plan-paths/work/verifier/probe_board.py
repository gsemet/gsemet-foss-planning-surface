"""Read /api/board and the board.get op of a scratch board by its public key; print the projects' path keys."""
import json, sys
from pathlib import Path
from chantier.board import address, links
git = Path(sys.argv[1])
rec = json.loads((git / "chantier" / "server.json").read_text("utf-8"))
host, port, key = rec["server"]["host"], rec["server"]["port"], rec["read_key"]
st, body = address.call_op(host, port, key, "board.get", 10)
print("status", st, "ok", body.get("ok"))
data = body.get("data", body)
print("surface:", data.get("surface"))
for p in data.get("projects", []):
    print({k: p.get(k) for k in ("id", "folder", "repo", "repo_path", "plan_path")})
print("keys of a project line:", sorted(data["projects"][0]))
