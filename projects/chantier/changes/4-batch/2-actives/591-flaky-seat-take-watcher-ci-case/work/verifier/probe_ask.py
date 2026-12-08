"""Verifier's probe of CR-591, spec part 1: what the watcher prints of its net, case by case.

Run as a test file from the tests folder of a throwaway copy (the detached base worktree), with
PYTHONPATH naming the `src` under judgment. It prints the `forge check` lines of the end at IDLE
(the one end that asks the net), so a head run and a base run compare line by line.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from test_watch_foreman import FM, prs_answer, write_batch
from test_watch_stream import seat_of_another
from watch_fakes import served

from chantier import __version__
from chantier.connectors import UNCLAIMED
from chantier.core.repo import Repo
from chantier.hub import autostart
from chantier.hub.watch import IDLE, Watch

OWN = "abc-1"
REFUSED = ConnectionRefusedError("refused")
# name: (session key, foreman's watcher, what happens to the seat, answer, server recorded)
CASES: dict[str, tuple[str, bool, str, Any, bool]] = {
    "own seat, refused": (OWN, False, "own", REFUSED, True),
    "no seat file, refused": (OWN, False, "none", REFUSED, True),
    "unreadable seat, refused": (OWN, False, "bad", REFUSED, True),
    "session keyed none, seat another's, refused": (autostart.NONE, False, "moved", REFUSED, True),
    "Foreman, seat another's, refused": (FM, True, "moved", REFUSED, True),
    "Foreman, seat another's, no server": (FM, True, "moved", REFUSED, False),
    "moved, refused": (OWN, False, "moved", REFUSED, True),
    "moved, timeout": (OWN, False, "moved", TimeoutError(), True),
    "moved, no live recorded server": (OWN, False, "moved", REFUSED, False),
    "moved, server refused": (OWN, False, "moved", (401, {"ok": False, "error": "bad key"}), True),
    "moved, merge found": (OWN, False, "moved", prs_answer(), True),
    "moved, merge and unclaimed link": (
        OWN, False, "moved", prs_answer(error=UNCLAIMED.format(link="https://x/1")), True),
    "own seat, merge and unclaimed link": (
        OWN, False, "own", prs_answer(error=UNCLAIMED.format(link="https://x/1")), True),
}


@pytest.mark.parametrize("case", list(CASES))
def test_probe(repo: Path, monkeypatch: pytest.MonkeyPatch, case: str) -> None:
    session, foreman, seat, answer, recorded = CASES[case]
    monkeypatch.setattr(autostart, "session_key", lambda: session)
    crs = [{"id": "CR-1", "status": "working", "order": 0, "pr": None}]
    folder = repo / ".agents" / "changes"
    if foreman:
        write_batch(repo, "running", crs)
    else:
        (folder / "4-batch").mkdir(parents=True)
        data = {"id": "batch-01", "status": "paused", "crs": crs}
        (folder / "4-batch" / "batch.json").write_text(json.dumps(data), encoding="utf-8")
    found = Repo.find()
    board = served(found)
    board.answer_prs = answer
    w = Watch(found, 0, __version__, board=board)
    assert (w.foreman is not None) == foreman
    assert w.poll(0.0) is None
    if seat == "moved":
        seat_of_another(repo)
    elif seat == "own":
        text = json.dumps({"session": "s", "transcript": OWN})
        (folder / "seat.json").write_text(text, encoding="utf-8")
    elif seat == "bad":
        (folder / "seat.json").write_text("{not json", encoding="utf-8")
    if not recorded:
        board.running = None
    out = [x for x in w.lines(IDLE) if x.startswith("watch: forge check")]
    w.close()
    print(f"\nCASE {case}: {len(out)} line(s)")
    for line in out:
        print(f"    {line}")
