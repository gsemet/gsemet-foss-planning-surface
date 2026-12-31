"""Run only `forge_hub` (scenario section 16d) of the `surface-board` unit, with the link probe.

usage: python -B probe.py <worktree> <out dir> [<seconds to hold one welcome> [<its silent limit, s>]]
"""

import argparse
import os
import sys
from pathlib import Path

NOTES = Path(__file__).resolve().parent
worktree, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(worktree / "scenario"))
import run_scenario as rs  # noqa: E402

rs.ARGS = argparse.Namespace(forge="github", keep=False, verbose=False)
rs.UNITS["surface-board"] = (780, ["github"], ["forge_hub"])
os.environ["PROBE_LOG"] = str(out / "links.txt")
if len(sys.argv) > 3:
    os.environ["PROBE_WELCOME_DELAY"] = sys.argv[3]
if len(sys.argv) > 4:
    os.environ["PROBE_SILENT_S"] = sys.argv[4]
for old in ("links.txt", "links.txt.delayed"):
    (out / old).unlink(missing_ok=True)

build = rs.SurfaceWorld.__init__


def with_shim(self, root):
    build(self, root)
    self.env["PYTHONPATH"] = str(NOTES / "shim") + os.pathsep + self.env["PYTHONPATH"]


rs.SurfaceWorld.__init__ = with_shim
code = rs.run_unit("surface-board", "github", out)
print((out / "surface-board-github.json").read_text(encoding="utf-8")[:3000])
sys.exit(code)
