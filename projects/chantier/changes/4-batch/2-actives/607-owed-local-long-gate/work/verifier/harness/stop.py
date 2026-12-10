"""Stop the scratch board of one throwaway world and confirm its port is silent."""
import json, socket, sys, time, urllib.request
from pathlib import Path

rec = Path(sys.argv[1]) / "proj" / ".git" / "chantier" / "server.json"
d = json.loads(rec.read_text("utf-8"))
entry = d.get("server")
if not entry:
    print("no server entry")
    raise SystemExit
port = entry["port"]
req = urllib.request.Request(f"http://127.0.0.1:{port}/api/v1/call/server.stop", data=b"{}",
                             headers={"X-Chantier-Board-Key": d["key"], "Content-Type": "application/json"}, method="POST")
try:
    print("server.stop:", urllib.request.urlopen(req, timeout=30).status)
except Exception as e:
    print("server.stop failed:", type(e).__name__, str(e)[:200])
time.sleep(5)
with socket.socket() as s:
    s.settimeout(3)
    print("port", port, "open" if s.connect_ex(("127.0.0.1", port)) == 0 else "silent", "pid was", entry["pid"])
print("server entry now:", "present" if json.loads(rec.read_text("utf-8")).get("server") else "gone")
