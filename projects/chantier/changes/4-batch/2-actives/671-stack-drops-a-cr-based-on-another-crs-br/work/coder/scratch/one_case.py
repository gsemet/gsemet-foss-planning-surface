"""Debug aid: run some cases of the `stack` unit alone. Args: run_scenario.py, out dir, cases."""
import argparse
import importlib.util
import sys
from pathlib import Path

src, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
spec = importlib.util.spec_from_file_location("run_scenario", src)
r = importlib.util.module_from_spec(spec)
sys.modules["run_scenario"] = r
sys.path.insert(0, str(src.parent))
spec.loader.exec_module(r)
r.UNITS["stack"] = (750, ["github"], sys.argv[3].split(","))
r.ARGS = argparse.Namespace(child="stack", forge="github", out=str(out), keep=False,
                            verbose=False, jobs=1, unit=None)
out.mkdir(parents=True, exist_ok=True)
sys.exit(r.run_unit("stack", "github", out))
