"""Specification claims of CR-570 the matrix leaves out. Writes extra.log beside this file.
Usage: <worktree>/.venv/Scripts/python.exe probe_extra.py"""

from __future__ import annotations

import json
import shlex
import subprocess
import sys
import time
from pathlib import Path

from probe_matrix import CHIEF, FLAGS, NOW, SHORT, _meta, held, paused
from rig import CUT, RUNNING, TREE, Rig, ended

OLD = "1111aaaa-2222-4333-8444-555566667777"
DRV = f"{NOW}/subagents/agent-held-1"


def names(out: list[str]) -> None:
    """E1: names `--stopped` refuses; E5: `--unpriced` on a priceable batch keeps `--stopped`."""
    r = Rig("e1", out)
    held(r, lease_env=SHORT, driver=CUT)
    r.transcript(f"{NOW}/subagents/agent-other", ended("o0"))
    time.sleep(2)
    r.say("## E1: held Driver cut (lease expired); unknown name, unheld subagent")
    before = r.snapshot()
    r.run("close", "--stopped", "nobody")
    r.run("close", "--stopped", "agent-other")
    r.where(NOW).unlink()
    r.say("## E4: Foreman gone and held Driver cut: one name alone, then both")
    r.run("close")
    r.run("close", "--stopped", NOW)
    r.run("close", "--stopped", NOW, "--stopped", "agent-held-1")
    r.run("close", "--stopped", NOW, "--stopped", "agent-held-1", "--unpriced")
    r.unchanged(before)
    r.run("close", "--stopped", NOW, "--stopped", "agent-held-1", "--unpriced", "--yes")
    r.archive(NOW, CHIEF)
    r.remove()

    r = Rig("e5", out)
    held(r, lease_env=SHORT)
    time.sleep(2)
    r.say("## E5: priceable batch, held Driver gone: the preview with --unpriced")
    before = r.snapshot()
    r.run("close", "--unpriced")
    r.run("close", "--stopped", "held-1", "--unpriced")
    r.run("close", "--stopped", "held-1")
    r.unchanged(before)
    r.remove()


def live_cut(out: list[str]) -> None:
    """E2: a cut (present) file under a live lease."""
    r = Rig("e2", out)
    held(r, driver=CUT)
    r.say("## E2: held Driver file cut, lease live")
    r.state()
    before = r.snapshot()
    texts = []
    for named in ((), ("--stopped", "held-1"), ("--stopped", "agent-held-1")):
        for f in FLAGS:
            p = r.run("close", *named, *f, show=f == () )
            texts.append((p.returncode, p.stderr))
    r.say(
        f"12 calls: exit {sorted({c for c, _ in texts})}; all name the lease: "
        f"{all('lease 1 of CR-' in t for _, t in texts)}; any 'agents set': "
        f"{any('agents set' in t for _, t in texts)}; any 'chantier close --stopped': "
        f"{any('chantier close --stopped' in t for _, t in texts)}"
    )
    r.unchanged(before)
    r.remove()


def two_files(out: list[str]) -> None:
    """E3: one agent, two files (running and cut), live lease; E9: some calls counted."""
    for tag, other, lease, label in (
        ("e3c", CUT, None, "running + cut, lease live"),
        ("e9", "", SHORT, "ended file + empty file, lease expired"),
    ):
        r = Rig(tag, out)

        def older(cr: str, r: Rig = r, other: str = other) -> None:
            # a real second claim: a new Foreman and its own transcript, under Foreman n.2
            r.run("foreman", "set", "local_foreman_u", "--epoch", "2", ok=True, tail=3)
            r.run("foreman", "transcript", OLD, "--epoch", "2", show=False, ok=True)
            r.transcript(OLD, ended("p0"))
            first = RUNNING if other == CUT else ended("d0")
            r.transcript(DRV, first)
            r.transcript(f"{OLD}/subagents/agent-held-1", other)

        held(r, lease_env=lease, before_merge=older)
        time.sleep(2)
        r.say(f"## {tag.upper()}: one held agent, two files: {label}")
        r.state()
        before = r.snapshot()
        r.run("close")
        if other == CUT:
            r.run("close", "--yes", show=False)
            r.run("close", "--stopped", "nobody")
            r.unchanged(before)
            r.run("close", "--stopped", "agent-held-1")
            r.run("close", "--stopped", "agent-held-1", "--unpriced")
        else:
            r.run("close", "--stopped", "agent-held-1")
            r.unchanged(before)
            r.run("close", "--stopped", "agent-held-1", "--yes")
            r.archive(NOW, OLD, CHIEF)
        r.remove()


