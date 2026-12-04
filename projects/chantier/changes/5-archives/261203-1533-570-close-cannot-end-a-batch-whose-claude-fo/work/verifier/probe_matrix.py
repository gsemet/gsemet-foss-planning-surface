"""The six matrix cells of CR-570, each on its own throwaway repository. Writes cell-<n>.log
beside this file. Usage: <worktree>/.venv/Scripts/python.exe probe_matrix.py <cell>..."""

from __future__ import annotations

import json
import shlex
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

from rig import CLI, CUT, RUNNING, TREE, Rig, ended, msg

NOW = "7f3a9c1e-aaaa-4bbb-8ccc-0123456789ab"
CHIEF = "5b2d8e40-dddd-4eee-8fff-ba9876543210"
FLAGS = ((), ("--yes",), ("--unpriced",), ("--unpriced", "--yes"))
SHORT = {"CHANTIER_LEASE_TEST_TTL": "1"}  # the CLI's own test seam: the lease expires in 1 s


def paused(r: Rig) -> str:
    """One CR taken, dropped, cancelled; the batch paused while every transcript reads."""
    (cr,) = r.open("Held", chief=CHIEF)
    r.steer(NOW)
    r.transcript(NOW, ended())
    r.transcript(CHIEF, ended("h0"))
    r.run("take", cr, "--epoch", "1", show=False, ok=True)
    r.run("order", "drop", cr, "--note", "trash", show=False, ok=True)
    r.run("cancel", cr, "--epoch", "1", show=False, ok=True)
    r.run("order", "done", "O-1", "--epoch", "1", show=False, ok=True)
    r.run("pause", "--epoch", "1", show=False, ok=True)
    return cr


def held(r: Rig, lease_env=None, driver: str | None = None, before_merge=None) -> str:
    """One CR taken, its Driver recorded (`agents set`), the user's merge recorded with no
    hand-back: the batch pauses itself and keeps the Driver held."""
    (cr,) = r.open("Held", chief=CHIEF)
    r.steer(NOW)
    r.transcript(NOW, ended())
    r.transcript(CHIEF, ended("h0"))
    r.run("take", cr, "--epoch", "1", show=False, ok=True, env=lease_env)
    r.run("agents", "set", cr, "held-1", "--epoch", "1", show=False, ok=True)
    if driver is not None:
        r.transcript(f"{NOW}/subagents/agent-held-1", driver)
    if before_merge:
        before_merge(cr)
    r.run("order", "merged", cr, show=False, ok=True, env={"CLAUDE_CODE_SESSION_ID": CHIEF})
    return cr


def cell1(out: list[str]) -> None:
    r = Rig("c1", out)
    paused(r)
    r.where(NOW).unlink()
    r.say(f"## the current Foreman's transcript ({NOW}) deleted after the pause")
    r.state()
    before = r.snapshot()
    for f in FLAGS:
        r.run("close", *f)
    r.unchanged(before)
    r.say("## --stopped alone, and with --yes: past the end check, refused on pricing")
    r.run("close", "--stopped", NOW)
    r.run("close", "--stopped", NOW, "--yes")
    r.unchanged(before)
    r.say("## the preview, then the close")
    r.run("close", "--stopped", NOW, "--unpriced")
    r.unchanged(before)
    r.run("close", "--stopped", NOW, "--unpriced", "--yes")
    r.archive(NOW, CHIEF)
    r.remove()


def cell2(out: list[str]) -> None:
    r = Rig("c2", out)
    paused(r)
    r.transcript(NOW, CUT)
    r.say("## cell 2a: the Foreman's transcript has a cut last line")
    before = r.snapshot()
    for f in FLAGS:
        r.run("close", *f)
    r.run("close", "--stopped", NOW)
    r.run("close", "--stopped", NOW, "--yes")
    r.unchanged(before)
    r.run("close", "--stopped", NOW, "--unpriced")
    r.run("close", "--stopped", NOW, "--unpriced", "--yes")
    r.archive(NOW, CHIEF)
    r.remove()
    for tag, name in (("c2b", "held-1"), ("c2c", "agent-held-1")):
        r = Rig(tag, out)
        held(r, lease_env=SHORT)
        time.sleep(2)
        r.say(f"## cell 2b: held Driver with no transcript file, lease expired, named `{name}`")
        r.state()
        before = r.snapshot()
        r.run("close")
        r.run("close", "--yes")
        r.run("close", "--stopped", name)
        r.unchanged(before)
        r.run("close", "--stopped", name, "--yes")
        r.archive(NOW, CHIEF)
        r.remove()


