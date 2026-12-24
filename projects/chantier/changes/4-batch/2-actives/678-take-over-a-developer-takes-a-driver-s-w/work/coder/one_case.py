"""Run the scenario's `handover_return` case alone: `python one_case.py <worktree>`."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "scenario"))
import run_scenario as s

s.ARGS = argparse.Namespace(forge="github", keep=False, verbose=True, unit=None, jobs=1)
s.UNITS["direct"] = (245, ["github"], ["handover_return"])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
sys.exit(s.run_unit("direct", "github", out))
