"""Run tests of <base worktree> against <base worktree>'s CLI source, in <head>'s environment.

Run: python base_tests.py <head worktree> <base worktree> <pytest args>...
"""

import os
import subprocess
import sys

head, base, args = sys.argv[1], sys.argv[2], sys.argv[3:]
env = dict(os.environ, PYTHONPATH=base + "/skills/chantier/scripts/cli/src", PYTHONDONTWRITEBYTECODE="1")
run = ["uv", "run", "--no-sync", "--project", head, "python", "-m"]
subprocess.run(
    [*run, "chantier", "--version"], cwd=base, env=env, check=False, capture_output=True
)
where = subprocess.run(
    ["uv", "run", "--no-sync", "--project", head, "python", "-c", "import chantier;print(chantier.__file__)"],
    cwd=base, env=env, capture_output=True, text=True, check=True,
)
print("chantier from:", where.stdout.strip().replace(base, "<base>"))
sys.exit(subprocess.run([*run, "pytest", "-q", "-p", "no:cacheprovider", *args], cwd=base, env=env).returncode)
