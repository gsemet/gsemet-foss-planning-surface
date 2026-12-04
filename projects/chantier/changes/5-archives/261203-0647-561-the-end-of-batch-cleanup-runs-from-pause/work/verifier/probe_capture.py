"""Verifier's capture: the same commands on a prepared batch, run at the base and at the head.
Run from a worktree with `pytest -s -p conftest` and the tests folder on PYTHONPATH."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest
from batch_helpers import changes, record, write_record
from conftest import Chantier
from stack_world import _remember_factory  # noqa: F401  (the autouse fixture the tests import)
from test_batch_end import cr, exists, merge, patch, started

from chantier.core.records import read_events
from chantier.core.repo import Repo


def say(*parts: object) -> None:
    """Print to a file, not to stdout: the test's own capture reads stdout."""
    with open(os.environ["PROBE_OUT"], "a", encoding="utf-8") as f:
        f.write(" ".join(str(p) for p in parts) + chr(10))


def show(repo: Path, label: str, res: tuple[int, list[str], str]) -> None:
    code, out, err = res
    base = str(repo.parent).replace("\\", "/")
    say(f"$ {label}   -> exit {code}")
    for line in out:
        say("   " + line.replace("\\", "/").replace(base, "<tmp>"))
    for line in err.strip().splitlines():
        say("   ERR " + line.replace("\\", "/").replace(base, "<tmp>"))


def state(repo: Path, ids: list[str]) -> None:
    say("   state: batch status =", record(repo)["status"], "|",
          "; ".join(f"{i}: status={cr(repo, i)['status']} agent={cr(repo, i)['agent']} "
                    f"worktree,branch exist={exists(repo, i)}" for i in ids))


def handed_back(repo: Path, cr_id: str) -> None:
    patch(repo, cr_id, lease={**cr(repo, cr_id)["lease"], "ended": "2026-01-01T00:00:00Z"})


def test_1_stack_flow(repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch) -> None:
    say("\n=== 1. stack batch, 2 CRs, stack agent recorded")
    ids = started(repo, chantier, monkeypatch, 2, 2, "--mode", "stack")
    show(repo, "agents set stack stack-1 --epoch 1", chantier("agents", "set", "stack", "stack-1", "--epoch", 1))
    for i in ids:
        show(repo, f"order merged {i} --epoch 1", merge(chantier, i))
    state(repo, ids)
    show(repo, "agents set stack - --epoch 1", chantier("agents", "set", "stack", "-", "--epoch", 1))
    state(repo, ids)
    show(repo, "pause --epoch 1", chantier("pause", "--epoch", 1))
    state(repo, ids)
    show(repo, "agents set stack - --epoch 1   (paused batch)", chantier("agents", "set", "stack", "-", "--epoch", 1))


def test_2_pause_uncleaned(repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch) -> None:
    say("\n=== 2. all CRs merged in the record, not cleaned; pause")
    ids = started(repo, chantier, monkeypatch, 2, 2)
    for i in ids:
        patch(repo, i, status="merged")
    state(repo, ids)
    show(repo, "pause --epoch 1", chantier("pause", "--epoch", 1))
    state(repo, ids)


def test_3_pause_refusals(repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch) -> None:
    say("\n=== 3. pause refused: one CR not merged / stack driver recorded")
    ids = started(repo, chantier, monkeypatch, 2, 2)
    patch(repo, ids[0], status="merged")
    show(repo, "pause --epoch 1 (second CR not merged)", chantier("pause", "--epoch", 1))
    state(repo, ids)
    patch(repo, ids[1], status="merged")
    write_record(repo, {**record(repo), "stack_agent": "stack-1"})
    show(repo, "pause --epoch 1 (stack driver recorded)", chantier("pause", "--epoch", 1))
    state(repo, ids)


