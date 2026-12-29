"""`python run_probe.py <tree> [ambient T3 Code thread id]`: run the probe against <tree>'s code.

<tree> holds `skills/` and `scenario/`. Nothing is written in it (no pytest cache, no bytecode)."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PYTHON = "C:/Users/gaeta/Projets/chantier.worktrees/batch-38-CR-703/.venv/Scripts/python.exe"

tree = Path(sys.argv[1]).resolve()
cli = tree / "skills" / "chantier" / "scripts" / "cli"
env = {
    **os.environ,
    "PYTHONPATH": os.pathsep.join([str(cli / "src"), str(cli / "tests"), str(HERE)]),
    "PYTHONDONTWRITEBYTECODE": "1",
    "PROBE_AMBIENT_T3": sys.argv[2] if len(sys.argv) > 2 else "",
}
code = (
    "import chantier, sys, pytest; print('code under test:', chantier.__file__); "
    "sys.exit(pytest.main(['-q', '-s', '-p', 'conftest', '-p', 'no:cacheprovider', "
    f"'--rootdir', {str(HERE)!r}, {str(HERE / 'probe_copilot_close.py')!r}]))"
)
sys.exit(subprocess.run([PYTHON, "-c", code], env=env, cwd=HERE, check=False).returncode)
