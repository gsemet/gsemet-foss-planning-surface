"""Verifier's probe helper: `init` the throwaway planning folder. `init` refuses with no writer,
so a stand-in `writer` entry naming this process is written to the THROWAWAY surface's
`server.json` for the call, then removed: after it, no writer and no server."""

from __future__ import annotations

import datetime
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SURFACE = HERE.parent / "scratch" / "verifier" / "v" / "s"


def main() -> int:
    file = SURFACE / ".git" / "chantier" / "server.json"
    file.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    keys = "pending_since unpushed_since last_commit last_push last_fetch conflict failure"
    entry = {k: None for k in keys.split()}
    entry |= {"pid": os.getpid(), "version": "0", "started": now, "state": "synced", "reason": "",
              "text": "", "since": now, "last_cycle": now, "pending": 0, "ahead": 0}
    file.write_text(json.dumps({"writer": entry}), encoding="utf-8")
    code = subprocess.run(
        [sys.executable, str(HERE / "run.py"), "uuid-griller", "head", "demo", "init"]
    ).returncode
    file.unlink()
    return code


if __name__ == "__main__":
    sys.exit(main())
