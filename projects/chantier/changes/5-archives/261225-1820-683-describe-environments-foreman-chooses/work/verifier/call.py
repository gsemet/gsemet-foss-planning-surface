"""One operation of the scratch board's API: `call.py <op> [json]`. The key is read and never printed."""
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

data = json.loads((Path(__file__).resolve().parent.parent / "scratch/t/surface/.git/chantier/board.json").read_text("utf-8"))
board = data.get("board")
if not board:
    raise SystemExit(f"no board entry in board.json (entries: {sorted(data)})")
url = board.get("url") or f"http://127.0.0.1:{board['port']}"
url = url.split("?")[0].rstrip("/")
req = urllib.request.Request(f"{url}/api/v1/call/{sys.argv[1]}", method="POST",
                             data=(sys.argv[2] if len(sys.argv) > 2 else "{}").encode(),
                             headers={"X-Chantier-Board-Key": data["key"], "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        status, body = r.status, r.read().decode()
except urllib.error.HTTPError as e:
    status, body = e.code, e.read().decode()
print(f"{url} POST /api/v1/call/{sys.argv[1]} -> {status} ({len(body)} bytes)")
print(body.replace(data["key"], "<key>")[:700])
