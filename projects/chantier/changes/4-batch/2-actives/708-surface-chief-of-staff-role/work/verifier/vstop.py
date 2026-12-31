"""Stop the board of a scratch surface by its own stop call, printing no key:
`python vstop.py <scratch surface>`."""

import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

record = Path(__file__).resolve().parent / sys.argv[1] / ".git" / "chantier" / "board.json"
data = json.loads(record.read_text(encoding="utf-8"))
board = data.get("board")
if not board:
    sys.exit("no board entry")
base = f"http://127.0.0.1:{board['port']}"
request = urllib.request.Request(
    f"{base}/api/v1/call/board.stop",
    data=b"{}",
    method="POST",
    headers={"X-Chantier-Board-Key": data["key"], "Content-Type": "application/json"},
)
print(f"POST {base}/api/v1/call/board.stop (PID {board['pid']}, key <key>)")
try:
    with urllib.request.urlopen(request, timeout=20) as response:
        print(f"HTTP {response.status}")
except urllib.error.HTTPError as error:
    sys.exit(f"HTTP {error.code}: {error.read().decode('utf-8', 'replace')}")
for _ in range(40):
    time.sleep(0.5)
    if not json.loads(record.read_text(encoding="utf-8")).get("board"):
        break
print("board entry in board.json:", json.loads(record.read_text(encoding="utf-8")).get("board"))
try:
    urllib.request.urlopen(base, timeout=3)
    print("address still answers")
except OSError as error:
    print("address no longer answers:", type(error).__name__)
