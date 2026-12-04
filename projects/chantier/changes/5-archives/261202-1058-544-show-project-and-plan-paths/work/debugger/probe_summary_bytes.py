"""Probe: run the scenario's `cr_summary` section alone and, at `summary_status_bytes`, print
every STATUS file of both copies that names an absolute path of the world, with the lines.

Run from the worktree root:
  uv run --no-sync --project . python <this file> <worktree>
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import tempfile
from pathlib import Path

wt = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(wt / "scenario"))
import run_scenario as rs  # noqa: E402

rs.ARGS = argparse.Namespace(forge="github", verbose=False, keep=True)
orig = rs.summary_status_bytes


def probe(w, ready):
    orig(w, ready)
    twin = w.root / "proj2"
    root = w.root.as_posix()
    for project in (w.work, twin):
        base = project / ".agents" / "changes"
        for f in sorted(base.rglob("STATUS.*")):
            hits = [ln.strip() for ln in f.read_text(encoding="utf-8").splitlines()
                    if root in ln or str(w.root) in ln or "proj" in ln]
            if hits:
                print(f"== {project.name}: {f.relative_to(base).as_posix()}")
                for h in hits:
                    print("   ", h[:300])


rs.summary_status_bytes = probe
tmp = Path(tempfile.mkdtemp(prefix="cs-probe-"))
cfg = tmp / "gitconfig"
cfg.write_text("[user]\n\tname = scenario\n\temail = scenario@example.com\n", encoding="utf-8")
os.environ["GIT_CONFIG_GLOBAL"] = str(cfg)
rs.cr_summary(tmp / "summary")
print("checks:", rs.CHECKS, "failed:", rs.FAILED)
print("tmp:", tmp)
