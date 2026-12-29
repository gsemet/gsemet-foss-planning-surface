"""The scenario's Copilot `close` section (run_scenario.py, `close_refusals`) on a prepared state.

Run it with `run_probe.py <tree>`: <tree> is a checkout or an export of the code under test."""

from __future__ import annotations

import os
import shlex
import subprocess
import sys
from pathlib import Path

import pytest
from batch_helpers import changes, open_batch, record, write_record
from conftest import Chantier
from cost_world import msg, slug


def say(*words: object) -> None:
    print(*words, file=sys.__stdout__, flush=True)  # past capsys, which `chantier` reads


@pytest.mark.parametrize("claims_follow", [False, True], ids=["as-scenario", "claims-too"])
def test_copilot_close(
    claims_follow: bool,
    repo: Path,
    chantier: Chantier,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    projects = tmp_path / "claude-projects"
    monkeypatch.setenv("CHANTIER_CLAUDE_PROJECTS", str(projects))
    # the scenario's `World.env`: CHANTIER_HOST is set, the T3 Code id is popped
    ambient = os.environ.get("PROBE_AMBIENT_T3")
    (cr,) = open_batch(repo, chantier, monkeypatch, "Held", seat=False)
    if ambient:
        monkeypatch.setenv("T3CODE_THREAD_ID", ambient)
    assert chantier("foreman", "set", "local_foreman_t", "--epoch", 1)[0] == 0
    code, out, err = chantier("foreman", "transcript", "uuid-foreman", "--epoch", 1)
    assert code == 0, err
    claims = record(repo)["foreman_claims"]
    say("claims after `foreman transcript`:", claims)

    path = projects / slug(repo) / "uuid-foreman.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(msg("f0", 300, timestamp="2999-01-01T00:00:00.000Z"), encoding="utf-8")

    data = record(repo)
    done = changes(repo) / "4-batch" / "3-done"
    done.mkdir(exist_ok=True)
    entry = data["crs"][0]
    folder = changes(repo) / entry["path"]
    folder.rename(done / folder.name)
    entry.update(status="merged", path=f"4-batch/3-done/{folder.name}")
    data.update(status="paused", host="copilot")  # what the scenario writes: `host` only
    if claims_follow:
        data["foreman_claims"] = [{**c, "host": "copilot"} for c in data["foreman_claims"]]
    write_record(repo, data)

    home = tmp_path / "copilot-home"
    events = home / "session-state" / "uuid-foreman" / "events.jsonl"
    events.parent.mkdir(parents=True)
    events.write_text("", encoding="utf-8")
    missing = [str(tmp_path / "missing-session-usage")]
    monkeypatch.setenv("COPILOT_HOME", str(home))
    monkeypatch.setenv(
        "CHANTIER_SESSION_USAGE",
        subprocess.list2cmdline(missing) if sys.platform == "win32" else shlex.join(missing),
    )
    for flags in ((), ("--unpriced",)):
        code, out, err = chantier("close", "--batch", "batch-01", *flags)
        say(f"`close {' '.join(flags)}` -> exit {code}")
        for line in [*(x for x in out if x.startswith(("Spent", "Total"))), *err.splitlines()]:
            say("   ", line[:220])
