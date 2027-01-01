"""Verifier probe for CR-703: one long-running command (a board, a watcher) as one session of a
scratch project, in this process, so that stopping the task stops the command.

usage: probe_serve.py <src> <repo> <host> <own> <args...>"""

import os
import runpy
import sys
from pathlib import Path

probe = runpy.run_path(str(Path(__file__).with_name("probe_full.py")), run_name="probe")
src, repo = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
env = probe["env_for"](repo.parent, src, sys.argv[3], sys.argv[4])
os.environ.clear()
os.environ.update(env)
os.chdir(repo)
sys.path.insert(0, str(src))
sys.argv = ["chantier", *sys.argv[5:]]
sys.stdout.reconfigure(line_buffering=True)
runpy.run_module("chantier", run_name="__main__", alter_sys=True)
