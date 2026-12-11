"""Verifier probe (CR-624), copied into the scratch base worktree's tests and run there with the
head's sources: does a WebSocket `close` block on a client that reads nothing, and how long do the
closes take at a stop? Prints the transport's state and the time of the stop."""

from __future__ import annotations

import time
from pathlib import Path

import pytest
from test_server_api_ws import WAIT_S, board
from test_server_stop import deaf_socket

from chantier.board.api import times, ws


def test_closes_probe(repo_template: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(times, "STOP_GRACE_S", 2)
    real = ws.Connection.close
    took: list[str] = []

    async def timed(self: ws.Connection, code: int, reason: str = "") -> None:
        start = time.monotonic()
        try:
            await real(self, code, reason)
            took.append(f"close returned after {time.monotonic() - start:.2f} s")
        except BaseException as e:
            took.append(f"close ended by {type(e).__name__} after {time.monotonic() - start:.2f} s")
            raise

    monkeypatch.setattr(ws.Connection, "close", timed)
    with board(repo_template, tmp_path / "proj", "0.2:30:5:1") as (stub, thread), deaf_socket(stub):
        for _ in range(6):
            stub.ctx.sockets[0].post({"t": "tick", "now": "x" * (8 * 1024 * 1024)})
        time.sleep(1)
        for proto in list(stub.server.server_state.connections):
            writable = getattr(proto, "writable", None)
            print(
                type(proto).__name__,
                "writable set:", writable and writable.is_set(),
                "buffered:", proto.transport.get_write_buffer_size(),
            )
        start = time.monotonic()
        stub.ctx.stop()
        thread.join(30)
        print(f"server thread alive: {thread.is_alive()} after {time.monotonic() - start:.2f} s; {took}")
