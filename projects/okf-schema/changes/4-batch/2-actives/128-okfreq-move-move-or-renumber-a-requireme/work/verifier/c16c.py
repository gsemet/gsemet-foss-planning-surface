"""C16 on a prepared project: baseline, move, refresh, validate and both --check."""

import shutil

from probe_lib2 import CORE, V, run, say

project = V / "c16"
shutil.copytree(V / "ref", project)
say("--- baseline, not moved")
run(project, "validate", "requirements")
say("--- moved")
run(project, "move", f"{CORE}-001", "--scope", "export", "--path", "requirements", "--yes", show=False)
for args in (["update-coverage", "requirements"], ["lint", "requirements"], ["validate", "requirements"],
             ["update-coverage", "requirements", "--check"], ["lint", "requirements", "--check"]):
    run(project, *args)
