"""Stop a scratch Board (argument: `s` or `code`) by its own `board.stop`, and confirm it ended."""

import json
import sys
import time
import urllib.error
import urllib.request

from h import ROOT

state = ROOT / sys.argv[1] / ".git" / "chantier" / "board.json"
data = json.loads(state.read_text(encoding="utf-8"))
entry, key = data["board"], data["key"]
url = f"http://127.0.0.1:{entry['port']}/api/v1/call/board.stop"
request = urllib.request.Request(
    url, data=b"{}", headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"}
)
print(f"board of {sys.argv[1]}: PID {entry['pid']}, port {entry['port']}: POST board.stop (<key>)")
try:
    with urllib.request.urlopen(request, timeout=60) as answer:
        print("answer", answer.status)
except urllib.error.HTTPError as e:
    sys.exit(f"answer {e.code}: {e.read().decode()}")
for _ in range(120):
    left = json.loads(state.read_text(encoding="utf-8")).get("board")
    if not left:
        break
    time.sleep(0.5)
print("board entry in board.json:", "gone" if not left else left)
try:
    urllib.request.urlopen(url, timeout=3)
    print("address still answers")
except urllib.error.HTTPError as e:
    print("address still answers", e.code)
except urllib.error.URLError as e:
    print("address no longer answers:", e.reason)
