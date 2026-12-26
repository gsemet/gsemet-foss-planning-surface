"""C10 with a real seatless watcher of the clone and with no live planning sync."""

import json
import os
import subprocess
import sys
import time
from datetime import UTC, datetime

from fixtures import dry, make, refused, surface
from h import ROOT, clean, env

s, t = ROOT / "s", ROOT / "t"
project = s / "projects" / "t"

print("### C10: a live watcher of the clone")
watcher = subprocess.Popen(
    [sys.executable, "-m", "chantier", "watch", "--no-seat", "--stream", "--after", "0"],
    cwd=t,
    env=env(),
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
try:
    for _ in range(60):
        r = subprocess.run(
            [sys.executable, "-m", "chantier", "--project", str(project), "migrate"],
            cwd=s,
            env=env(),
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if "watcher" in r.stderr or watcher.poll() is not None:
            break
        time.sleep(0.5)
    print("watcher process still running:", watcher.poll() is None, f"(PID {watcher.pid})")
    refused("C10: watcher", "t")
finally:
    watcher.terminate()
    watcher.wait(timeout=30)
    print("watcher ended, exit code set:", watcher.poll() is not None)
dry("after the watcher ended", "t")

print("### C10: planning sync off (a second surface, no Board)")
surface("s2")
make("u", "s2")
refused("no Board", "u", "s2")

print("### C10: planning sync stopped (prepared entry of a live process)")
state = ROOT / "s2" / ".git" / "chantier" / "board.json"
state.parent.mkdir(exist_ok=True)
had = state.read_text(encoding="utf-8") if state.is_file() else None
entry = {
    "pid": os.getpid(),
    "started": datetime.now(UTC).isoformat(timespec="seconds"),
    "state": "stopped",
    "text": "prepared by the verifier",
}
state.write_text(json.dumps({"plansync": entry}), encoding="utf-8")
refused("stopped", "u", "s2")
if had is None:
    state.unlink()
else:
    state.write_text(had, encoding="utf-8")
print(clean(f"s2 state restored: {state}"))