def undecodable(out: list[str]) -> None:
    """E6: Foreman transcript that cannot be decoded, or opened."""
    for tag, content, label in (("e6a", b"\xff\xfe\n", "undecodable"), ("e6b", None, "a folder")):
        r = Rig(tag, out)
        paused(r)
        r.where(NOW).unlink()
        if content is None:
            r.where(NOW).mkdir()
        else:
            r.where(NOW).write_bytes(content)
        r.say(f"## E6: the Foreman's transcript is {label}")
        r.run("close", tail=3)
        r.run("close", "--stopped", NOW, tail=3)
        r.run("close", "--stopped", NOW, "--unpriced", tail=4)
        r.run("close", "--stopped", NOW, "--unpriced", "--yes", tail=4)
        if not (r.changes / "4-batch" / "batch.json").exists():
            r.archive(NOW, CHIEF)
        r.remove()


def both_meta(out: list[str]) -> None:
    """E7: Foreman's and Chief of Staff's metadata both bad; E8: running-only declaration."""
    r = Rig("e7", out)
    paused(r)
    _meta(r, NOW, b"{")
    _meta(r, CHIEF, b"{")
    r.say("## E7: both the Foreman's and the Chief of Staff's subagent metadata bad")
    r.run("close", tail=3)
    r.run("close", "--unpriced", "--yes", tail=8)
    r.archive(NOW, CHIEF)
    r.remove()

    r = Rig("e8", out)
    held(r, lease_env=SHORT, driver=RUNNING)
    r.say("## E8: only a running agent declared: the record keeps what it kept before")
    r.run("close", "--stopped", "agent-held-1", tail=4)
    r.run("close", "--stopped", "agent-held-1", "--yes", tail=4)
    data = json.loads(
        next((r.changes / "5-archives" / "batches").glob("batch-*.json")).read_text("utf-8")
    )
    r.say("stopped_agents: " + json.dumps(data["stopped_agents"]))
    r.remove()


def unpaused(out: list[str]) -> None:
    """E13: batch not paused; E11: `pause` and `cost` on a bad .meta.json."""
    r = Rig("e13", out)
    (cr,) = r.open("Held", chief=CHIEF)
    r.steer(NOW)
    r.transcript(CHIEF, ended("h0"))
    r.run("take", cr, "--epoch", "1", show=False, ok=True)
    r.run("order", "drop", cr, "--note", "trash", show=False, ok=True)
    r.run("cancel", cr, "--epoch", "1", show=False, ok=True)
    r.run("order", "done", "O-1", "--epoch", "1", show=False, ok=True)
    r.say("## E13: batch not paused, Foreman transcript gone")
    r.state()
    r.run("close")
    r.say("## E11: not paused, a Foreman subagent's .meta.json bad: pause and cost")
    r.transcript(NOW, ended())
    _meta(r, NOW, b"{")
    r.run("pause", "--epoch", "1", tail=3)
    r.run("cost", tail=3)
    r.run("close", "--unpriced", tail=3)
    r.remove()


def copilot_pause(out: list[str]) -> None:
    """E10: Copilot, `pause` on an events.jsonl that cannot be decoded."""
    r = Rig("e10", out, host="copilot")
    usage = r.root / "usage.jsonl"
    call = {"agent_id": None, "model": "gpt-5.6-luna", "llm_calls": 1, "estimated_usd": 1.0,
            "cost_source": "billed"}
    usage.write_text(json.dumps(call) + "\n", encoding="utf-8")
    fake = [sys.executable, str(TREE / "scenario" / "fake_session_usage.py")]
    index = "https://example.invalid/simple"
    r.env.update(
        CHANTIER_SESSION_USAGE=subprocess.list2cmdline(fake)
        if sys.platform == "win32" else shlex.join(fake),
        FAKE_USAGE_RECORDS=str(usage), FAKE_USAGE_SESSION=NOW, FAKE_USAGE_EXIT="0",
        FAKE_USAGE_ERROR=" ", UV_INDEX=index, FAKE_EXPECT_UV_INDEX=index,
    )
    events = r.root / "cop" / "session-state" / NOW / "events.jsonl"
    events.parent.mkdir(parents=True)
    events.write_bytes(b"\xff\xfe not utf-8\n")
    (cr,) = r.open("Held", chief=CHIEF)
    r.steer(NOW)
    r.run("take", cr, "--epoch", "1", show=False, ok=True)
    r.run("order", "drop", cr, "--note", "trash", show=False, ok=True)
    r.run("cancel", cr, "--epoch", "1", show=False, ok=True)
    r.run("order", "done", "O-1", "--epoch", "1", show=False, ok=True)
    r.say("## E10: Copilot pause with undecodable events.jsonl")
    r.run("pause", "--epoch", "1", tail=14)
    r.remove()


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=TREE, capture_output=True, text=True)
    out: list[str] = [f"head {head.stdout.strip()}"]
    try:
        cases = (names, live_cut, two_files, undecodable, both_meta, unpaused, copilot_pause)
        for case in cases[int(sys.argv[1]) :]:  # from the n-th case on
            case(out)
    except BaseException as e:
        out.append(f"PROBE ERROR {type(e).__name__}")
        raise
    finally:
        (here / f"extra{sys.argv[1]}.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"done: {len(out)} lines")
