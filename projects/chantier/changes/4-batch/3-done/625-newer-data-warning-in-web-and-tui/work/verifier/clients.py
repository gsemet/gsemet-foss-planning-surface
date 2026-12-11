# /// script
# requires-python = ">=3.11"
# dependencies = ["websockets>=13"]
# ///
"""Client declarations against a board with no finding: the ignored ones, then one that counts.
    clients.py <surface> ws|http|batch"""

import asyncio
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402
import websockets  # noqa: E402

surface, mode = Path(sys.argv[1]).resolve(), sys.argv[2]
common.ready(surface, int(sys.argv[3]) if len(sys.argv) > 3 else 0, 200)
MOVE = {"project": "shop-api", "to": "P4", "items": ["typo-confirmation-email"]}


async def hello(key: str, client: str) -> str:
    url = common.base(surface).replace("http", "ws") + "/api/v1/ws"
    async with websockets.connect(url, max_size=None) as ws:
        await ws.send(json.dumps({"t": "hello", "protocol": 1, "client": client, "key": key}))
        return json.loads(await ws.recv())["t"]


def newer():
    return common.newer(surface)


held = common.record(surface)
version = held["server"]["version"]
print("board PID", held["server"]["pid"], "version", version, "| newer at start:", newer())
for who, client in (
    ("public", "chantier-live/99.0.0"),
    ("private", "curl/99.0.0"),
    ("private", f"chantier-live/{version}"),
    ("private", "chantier-live/0.1.0"),
    ("private", "chantier-live/99.x"),
):
    key = held["key" if who == "private" else "read_key"]
    frame = asyncio.run(hello(key, client))
    status = common.call(surface, "board.get", who=who, ua=client)[0]
    print(f"{who} key, {client}: hello -> {frame}, HTTP {status} | newer: {newer()}")
status = common.call(surface, "board.get", who="none", ua="chantier-remote/99.0.0")[0]
print(f"no key, chantier-remote/99.0.0: HTTP {status} | newer: {newer()}")
if mode == "ws":
    print("private key, WebSocket hello chantier-live/99.0.0 ->", asyncio.run(hello(held["key"], "chantier-live/99.0.0")))
elif mode == "http":
    print("private key, HTTP User-Agent chantier-remote/99.0.0 ->",
          common.call(surface, "board.get", ua="chantier-remote/99.0.0")[0])
elif mode == "batch":
    path = surface / "projects" / "shop-api" / "changes" / "4-batch" / "batch.json"
    data = json.loads(path.read_text("utf-8"))
    data["version"] = "99.0.0"
    path.write_text(json.dumps(data, indent=2), "utf-8")
    print("wrote version 99.0.0 into projects/shop-api/changes/4-batch/batch.json")
    common.call(surface, "project.state", {"project": "shop-api"})
print("newer:", newer())
print("public key board.get newer:", common.call(surface, "board.get", who="public")[1]["data"]["newer"])
print("write:", common.said(common.call(surface, "backlog.move", MOVE))[:260])
