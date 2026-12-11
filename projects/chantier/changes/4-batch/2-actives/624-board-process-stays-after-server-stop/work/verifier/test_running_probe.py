"""Verifier probe (CR-624), run in the scratch worktree with the head's sources: a request still
running in a worker thread when the stop arrives. Prints how long the server's thread lasts."""

from __future__ import annotations

import time
from pathlib import Path

import pytest
from test_server_api_ws import board
from test_server_stop import wait_until

from chantier.board.api import ops, times


def test_running_probe(repo_template: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(times, "STOP_GRACE_S", 0.3)
    started: list[float] = []

    def slow(ctx: object, args: object) -> ops.Result:
        started.append(time.monotonic())
        time.sleep(8)
        return ops.Result(200, {})

    monkeypatch.setitem(ops.HANDLERS, "board.get", slow)
    with board(repo_template, tmp_path / "proj", "0.2:30:5:1") as (stub, thread):
        sock = stub.clients  # keeps the fixture's clients open
        ws = stub.welcomed()
        ws.send('{"t": "call", "id": "s", "op": "board.get", "args": {}}')
        wait_until(lambda: started)
        stop = time.monotonic()
        stub.ctx.stop()
        thread.join(30)
        print(f"STOP_GRACE_S=0.3; request of 8 s running; server thread alive: {thread.is_alive()}; ended {time.monotonic() - stop:.2f} s after the stop")
        del sock
