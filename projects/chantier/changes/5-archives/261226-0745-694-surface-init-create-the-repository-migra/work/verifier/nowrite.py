"""C10's Board and specification rows with no background writer, so the fingerprint judges migrate
alone; then the profile refusal's `--profile local`."""

import json
import os
from datetime import UTC, datetime

from h import ROOT, ch, clean, tree

from chantier.core import clock

s, t = ROOT / "s", ROOT / "t"
project = s / "projects" / "t"


def both():
    return tree(t), tree(project)


def refused(title):
    print(f"### {title}")
    before = both()
    ch("--project", project, "migrate", cwd=s)
    ch("--project", project, "migrate", "--yes", cwd=s)
    print("clone (every byte, .git too) and surface project unchanged:", both() == before, "\n")


# the surface's Board is stopped by now: a prepared planning sync entry lets migrate reach the writer checks
sync_state = s / ".git" / "chantier" / "board.json"
sync_had = sync_state.read_bytes()
held = json.loads(sync_had)
held["plansync"] = {"pid": os.getpid(), "started": datetime.now(UTC).strftime(clock.FORMAT), "state": "synced", "text": "prepared by the verifier"}
sync_state.write_text(json.dumps(held), encoding="utf-8")

state = t / ".git" / "chantier" / "board.json"
state.parent.mkdir(exist_ok=True)
had = state.read_bytes() if state.is_file() else None
entry = {"pid": os.getpid(), "started": datetime.now(UTC).strftime(clock.FORMAT), "host": "127.0.0.1", "port": 1}
state.write_text(json.dumps({"board": entry}), encoding="utf-8")
refused("C10: a live Board entry (prepared, this probe's own process)")
if had is None:
    state.unlink()
else:
    state.write_bytes(had)

cr = sorted((t / ".agents" / "changes" / "1-inbox").iterdir())[0]
made = not (cr / "work").exists()
(cr / "work").mkdir(exist_ok=True)
(cr / "work" / "specifying").write_text("x\n", encoding="utf-8")
refused("C10: a specification being written (work/specifying)")
(cr / "work" / "specifying").unlink()
if made:
    (cr / "work").rmdir()

print("### the profile row's way out: --profile local")
ch("--profile", "local", "--project", project, "migrate", cwd=s)

sync_state.write_bytes(sync_had)
print("surface state restored")
