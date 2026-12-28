"""C10 on a real Board of the clone and a real held watcher lock."""

import time

from h import ROOT, ch

s, code = ROOT / "s", ROOT / "code"
demo = s / "projects" / "demo"
state = code / ".git" / "chantier" / "board.json"
for _ in range(120):
    if state.is_file() and '"board"' in state.read_text(encoding="utf-8"):
        break
    time.sleep(0.5)
print("### C10: a live Chantier Board of the code repository")
ch("--project", demo, "migrate", cwd=s)
ch("--project", demo, "migrate", "--yes", cwd=s)
