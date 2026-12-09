"""Sizes and test-time shares of 04-split-misses.py's moved sets. argv: CR folder, code checkout."""
import importlib.util, sys
from pathlib import Path
sys.dont_write_bytecode = True
cr, code = Path(sys.argv[1]), Path(sys.argv[2])
spec = importlib.util.spec_from_file_location("misses", cr / "experiments/04-split-misses.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
files = m.analyse.test_files(code)
m.analyse.durations(cr / "work/gates/test-132e222b.log", files)
total = sum(f["seconds"] for f in files.values())
for label, s in m.moved_sets(files).items():
    t = sum(files[n]["seconds"] for n in s)
    print(f"{label}: {len(s)} files, {t:.0f} s, {100 * t / total:.1f} %")
