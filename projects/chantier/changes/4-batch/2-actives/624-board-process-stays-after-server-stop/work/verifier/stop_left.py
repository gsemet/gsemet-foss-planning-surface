"""Verifier (CR-624): stop my own scratch board by its own `server.stop`, if one still serves
`work/scratch/live`, and confirm it ended. The key is read from its record and never printed."""

import json
import socket
import time
import urllib.request
from pathlib import Path

record = Path(__file__).resolve().parent.parent / "scratch/live/.git/chantier/server.json"


def read() -> dict:
    return json.loads(record.read_text(encoding="utf-8"))


data = read() if record.exists() else {}
server = data.get("server")
if not server:
    print("no board recorded over the scratch surface")
else:
    host, port, pid = server["host"], server["port"], server["pid"]
    request = urllib.request.Request(
        f"http://{host}:{port}/api/v1/call/server.stop", data=b"{}", method="POST",
        headers={"Content-Type": "application/json", "X-Chantier-Board-Key": data["key"]},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            print(f"server.stop to PID {pid} at {host}:{port}: {answer.status}")
    except OSError as e:
        print(f"server.stop to PID {pid} at {host}:{port}: {e}")
    deadline = time.monotonic() + 60
    while "server" in read() and time.monotonic() < deadline:
        time.sleep(0.2)
    with socket.socket() as s:
        s.settimeout(3)
        silent = s.connect_ex((host, port)) != 0
    print(f"server entry gone: {'server' not in read()}; port silent: {silent}")
