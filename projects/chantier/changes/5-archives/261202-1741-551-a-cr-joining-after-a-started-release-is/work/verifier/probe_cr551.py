"""Verifier probe for CR-551: runs the real commands in-process on prepared batches (the tests'
helpers) and prints each command with its exit code, stdout and stderr. Copied into the detached
worktree's tests/ folder as test_zz_probe_cr551.py and run with `pytest -s`."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import pytest
from conftest import Chantier
from release_world import PR, after, join, releases_after, untouched
from test_batch_end import cr, patch
from test_release_order import entry, loaded, stacked
from test_release_waits_edit import act, log, log_bytes, started

from chantier.core.repo import Repo
from chantier.stacks import in_order, stack_base


_OUT = os.environ["PROBE_OUT"]


def print(*a: Any) -> None:  # noqa: A001 - capsys holds stdout; write the probe log aside
    with open(_OUT, "a", encoding="utf-8") as f:
        f.write(" ".join(map(str, a)) + chr(10))


def run(chantier: Chantier, *args: Any) -> tuple[int, list[str], str]:
    code, out, err = chantier(*args)
    print(f"\n$ chantier {' '.join(map(str, args))}\nexit {code}")
    for ln in out:
        print(f"  out| {ln}")
    for ln in err.strip().splitlines():
        print(f"  err| {ln}")
    return code, out, err


def title(t: str) -> None:
    print(f"\n===== {t}")


@pytest.mark.parametrize("status", ["working", "blocked"])
def test_p1_started_not_acted(repo: Path, chantier: Chantier, monkeypatch, status: str) -> None:
    title(f"claim 1: started ({status}), not acted")
    (a, b), rel = releases_after(repo, chantier, monkeypatch, "Alpha", "Beta")
    run(chantier, "order", "after", rel, "--remove", b)
    started(repo, rel, status=status)
    print(f"record: {rel} status={cr(repo, rel)['status']} attempts={cr(repo, rel)['attempts']} after={after(repo, rel)}")
    for args in (("--add", b), ("--remove", b), ("--note", f"{a},{b}"), ("--remove", a)):
        _, out, _ = run(chantier, "order", "after", rel, *args)
        print(f"record after={after(repo, rel)}; relay lines={sum('relays the new wait' in x for x in out)}")


@pytest.mark.parametrize(
    "kind", ["pr", "ship", "push", "approval", "procedure", "go", "published", "merged"]
)
def test_p2_acted(repo: Path, chantier: Chantier, monkeypatch, kind: str) -> None:
    title(f"claim 2: started (blocked), act={kind}")
    (a, b), rel = releases_after(repo, chantier, monkeypatch, "Alpha", "Beta")
    run(chantier, "order", "after", rel, "--remove", b)
    started(repo, rel, status="blocked")
    act(repo, rel, kind)
    before, lb = untouched(repo), log_bytes(repo)
    for args in (("--add", b), ("--remove", a), ("--note", b)):
        run(chantier, "order", "after", rel, *args)
    print(f"record untouched: {untouched(repo) == before}; events untouched: {log_bytes(repo) == lb}; after={after(repo, rel)}")


@pytest.mark.parametrize("kind", ["pr", "go"])
def test_p2_routes(repo: Path, chantier: Chantier, monkeypatch, kind: str) -> None:
    title(f"claim 2 routes: working with PR recorded, act={kind}")
    (a,), rel = releases_after(repo, chantier, monkeypatch, "Alpha")
    started(repo, rel, pr=PR)
    if kind == "go":
        log(repo, "release-go", rel, action="tag v1", result="go")
    route = ("order", "drop", rel, "--note", "trash") if kind == "pr" else (
        "order", "abandon", rel, "--note", "gone")
    run(chantier, "order", "after", rel, "--remove", a)
    run(chantier, *route)
    patch(repo, rel, status="ready")
    print(f"-- status set to ready")
    run(chantier, "order", "after", rel, "--remove", a)
    run(chantier, *route)


@pytest.mark.parametrize("kind", ["grant", "refused-go"])
def test_p3_unspent(repo: Path, chantier: Chantier, monkeypatch, kind: str) -> None:
    title(f"claim 3: started, {kind} only")
    (a, b), rel = releases_after(repo, chantier, monkeypatch, "Alpha", "Beta")
    started(repo, rel)
    if kind == "grant":
        patch(repo, rel, grant={"autonomous": 1, "published": 0, "fixes": True})
        print(f"grant={cr(repo, rel)['grant']}")
    else:
        log(repo, "release-go", rel, action="tag v1", result="budget")
        print("event: release-go result=budget")
    run(chantier, "order", "after", rel, "--remove", b)
    print(f"after={after(repo, rel)}")
    run(chantier, "order", "after", rel, "--note", f"{a},{b}")
    print(f"after={after(repo, rel)}")


def test_p3_leaving_and_hold(repo: Path, chantier: Chantier, monkeypatch) -> None:
    title("claim 3: leaving release, and order hold")
    (_, b), rel = releases_after(repo, chantier, monkeypatch, "Alpha", "Beta")
    started(repo, rel)
    run(chantier, "order", "hold", rel)
    started(repo, rel, left_to="trash")
    before = untouched(repo)
    run(chantier, "order", "after", rel, "--remove", b)
    print(f"record untouched: {untouched(repo) == before}")


def test_p4_order_add(repo: Path, chantier: Chantier, monkeypatch) -> None:
    title("claim 4: order add with a started, not-acted release")
    (a, b), rel = releases_after(repo, chantier, monkeypatch, "Alpha", "Beta")
    run(chantier, "order", "after", rel, "--remove", b)
    started(repo, rel, status="blocked")
    late, out = join(repo, chantier, "Late")
    print("$ chantier order add --note <Late>  (join helper) ->")
    for ln in out:
        print(f"  out| {ln}")
    print(f"after({rel})={after(repo, rel)}")
    patch(repo, late, status="ready", pr=PR.replace("346", "347"), pr_draft=False)
    _, o, _ = run(chantier, "status")
    print(f"BEFORE edit: lines naming {late} with 'do not merge': {[x for x in o if late in x and 'do not merge' in x]}")
    run(chantier, "order", "after", rel, "--add", late)
    _, o, _ = run(chantier, "status")
    print(f"AFTER edit: lines naming {late} with 'do not merge': {[x for x in o if late in x and 'do not merge' in x]}")
    run(chantier, "judge", late, "--epoch", 1)


@pytest.mark.parametrize("mode", ["stack", "series", "parallel"])
def test_p5_standing(repo: Path, chantier: Chantier, monkeypatch, mode: str) -> None:
    title(f"claim 5: {mode}, C started standing on the release")
    a, b, rel, c = stacked(repo, chantier, monkeypatch, mode)
    patch(repo, c, status="working", attempts=1)
    before, lb = untouched(repo), log_bytes(repo)
    run(chantier, "order", "after", rel, "--add", c)
    if mode == "parallel":
        run(chantier, "order", "after", rel, "--remove", c)
    run(chantier, "order", "after", rel, "--note", f"{a},{b},{c}")
    if mode != "parallel":
        print(f"record untouched: {untouched(repo) == before}; events untouched: {log_bytes(repo) == lb}")


@pytest.mark.parametrize("mode", ["stack", "series", "parallel"])
def test_p5_follow(repo: Path, chantier: Chantier, monkeypatch, mode: str) -> None:
    title(f"claim 5: {mode}, stacked helper, --add C then --remove C")
    a, b, rel, c = stacked(repo, chantier, monkeypatch, mode)
    for x in (a, b, c):
        patch(repo, x, stacked=True)
    here = Repo.find(repo)

    def show(when: str) -> None:
        d = loaded(repo)
        print(f"{when}: in_order={[x.id for x in in_order(d)]} stack_base(rel, planned)="
              f"{stack_base(d, entry(d, rel), here, planned=True)}; B={entry(d, b).branch}; C={entry(d, c).branch}")

    show("before")
    run(chantier, "order", "after", rel, "--add", c)
    show("after --add")
    run(chantier, "order", "after", rel, "--remove", c)
    show("after --remove")
