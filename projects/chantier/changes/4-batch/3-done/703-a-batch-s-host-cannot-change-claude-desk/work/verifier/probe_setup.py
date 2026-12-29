"""Verifier probe for CR-703 (C3, C12): the scratch project `k`, opened by a T3 Code Chief of
Staff, claimed on Claude Code, then claimed again from a T3 Code thread. Every id is made up.

usage: probe_setup.py <src> <scratch>"""

import runpy
import sys
from pathlib import Path

probe = runpy.run_path(str(Path(__file__).with_name("probe_full.py")), run_name="probe")
src, root = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
for name in ("home", "cfg", "tr", "t3"):
    (root / name).mkdir(parents=True, exist_ok=True)
f = probe["Flow"](src, root)
repo = f.project("k", probe["CONFIG"], ("t3code", "made-up-chief-thread"))
f.claim(repo, "claude", "made-up-claude-foreman", 1)
f.run(repo, "t3code", "made-up-t3code-foreman", "foreman", "set", "s-typed", "--epoch", "2")
f.run(repo, "t3code", "made-up-t3code-foreman", "foreman", "transcript", "made-up-claude-native", "--epoch", "2")
f.shown(repo)
print("\n".join(f.lines))
