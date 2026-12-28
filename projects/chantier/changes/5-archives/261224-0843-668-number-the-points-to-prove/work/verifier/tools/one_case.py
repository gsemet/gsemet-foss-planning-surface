"""Run the one scenario case the CR changes (handback_proofs, section 12b), alone, as the
`gates` unit cut to it: one_case.py <worktree> <out folder>. The harness keeps its own tmp."""

import argparse
import importlib.util
import sys
from pathlib import Path

tree, out = Path(sys.argv[1]), Path(sys.argv[2])
sys.dont_write_bytecode = True
sys.path.insert(0, str(tree / "scenario"))
spec = importlib.util.spec_from_file_location("run_scenario", tree / "scenario" / "run_scenario.py")
scenario = importlib.util.module_from_spec(spec)
sys.modules["run_scenario"] = scenario
spec.loader.exec_module(scenario)
scenario.ARGS = argparse.Namespace(verbose=False, keep=False, forge="github")
seconds, forges, _ = scenario.UNITS["gates"]
scenario.UNITS["gates"] = (seconds, forges, ["handback_proofs"])
out.mkdir(parents=True, exist_ok=True)
sys.exit(scenario.run_unit("gates", "github", out))
