"""The Verifier's probe: the CR's CLI (or the base's) on the made-up surface beside this file.
`python vprobe.py <head|base> <folder under scratch> <chantier args...>`"""

import os
import subprocess
import sys
from pathlib import Path

SCRATCH = Path(__file__).resolve().parent
CODE = {
    "head": __import__("os").path.expanduser("~/Projets/chantier.worktrees/batch-38-CR-708"),
    "base": __import__("os").path.expanduser("~/Projets/chantier"),
}

which, folder, *args = sys.argv[1:]
env = {k: v for k, v in os.environ.items() if k not in ("CHANTIER_ROOT", "CLAUDE_CODE_SESSION_ID")}
env["CLAUDE_CODE_SESSION_ID"] = "verifier-probe-chief"
env["CHANTIER_HOST"] = os.environ.get("PROBE_HOST", "t3code")
env["T3CODE_THREAD_ID"] = "verifier-probe-chief"
env["PYTHONDONTWRITEBYTECODE"] = "1"
done = subprocess.run(
    ["uv", "run", "--no-sync", "--project", CODE[which], "chantier", *args],
    cwd=SCRATCH / folder,
    env=env,
    capture_output=True,
    encoding="utf-8",
    timeout=90,
)
sys.stdout.reconfigure(encoding="utf-8")
print(f"$ [{which}] (in {folder}) chantier {' '.join(args)}")
print(done.stdout.rstrip())
if done.stderr.strip():
    print("stderr: " + done.stderr.rstrip())
print(f"exit={done.returncode}")
