"""Spec §5 and Q4: Copilot, `pause` with an events.jsonl that cannot be decoded, then the close;
which planning files hold the events path. Writes copilot-pause.log beside this file."""

from __future__ import annotations

import json
import shlex
import subprocess
import sys
from pathlib import Path

from probe_matrix import CHIEF, NOW
from rig import TREE, Rig

here = Path(__file__).resolve().parent
head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=TREE, capture_output=True, text=True)
out: list[str] = [f"head {head.stdout.strip()}"]


def holding(r: Rig) -> list[str]:
    return sorted(
        f.relative_to(r.changes).as_posix()
        for f in r.changes.rglob("*")
        if f.is_file()
        and any(s in f.read_text("utf-8", "replace") for s in ("events.jsonl", "session-state"))
        and f.name != ".gitignore"
    )


try:
    r = Rig("e10b", out, host="copilot")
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
    r.run("pause", "--epoch", "1", tail=14)
    r.say(f"paused batch: files naming the events file: {holding(r) or 'none'}")
    r.run("close", "--unpriced", "--yes", tail=6)
    r.say(f"after the close: files naming the events file: {holding(r) or 'none'}")
    r.archive(NOW, CHIEF)
    r.remove()
finally:
    (here / "copilot-pause.log").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