def cell3(out: list[str]) -> None:
    r = Rig("c3", out)
    held(r, lease_env=SHORT, driver=RUNNING)
    r.where(NOW).unlink()
    time.sleep(2)
    r.say("## cell 3a: Foreman's transcript gone, held agent-held-1 reads as running")
    r.state()
    before = r.snapshot()
    for f in FLAGS:
        r.run("close", "--stopped", NOW, *f)
        r.unchanged(before)
    r.say("## no --stopped at all, same state")
    for f in FLAGS:
        r.run("close", *f)
    r.unchanged(before)
    r.remove()

    r = Rig("c3s", out)
    paused(r)
    r.run("agents", "set", "stack", "stacker", "--epoch", "1", ok=True)
    r.say("## cell 3b: a recorded stack agent is the only cause (Foreman's transcript ended)")
    r.state()
    before = r.snapshot()
    for named in ((), ("--stopped", "stacker"), ("--stopped", "agent-stacker"), ("--stopped", NOW)):
        for f in FLAGS:
            r.run("close", *named, *f)
    r.unchanged(before)
    r.say("## cell 3c: stack agent recorded AND the Foreman's transcript gone")
    r.where(NOW).unlink()
    for named in (("--stopped", NOW), ("--stopped", NOW, "--stopped", "stacker")):
        for f in FLAGS:
            r.run("close", *named, *f)
    r.unchanged(before)
    r.remove()


def _lease_matrix(r: Rig) -> None:
    before = r.snapshot()
    texts: list[tuple[int, str]] = []
    for named in ((), ("--stopped", "held-1"), ("--stopped", "agent-held-1")):
        for f in FLAGS:
            p = r.run("close", *named, *f)
            texts.append((p.returncode, p.stderr))
    r.unchanged(before)
    r.say(
        f"over {len(texts)} calls: exit codes {sorted({c for c, _ in texts})}; "
        f"all name 'lease 1 of CR-': {all('lease 1 of CR-' in t for _, t in texts)}; "
        f"all say 'once the lease is no longer live': "
        f"{all('once the lease is no longer live' in t for _, t in texts)}; "
        f"any holds 'agents set': {any('agents set' in t for _, t in texts)}; "
        f"any holds 'chantier close --stopped': "
        f"{any('chantier close --stopped' in t for _, t in texts)}; "
        f"all say 'gate running': {all('gate running' in t for _, t in texts)}; "
        f"any says 'gate running': {any('gate running' in t for _, t in texts)}"
    )


