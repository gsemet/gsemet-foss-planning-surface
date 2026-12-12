# /// script
# requires-python = ">=3.11"
# dependencies = ["websockets>=13"]
# ///
"""Every op of a scratch board that holds the newer-data finding: refused or answered, over HTTP
and a WebSocket, private and public key, and the surface unchanged by it.
    ops_probe.py <surface> <running version the lines must name>"""

import asyncio
import json
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402
import websockets  # noqa: E402

surface, running = Path(sys.argv[1]).resolve(), sys.argv[2]
LINE = (
    f"refused: data written by a newer chantier; this board ({running}) is read-only until it is "
    "restarted on the newer build (chantier serve --restart)"
)
RUN = (
    f"refused: data written by a newer chantier; this board ({running}) is read-only: restart it "
    "on the server's machine (chantier serve --restart there)"
)


def git(*args):
    return subprocess.run(
        ["git", "-C", str(surface), *args], capture_output=True, text=True, check=True
    ).stdout.strip()


async def socket(op_args):
    held = common.record(surface)
    url = common.base(surface).replace("http", "ws") + "/api/v1/ws"
    async with websockets.connect(url, max_size=None) as ws:
        await ws.send(json.dumps({"t": "hello", "protocol": 1, "client": "probe", "key": held["key"]}))
        welcome = json.loads(await ws.recv())
        out = {}
        for i, (op, args) in enumerate(op_args):
            await ws.send(json.dumps({"t": "call", "id": str(i), "op": op, "args": args}))
            while True:
                frame = json.loads(await ws.recv())
                if frame.get("id") == str(i):
                    break
            out[op] = frame
        return welcome["ops"], out


P = {"project": "shop-api"}
ITEM = {**P, "item": "dark-mode-admin"}
VALID = {  # arguments that would write or start work were the op let through
    "backlog.new": {**P, "text": "probe item", "slug": "probe-item"},
    "backlog.move": {**P, "to": "P4", "items": ["rate-limit-public-api"]},
    "backlog.labels": {**P, "items": ["dark-mode-admin"], "add": "probe"},
    "backlog.group": {**P, "items": ["dark-mode-admin", "rate-limit-public-api"], "name": "probe"},
    "backlog.ungroup": {**P, "name": "probe"},
    "backlog.file": {**ITEM, "path": "intake/request.md", "text": "probe", "base_sha256": "0" * 64},
    "journal.rescan": P,
    "config.put": {**P, "changes": {"limits": {"batch.slots": 3}}},
    "griller.send": {**ITEM, "text": "probe", "from": "probe"},
    "cli.run": {"argv": ["status"], "project": "shop-api"},
}
ALLOWED = {  # valid arguments, expected to answer
    "board.get": {},
    "project.state": P,
    "project.tree": P,
    "project.file": {**P, "path": "changes/4-batch/batch.json"},
    "costs.get": P,
    "costs.recompute": P,
    "prs.get": P,
    "dashboard.get": {},
    "history.get": P,
    "seats.register": {"session": "probe-session", **P},
    "backlog.next_batch": P,
    "journal.get": P,
    "config.get": P,
    "writer.sync": {},
    "griller.get": ITEM,
    "griller.stop": ITEM,
    "griller.end": ITEM,
}

finding = common.newer(surface)
print("newer:", finding)
before = (git("rev-parse", "HEAD"), git("status", "--porcelain"))
ops, frames = asyncio.run(socket([(op, VALID[op]) for op in VALID]))
every = sorted(ops)
print("ops the server names in welcome:", len(every),
      "| covered here:", sorted(set(VALID) | set(ALLOWED) | {"server.stop"}) == every,
      "| not covered:", sorted(set(every) - set(VALID) - set(ALLOWED) - {"server.stop"}))
print("-- refused, HTTP, private key")
for op, args in VALID.items():
    status, body = common.call(surface, op, args)
    error = body.get("error") if isinstance(body, dict) else body
    print(f"{op}: {status} exact line: {error == (RUN if op == 'cli.run' else LINE)}")
print("backlog.move text:", common.call(surface, "backlog.move", VALID["backlog.move"])[1]["error"])
print("cli.run text:", common.call(surface, "cli.run", VALID["cli.run"])[1]["error"])
print("-- refused, WebSocket result frames")
for op, frame in frames.items():
    print(f"{op}: t={frame.get('t')} status={frame.get('status')} exact line:",
          frame.get("error") == (RUN if op == "cli.run" else LINE))
after = (git("rev-parse", "HEAD"), git("status", "--porcelain"))
print("surface HEAD and status unchanged by the refused calls:", before == after, "| status:", after[1] or "(clean)")
print("-- allowed, HTTP, private key")
for op, args in ALLOWED.items():
    status, body = common.call(surface, op, args)
    error = str(body.get("error") if isinstance(body, dict) else body)
    print(f"{op}: {status}", "NEWER REFUSAL" if "newer chantier" in error else (error[:150] if status >= 300 else ""))
print("-- public (read-only) key")
status, body = common.call(surface, "board.get", who="public")
print("board.get:", status, "newer:", body.get("data", body)["newer"])
print("backlog.move:", common.said(common.call(surface, "backlog.move", VALID["backlog.move"], who="public")))
print("-- no key")
print("backlog.move:", common.said(common.call(surface, "backlog.move", VALID["backlog.move"], who="none")))
