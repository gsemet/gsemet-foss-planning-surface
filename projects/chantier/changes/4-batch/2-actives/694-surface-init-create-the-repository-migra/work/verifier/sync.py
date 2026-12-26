"""C10 with no live planning sync."""

import json
import os
from datetime import UTC, datetime

from fixtures import make, refused, surface
from h import ROOT, clean

from chantier.core import clock

s, t = ROOT / "s", ROOT / "t"
project = s / "projects" / "t"

print("### C10: planning sync off (a second surface, no Board)")
refused("no Board (again, before the entry)", "u", "s2")

print("### C10: planning sync stopped (prepared entry of a live process)")
state = ROOT / "s2" / ".git" / "chantier" / "board.json"
state.parent.mkdir(exist_ok=True)
had = state.read_text(encoding="utf-8") if state.is_file() else None
entry = {
    "pid": os.getpid(),
    "started": datetime.now(UTC).strftime(clock.FORMAT),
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