def test_4_order_merged_agent(repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch) -> None:
    say("\n=== 4. order merged: agent of a handed-back CR, of one not handed back, of a release CR")
    a, b, c = started(repo, chantier, monkeypatch, 3, 3)
    patch(repo, c, kind="release")
    for i in (a, b, c):
        assert chantier("agents", "set", i, f"agent-{i}", "--epoch", 1)[0] == 0
    handed_back(repo, a)
    handed_back(repo, c)
    for i in (a, b, c):
        show(repo, f"order merged {i} --epoch 1", merge(chantier, i))
        state(repo, [i])
    for e in read_events(Repo.find().store, changes(repo) / "4-batch"):
        if e.kind == "agent":
            say(f"   event agent cr={e.cr} agent={e.agent}")
    say("   (the release CR's own `order merged` leaves the batch running, so none of the above paused it)")


def test_5_dirty(repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch) -> None:
    say("\n=== 5. dirty worktree kept, other removed, batch paused")
    ids = started(repo, chantier, monkeypatch, 2, 2)
    for i in ids:
        patch(repo, i, status="merged")
    (Path(cr(repo, ids[0])["worktree"]) / "wip.txt").write_text("uncommitted\n")
    show(repo, "pause --epoch 1", chantier("pause", "--epoch", 1))
    state(repo, ids)


def test_6_stack_clear_running(repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch) -> None:
    say("\n=== 6. agents set stack - while a CR is not merged / an order is pending")
    ids = started(repo, chantier, monkeypatch, 2, 2, "--mode", "stack")
    show(repo, "agents set stack stack-1 --epoch 1", chantier("agents", "set", "stack", "stack-1", "--epoch", 1))
    patch(repo, ids[0], status="merged")
    show(repo, "agents set stack - --epoch 1 (second CR not merged)", chantier("agents", "set", "stack", "-", "--epoch", 1))
    patch(repo, ids[1], status="merged")
    assert chantier("order", "note", "--note", "think about it")[0] == 0
    show(repo, "agents set stack - --epoch 1 (order pending)", chantier("agents", "set", "stack", "-", "--epoch", 1))
    state(repo, ids)


@pytest.mark.parametrize("back", [True, False])
def test_7_last_merge_and_history(repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch, back: bool) -> None:
    say(f"\n=== 7. two CRs, first has an agent, handed back={back}: cost before/after, then the last `order merged`")
    first, last = started(repo, chantier, monkeypatch, 2, 2)
    assert chantier("agents", "set", first, "agent-x", "--epoch", 1)[0] == 0
    if back:
        handed_back(repo, first)
    show(repo, "cost --by cr (before the first merge)", chantier("cost", "--by", "cr"))
    show(repo, f"order merged {first} --epoch 1", merge(chantier, first))
    show(repo, "cost --by cr (after the first merge)", chantier("cost", "--by", "cr"))
    show(repo, f"order merged {last} --epoch 1", merge(chantier, last))
    state(repo, [first, last])


@pytest.mark.parametrize("host_name", ["claude", "t3code", "copilot"])
def test_8_verifier_brief_row(repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch, host_name: str) -> None:
    from batch_helpers import host
    say(f"\n=== 8. `brief verifier CR-101` on host {host_name}: the rows of the brief")
    first, _last = started(repo, chantier, monkeypatch, 2, 2)
    write_record(repo, {**record(repo), "host": host_name})
    host(monkeypatch, host_name)
    code, out, err = chantier("brief", "verifier", first)
    say(f"$ brief verifier {first}   -> exit {code}")
    for line in out[:3]:
        say("   " + line.replace("\\", "/").replace(str(repo.parent).replace("\\", "/"), "<tmp>")[:200])
    for line in err.strip().splitlines():
        say("   ERR " + line[:300])
    files = list((Repo.find().git_dir / "chantier" / "briefs").rglob(f"{first}-verifier.md")) if hasattr(Repo.find(), "git_dir") else []
    say("   brief files found:", len(files))
    for f in files:
        text = f.read_text(encoding="utf-8")
        i = text.find("=== host rows")
        say("   --- host rows section ---")
        for line in text[i:].splitlines():
            say("   | " + line)
        say("   brief bytes:", len(text.encode("utf-8")))
        say("   card line present:", "stop-own-background-task" in text.split("=== facts")[0])
