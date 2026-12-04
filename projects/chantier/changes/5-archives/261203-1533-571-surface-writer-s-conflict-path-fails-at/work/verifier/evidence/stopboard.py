"""Stop each throwaway board with its own `server.stop`; the key is read and used, never printed."""
import json
import socket
import time
import urllib.request
from pathlib import Path

import psutil

here = Path(__file__).resolve().parent
for name in ("a", "b"):
    file = here / name / "s" / ".git" / "chantier" / "server.json"
    data = json.loads(file.read_text(encoding="utf-8"))
    server = data["server"]
    port, pid = server["port"], server["pid"]
    request = urllib.request.Request(
        f"http://127.0.0.1:{port}/api/v1/call/server.stop", data=b"{}", method="POST",
        headers={"X-Chantier-Board-Key": data["key"], "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as answer:
        print(name, "server.stop ->", answer.status)
    end = time.monotonic() + 40
    while time.monotonic() < end and psutil.pid_exists(pid):
        time.sleep(0.5)
    left = json.loads(file.read_text(encoding="utf-8"))
    with socket.socket() as s:
        s.settimeout(2)
        answers = s.connect_ex(("127.0.0.1", port)) == 0
    print(f"{name}: pid {pid} alive={psutil.pid_exists(pid)} server entry present={'server' in left} port {port} answers={answers}")
