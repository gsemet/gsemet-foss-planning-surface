"""Verifier probes of CR-530: each prints what the CLI printed."""
from __future__ import annotations

from pathlib import Path

import pytest
from batch_helpers import open_batch, record, write_record
from conftest import Chantier
from release_world import HEAD, PR
from test_batch_end import cr, patch
from test_release_carries import carried, gone, world, take_refused
from stack_world import Batch  # noqa: F401
from chantier.core.errors import EXIT_PRECONDITION


def show(title, text):
    out = Path(__file__).with_name("transcript.txt")
    with out.open("a", encoding="utf-8") as f:
        f.write(f"\n=== {title}\n{text}\n")


@pytest.mark.parametrize("kind", ["change", "release"])
@pytest.mark.parametrize("mode", ["stack", "series"])
def test_1_drop_with_started_cr_above(repo, chantier, monkeypatch, mode, kind):
    a, b, c, d = world(repo, chantier, monkeypatch, mode, kind)
    text = gone(chantier, b, "ready")
    show(f"1 {mode}/{kind} order drop", text)
    first = next(x for x in text.splitlines() if "carry" in x)
    assert first == f"{c} carry {b}'s changes: do not merge them until it is out", first
    assert carried(repo, c) == [b] and not carried(repo, d)
    code, out, err = chantier("status")
    line = [x for x in out if x.startswith("handed back:") and c in x]
    show("status", "\n".join(line))
    assert f"do not merge: carries {b}'s changes" in line[0]
    code, _, err = chantier("stack", "--out-of-draft", c)
    show("out-of-draft", f"exit {code}: {err}")
    assert code == EXIT_PRECONDITION and (b in err or mode == "series")
    code, out, err = chantier("next", "--epoch", 1)
    show("next", "\n".join(out))
    if mode == "series":
        take_refused(chantier, d, f"{c} carries {b}'s changes")
    else:
        patch(repo, d, after=[c])
        code, _, err = chantier("take", d, "--epoch", 1)
        show("take D after C", f"exit {code}: {err}")
        assert code == EXIT_PRECONDITION and f"{c} carries {b}'s changes" in err


def test_2_middle_of_three(repo, chantier, monkeypatch):
    a, b, c = open_batch(repo, chantier, monkeypatch, "A", "B", "C", args=("--mode", "stack"))
    for i, x in enumerate((a, b)):
        patch(repo, x, status="ready", attempts=1, pr=f"{PR}{i}", head=HEAD)
    patch(repo, c, status="ready", attempts=1, pr=PR + "9", pr_draft=False)
    text = gone(chantier, b, "ready")
    show("2 middle", text)
    assert carried(repo, c) == [b] and not carried(repo, a)


def test_3_parallel(repo, chantier, monkeypatch):
    a, b, c, d, e = open_batch(repo, chantier, monkeypatch, "A", "B", "C", "D", "E")
    patch(repo, b, status="ready", attempts=1, pr=PR, head=HEAD, kind="change")
    patch(repo, c, status="ready", attempts=1, pr=PR + "3", after=[b])  # started, names b
    patch(repo, d, after=[b])  # not started
    patch(repo, e, status="ready", attempts=1, pr=PR + "5")  # started, does not name b
    text = gone(chantier, b, "ready")
    show("3 parallel", text)
    assert carried(repo, c) == [b]
    assert not carried(repo, d) and not carried(repo, e) and not carried(repo, a)
    assert "series, bottom up" not in text


def test_5_never_shipped_and_merged(repo, chantier, monkeypatch):
    a, b, c, d = world(repo, chantier, monkeypatch, "stack", "change", head=None)
    text = gone(chantier, b, "ready")
    show("5a never shipped", text)
    assert "carry" not in text and not carried(repo, c)


def test_5b_merged_pr(repo, chantier, monkeypatch):
    a, b, c, d = world(repo, chantier, monkeypatch, "stack", "release", release_actions=["published: v1"], merged_pr=PR)
    code, out, err = chantier("order", "abandon", b, "--note", "stop")
    show("5b merged pr abandon", "\n".join(out) + err)
    assert "carry" not in "\n".join(out) and not carried(repo, c)


def test_6_cancel_after_drop(repo, chantier, monkeypatch):
    a, b, c, d = world(repo, chantier, monkeypatch, "stack", "change", status="working", pr=None)
    text = gone(chantier, b, "ready")
    show("6 drop working", text)
    assert carried(repo, c) == [b]
    code, out, err = chantier("cancel", b, "--epoch", 1)
    show("6 cancel", repr(out) + err)
    assert code == 0 and not any("carry" in x for x in out) and carried(repo, c) == [b]


@pytest.mark.parametrize("shipped", [True, False])
@pytest.mark.parametrize("mode", ["stack", "series", "parallel"])
def test_4_held_drop(repo, chantier, monkeypatch, mode, shipped):
    a, b, _ = open_batch(repo, chantier, monkeypatch, "A", "B", "C", args=("--mode", mode))
    data = record(repo)
    data["crs"][0].update(status="blocked", held="O-1", head=HEAD if shipped else None)
    data["crs"][1].update(status="working", after=[a], attempts=1)
    write_record(repo, data)
    code, out, err = chantier("order", "drop", a, "--note", "trash")
    assert code == 0, err
    show(f"4 held {mode} shipped={shipped}", "\n".join(out))
    text = "\n".join(out)
    head = f"{a} was held; waiting with it: {b}"
    if shipped:
        assert carried(repo, b) == [a]
        (line,) = [x for x in out if x.startswith(head)]
        assert line == head or line.rstrip(": ") == head, line
        assert text.count("take stack --note") + text.count(f"rebase: {a} dropped") == 1
    else:
        assert not carried(repo, b)
        (line,) = [x for x in out if x.startswith(head)]
        assert len(line) > len(head) + 5, line  # today's tail
