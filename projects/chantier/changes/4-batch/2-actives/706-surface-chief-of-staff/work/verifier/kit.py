"""Run an eval-kit script of the base or head checkout with its own environment, temp under scratch.

usage: python -I kit.py <base|head> <script relative to the checkout> [args...]
"""

import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import flow  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
which, script, args = sys.argv[1], sys.argv[2], sys.argv[3:]
checkout = flow.BASE if which == "base" else flow.HEAD
env = flow.environment(checkout, "-")
for name in ("CHANTIER_SKILL_DIR", "PYTHONPATH", "CHANTIER_HOST", "CHANTIER_CONFIG_HOME", "CHANTIER_CLAUDE_PROJECTS",
             "CLAUDE_CODE_ENTRYPOINT"):
    env.pop(name, None)
temp = flow.SCRATCH / "t"
temp.mkdir(exist_ok=True)
env.update(TEMP=str(temp), TMP=str(temp), TMPDIR=str(temp))
done = subprocess.run(
    [str(checkout / ".venv" / "Scripts" / "python.exe"), str(checkout / script), *args]
    if script != "audit"
    else [str(checkout / ".venv" / "Scripts" / "python.exe"), str(flow.VERIFIER / "audit_nojudge.py"), str(checkout), *args],
    cwd=checkout,
    env=env,
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="replace",
    check=False,
    timeout=900,
)
print((done.stdout + done.stderr).rstrip())
print(f"exit={done.returncode}")