def cell4(out: list[str]) -> None:
    r = Rig("c4a", out)
    held(r)
    r.say("## cell 4a: held Driver, no file, lease live by its expiry (take's own TTL)")
    r.state()
    _lease_matrix(r)
    r.remove()

    r = Rig("c4b", out)
    py = Path(sys.executable).as_posix()
    cmd = f'"{py}" -c "import time; time.sleep(240)"'
    (r.repo / "chantier.yaml").write_text(
        f"long_gate:\n  commands:\n    slow: {json.dumps(cmd)}\n", encoding="utf-8"
    )
    r.git("add", "chantier.yaml")
    r.git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "gate")
    procs: list[subprocess.Popen] = []
    logs = r.root / "gate.out"
    cr_seen: list[str] = []

    def start_gate(cr: str) -> None:
        cr_seen.append(cr)
        tree = r.root / "r.worktrees" / f"batch-01-{cr}"
        r.git("worktree", "add", "-q", "-b", f"chantier/batch-01/{cr.lower()}-held", str(tree), "main")
        sink = logs.open("w", encoding="utf-8")
        procs.append(
            subprocess.Popen(
                [str(CLI), "gate", cr, "slow", "--lease", "1"],
                cwd=tree, env={**r.env, **SHORT}, stdout=sink, stderr=subprocess.STDOUT,
            )
        )
        lock = r.changes / ".long-gate.lock"
        deadline = time.monotonic() + 60
        while time.monotonic() < deadline:
            assert procs[0].poll() is None, logs.read_text("utf-8")
            try:
                with lock.open("rb") as f:
                    f.seek(1)  # byte 0 is the lock itself
                    text = f.read().decode()
            except OSError:
                text = ""
            if cr in text and " pg" in text:
                return
            time.sleep(0.5)
        raise AssertionError("the gate never took its slot")

    try:
        start_gate(held(r, lease_env=SHORT))
        time.sleep(3)
        for ln in logs.read_text("utf-8", "replace").splitlines()[-12:]:
            r.say(f"  gate| {ln}")
        r.say("## cell 4b: held Driver, no file, lease past its expiry, kept by a running long gate")
        r.say(f"gate process alive: {procs[0].poll() is None}; now {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
        r.state()
        _lease_matrix(r)
        r.say(f"gate process still alive after the calls: {procs[0].poll() is None}")
    finally:
        if procs:
            r.run("gate", cr_seen[0], "--stop", env=SHORT, tail=6)
            try:
                procs[0].wait(timeout=60)
            finally:
                r.say(f"gate process (the probe's own) ended: {procs[0].poll() is not None}")
    r.remove()


def _meta(r: Rig, session: str, content: bytes | None) -> None:
    """A subagent beside `session` whose `.meta.json` is bad; None: a folder, so it cannot open."""
    path = r.transcript(f"{session}/subagents/agent-other", ended("o0"))
    meta = path.with_suffix(".meta.json")
    if content is None:
        meta.mkdir()
    else:
        meta.write_bytes(content)


def _raises(r: Rig) -> None:
    before = r.snapshot()
    for f in ((), ("--yes",)):
        r.run("close", *f, tail=3)
    r.unchanged(before)


def _t3(r: Rig) -> None:
    from chantier.costs.t3code import (
        NATIVE_REF, STORE_FILE, TASK_COLUMNS, TASKS, THREAD_COLUMNS, THREADS,
    )

    db = sqlite3.connect(r.root / "t3" / STORE_FILE)
    db.execute(f"CREATE TABLE {THREADS} ({', '.join(THREAD_COLUMNS)})")
    db.execute(f"CREATE TABLE {TASKS} ({', '.join(TASK_COLUMNS)})")
    for thread, native in (("thread-steer", "uuid-steer"), ("thread-chief", "uuid-chief")):
        values = {
            "thread_id": thread,
            "provider": "claudeAgent",
            "payload_json": json.dumps({NATIVE_REF[0]: {NATIVE_REF[1]: native}}),
        }
        db.execute(
            f"INSERT INTO {THREADS} VALUES ({', '.join('?' * len(THREAD_COLUMNS))})",
            [values[c] for c in THREAD_COLUMNS],
        )
    db.commit()
    db.close()
    r.env["T3CODE_THREAD_ID"] = "thread-chief"
    (cr,) = r.open("Held", chief="uuid-chief")
    r.steer("thread-steer")
    r.transcript("uuid-steer", ended("s0"))
    r.transcript("uuid-chief", ended("h0"))
    r.run("take", cr, "--epoch", "1", show=False, ok=True)
    r.run("order", "drop", cr, "--note", "trash", show=False, ok=True)
    r.run("cancel", cr, "--epoch", "1", show=False, ok=True)
    r.run("order", "done", "O-1", "--epoch", "1", show=False, ok=True)
    r.run("pause", "--epoch", "1", show=False, ok=True)
    d = r.record()
    r.say(f"record: host={d['host']} chief_transcripts={d.get('chief_transcripts')} "
          f"foreman_transcripts={d.get('foreman_transcripts')}")


def cell5(out: list[str]) -> None:
    for tag, label, content in (
        ("c5a", "not valid JSON", b"{"),
        ("c5b", "not decodable", b"\xff\xfe\x00"),
        ("c5c", "cannot be opened (a folder)", None),
    ):
        r = Rig(tag, out)
        paused(r)
        _meta(r, NOW, content)
        r.say(f"## cell 5a Claude Code: a Foreman session subagent's .meta.json {label}")
        _raises(r)
        r.run("close", "--unpriced")
        r.run("close", "--unpriced", "--yes")
        r.archive(NOW, CHIEF)
        r.remove()

    r = Rig("c5t", out, host="t3code")
    r.say("## cell 5b T3 Code (made-up store): the Foreman thread's session, bad .meta.json")
    _t3(r)
    _meta(r, "uuid-steer", b"{")
    _raises(r)
    r.run("close", "--unpriced")
    r.run("close", "--unpriced", "--yes")
    r.archive("thread-steer", "thread-chief", "uuid-steer", "uuid-chief")
    r.remove()

    pages: dict[str, str] = {}
    for tag, bad in (("c5k", False), ("c5d", True)):
        r = Rig(tag, out)
        paused(r)
        if bad:
            r.say("## cell 5c Claude Code: only a Chief of Staff subagent's .meta.json is bad")
            _meta(r, CHIEF, b"{")
            _raises(r)
        else:
            r.say("## cell 5c control: the same batch, the Chief of Staff subagent's metadata good")
            _meta(r, CHIEF, b'{"agentType": "Explore"}')
            r.run("close", "--unpriced", tail=4)
        flags = ("--unpriced",) if bad else ()
        r.run("close", *flags)
        r.run("close", *flags, "--yes", tail=14)
        data, page = r.archive(NOW, CHIEF)
        r.say(f"closed_unpriced in record: {'closed_unpriced' in data}; "
              f"'final cost unknown' in page: {'final cost unknown' in page}")
        pages["bad" if bad else "good"] = r.clean(page)
        r.remove()
    import difflib

    out.append("## cell 5c: batch-01.md, control (-) against the unread one (+), changed lines only")
    for ln in difflib.unified_diff(
        pages["good"].splitlines(), pages["bad"].splitlines(), lineterm="", n=0
    ):
        out.append("  " + ln)

    r = Rig("c5u", out, host="t3code")
    r.say("## cell 5d T3 Code (extra): only a Chief of Staff subagent's .meta.json is bad")
    _t3(r)
    _meta(r, "uuid-chief", b"{")
    _raises(r)
    r.run("close", "--unpriced")
    r.run("close", "--unpriced", "--yes", tail=14)
    data, page = r.archive("thread-steer", "thread-chief", "uuid-steer", "uuid-chief")
    r.say(f"closed_unpriced in record: {'closed_unpriced' in data}")
    r.remove()


def cell6(out: list[str]) -> None:
    for tag, label, content in (
        ("c6a", "not decodable", b"\xff\xfe not utf-8\n"),
        ("c6b", "cannot be opened (a folder)", None),
    ):
        r = Rig(tag, out, host="copilot")
        usage = r.root / "usage.jsonl"
        call = {"agent_id": None, "model": "gpt-5.6-luna", "llm_calls": 1,
                "estimated_usd": 1.0, "cost_source": "billed"}
        usage.write_text(json.dumps(call) + "\n", encoding="utf-8")
        fake = [sys.executable, str(TREE / "scenario" / "fake_session_usage.py")]
        index = "https://example.invalid/simple"
        r.env.update(
            CHANTIER_SESSION_USAGE=subprocess.list2cmdline(fake)
            if sys.platform == "win32" else shlex.join(fake),
            FAKE_USAGE_RECORDS=str(usage), FAKE_USAGE_SESSION=NOW, FAKE_USAGE_EXIT="0",
            FAKE_USAGE_ERROR=" ", UV_INDEX=index, FAKE_EXPECT_UV_INDEX=index,
        )
        paused(r)
        d = r.record()
        r.say(f"## cell 6 Copilot (fake usage helper): events.jsonl {label}; record host={d['host']}")
        events = r.root / "cop" / "session-state" / NOW / "events.jsonl"
        events.parent.mkdir(parents=True)
        if content is None:
            events.mkdir()
        else:
            events.write_bytes(content)
        before = r.snapshot()
        r.run("close")
        r.run("close", "--yes")
        r.unchanged(before)
        r.run("close", "--unpriced")
        r.run("close", "--unpriced", "--yes")
        r.archive(NOW, CHIEF)
        r.remove()


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=TREE, capture_output=True, text=True)
    for n in sys.argv[1:]:
        out: list[str] = [f"head {head.stdout.strip()}"]
        try:
            globals()[f"cell{n}"](out)
        except BaseException as e:
            out.append(f"PROBE ERROR {type(e).__name__}")
            raise
        finally:
            (here / f"cell-{n}.log").write_text("\n".join(out) + "\n", encoding="utf-8")
        print(f"cell {n} done: {len(out)} lines")
