"""Stop the scratch board by `server.stop` and confirm it ended; prints no key."""
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "scratch" / "v"
record = root / "s" / ".git" / "chantier" / "server.json"
entry = json.loads(record.read_text(encoding="utf-8")).get("server")
if not entry:
    raise SystemExit("no server entry: nothing to stop")
print("entry fields:", sorted(entry))
url = entry.get("url") or entry.get("address") or f"http://127.0.0.1:{entry.get('port')}"
base = url.split("?")[0].rstrip("/")
key = json.loads(record.read_text(encoding="utf-8")).get("key")
req = urllib.request.Request(base + "/api/v1/call/server.stop", data=b"{}", method="POST",
                             headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"})
print("PID", entry.get("pid"), "server.stop ->", urllib.request.urlopen(req, timeout=60).status)
for _ in range(100):
    time.sleep(0.3)
    if not json.loads(record.read_text(encoding="utf-8")).get("server"):
        break
print("server entry gone:", not json.loads(record.read_text(encoding="utf-8")).get("server"))
try:
    urllib.request.urlopen(base + "/", timeout=5)
    print("address still answers")
except (urllib.error.URLError, OSError) as e:
    print("address no longer answers:", type(e).__name__)
