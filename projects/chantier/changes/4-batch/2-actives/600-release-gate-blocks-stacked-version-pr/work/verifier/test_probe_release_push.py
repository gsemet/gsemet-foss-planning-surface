"""Verifier probe (not part of the CR): in a stack, `chantier push` of a release CR over a ready,
unmerged CR, with an image in the commit, against a bare remote, with no `release go`.

Copied beside the tests of a scratch checkout and run there with the head's source."""

from __future__ import annotations

from pathlib import Path

import chantier as package
import pytest
from batch_helpers import events, record, write_record
from conftest import Chantier, sh
from stack_world import Batch, stack_of
from test_gate_carry import git_at


def test_probe(
    repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    crs = stack_of(Batch("probe", ("Cr a", "Cr rel")), repo, chantier, monkeypatch)
    remote = tmp_path / "remote.git"
    sh("git", "init", "-q", "--bare", "-b", "main", str(remote))
    sh("git", "remote", "set-url", "origin", str(remote), cwd=repo)
    data = record(repo)
    data["crs"][0]["status"] = "ready"
    data["crs"][1].update(kind="release", after=[crs[0]["id"]])
    write_record(repo, data)
    wt = Path(crs[1]["worktree"])
    (wt / "shot.png").write_bytes(b"\x89PNG\r\n\x1a\n")
    git_at(wt, "add", "shot.png")
    git_at(wt, "-c", "user.name=p", "-c", "user.email=p@example.com", "commit", "-qm", "release")
    code, out, err = chantier("push", crs[1]["id"])
    print("src:", package.__file__)
    print("push exit", code, out, err)
    assert code == 0, err
    assert [e for e in events(repo) if e["kind"] == "release-go"] == []
