"""Verifier's probe helper: stop the THROWAWAY surface's board with its own `server.stop`
(`help verifier-scratch`), then show whether its `server` entry and its process are gone. The key
is read from the throwaway `server.json` and never printed."""

from __future__ import annotations

import json
import subprocess
import time
import urllib.request
from pathlib import Path

FILE = Path(__file__).resolve().parents[1] / "scratch/verifier/v/s/.git/chantier/server.json"


def entry() -> tuple[dict | None, str]:
    data = json.loads(FILE.read_text(encoding="utf-8"))
    return data.get("server"), data["key"]


def alive(pid: int) -> bool:
    out = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True)
    return str(pid).encode() in out.stdout


def main() -> None:
    run, key = entry()
    if run is None:
        print("no `server` entry: no board")
        return
    url = f"http://127.0.0.1:{run['port']}/api/v1/call/server.stop"
    req = urllib.request.Request(url, data=b"{}", method="POST")
    req.add_header("X-Chantier-Board-Key", key)
    req.add_header("Content-Type", "application/json")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=20) as r:
        print(f"POST server.stop -> {r.status} (PID {run['pid']}, port {run['port']}, key <key>)")
    for _ in range(120):
        if not alive(run["pid"]) and entry()[0] is None:
            break
        time.sleep(1)
    print(f"PID {run['pid']} alive: {alive(run['pid'])}; `server` entry: {entry()[0] is not None}")


if __name__ == "__main__":
    main()
