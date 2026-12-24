"""CR-659: the two roles whose `brief` needs more words also warn.

Run: python -I roles2.py <scratch> <head worktree> <base worktree>
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("probe", Path(__file__).with_name("probe.py"))
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)  # takes the same three arguments
probe.RUN = probe.S / "z"

probe.remove(probe.RUN)
p = probe.project("1")
probe.declare(p)
(p / ".agents/changes/5-archives/261201-1000-990-demo-record").mkdir(parents=True)
(p.parent / "retro-points.md").write_text("- [chantier] a problem: its fix\n", encoding="utf-8")
for role, words in (
    ("retro-critic", ["--points", str(p.parent / "retro-points.md")]),
    ("demo-driver", ["--kind", "asked", "--crs", "CR-990", "--commit", "HEAD", "--record-cr", "CR-990"]),
):
    code, out, err = probe.chantier(p, "brief", role, *words)
    warned = [x for x in err.splitlines() if x.startswith("warning: this project plans in")]
    probe.say(f"{role}: exit {code}, warnings {len(warned)}, stdout warns: {'plans in' in out}")
    if not warned:
        probe.say("  stderr:", err[:300])
probe.remove(probe.RUN)
