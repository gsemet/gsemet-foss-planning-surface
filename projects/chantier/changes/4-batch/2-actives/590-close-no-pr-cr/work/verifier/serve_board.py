"""CR-590 Verifier: serve the sandbox world's board (never the live planning folder).

usage: python serve_board.py <world root>   (e.g. work/scratch/v2/b)
The world's own env, as the scenario's World sets it: its config folder, its fake gh first on PATH,
no CHANTIER_ROOT/BATCH of the calling session. Listens on 127.0.0.1, a free port, --stop-idle."""

import os
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
env = dict(os.environ)
for var in ("CHANTIER_ROOT", "CHANTIER_BATCH", "CHANTIER_PLUGIN_ROOT", "COPILOT_AGENT_SESSION_ID",
            "T3CODE_THREAD_ID", "CHANTIER_PROJECT"):
    env.pop(var, None)
env.update({"CHANTIER_CONFIG_HOME": str(root / "config"), "FAKE_GH_STATE": str(root / "gh-state.json"),
            "CHANTIER_CLAUDE_PROJECTS": str(root / "claude-projects"), "CHANTIER_HOST": "claude",
            "GIT_CONFIG_GLOBAL": str(root / "gitconfig")})
path_key = next(k for k in env if k.upper() == "PATH")
env[path_key] = f"{root / 'bin'}{os.pathsep}{env[path_key]}"
cmd = [sys.executable, "-m", "chantier", "serve", "--host", "127.0.0.1", "--port", "0", "--stop-idle"]
print("serving", root / "proj", flush=True)
sys.exit(subprocess.call(cmd, cwd=root / "proj", env=env))
