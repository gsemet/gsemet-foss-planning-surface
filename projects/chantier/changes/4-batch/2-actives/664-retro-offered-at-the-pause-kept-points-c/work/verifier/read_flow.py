"""Print the head's help topics and the two steering briefs, from a scratch project.

Run: python read_flow.py <head worktree> <scratch project> <output folder>
"""

import os
import subprocess
import sys
from pathlib import Path

WT, REPO, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
ENV = {
    k: v
    for k, v in os.environ.items()
    if not k.startswith(("CHANTIER_", "CLAUDE_CODE", "T3CODE_", "COPILOT_")) and k != "AI_AGENT"
}
ENV.update(CHANTIER_HOST="claude", CLAUDE_CODE_ENTRYPOINT="claude-desktop", PYTHONUTF8="1",
           CHANTIER_CONFIG_HOME=str(REPO.parent / "cfg"))
OUT.mkdir(parents=True, exist_ok=True)
CALLS = {
    name: ["help", name]
    for name in ("retro", "retro-route", "factory", "batch-pause", "batch-close", "release-end")
}
CALLS["brief-foreman"] = ["brief", "foreman", "--batch", "batch-01", "--epoch", "1"]
CALLS["brief-chief-of-staff"] = ["brief", "chief-of-staff", "--batch", "batch-01"]
for name, args in CALLS.items():
    p = subprocess.run(["uv", "run", "--no-sync", "--project", str(WT), "chantier", *args], cwd=REPO,
                       env=ENV, capture_output=True, text=True, encoding="utf-8")
    text = p.stdout + p.stderr
    (OUT / f"{name}.log").write_text(text, encoding="utf-8")
    print(name, "exit", p.returncode, len(text), "chars")
