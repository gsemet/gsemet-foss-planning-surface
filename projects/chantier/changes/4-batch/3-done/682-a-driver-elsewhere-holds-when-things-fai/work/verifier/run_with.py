"""`python -B run_with.py <pytest args>`: pytest with this folder's plugins importable."""

import os
import sys
from pathlib import Path

import pytest

HERE = str(Path(__file__).resolve().parent)
sys.path.insert(0, HERE)
os.environ["PYTHONPATH"] = HERE
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import chantier  # noqa: E402

where = Path(chantier.__file__).resolve()
print("package under test:", "/".join(where.parts[-7:]), flush=True)
print("in the worktree:", where.is_relative_to(Path.cwd().resolve()), flush=True)
sys.exit(pytest.main(["-p", "no:cacheprovider", *sys.argv[1:]]))
