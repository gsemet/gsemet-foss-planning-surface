"""Replay the start of the scenario's `remote_board` case and print CR-101's recorded phase after
each step. Usage: probe.py <worktree> [<skills/chantier folder of the CLI to run>]"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

wt = Path(sys.argv[1])
sys.path.insert(0, str(wt / "scenario"))
sys.dont_write_bytecode = True
import run_scenario as s  # noqa: E402

if len(sys.argv) > 2:
    s.SKILL = Path(sys.argv[2])
s.ARGS = argparse.Namespace(forge="github", verbose=False, keep=False)

tmp = Path(tempfile.mkdtemp(prefix="cs-probe-"))
(tmp / "gitconfig").write_text("[user]\n\tname = scenario\n\temail = s@example.com\n", "utf-8")
os.environ["GIT_CONFIG_GLOBAL"] = str(tmp / "gitconfig")
w = s.World(tmp)
try:
    w.build()
    print("cli:", subprocess.run([sys.executable, "-c", "import chantier;print(chantier.__file__)"],
                                 env=w.env, cwd=w.work, capture_output=True, text=True).stdout.strip())
    items = [s.prepare_cr(w, t)[1] for t in ("Board working", "Board blocked")]
    w.start(*items, "--direct", "--slots", 2, *s.FROM_AGENTS_MD)
    w.env["CHANTIER_BATCH"] = w.name
    w.chantier("foreman", "set", "uuid-chief", "--epoch", 1)
    one = w.batch()["crs"][0]["id"]
    w.chantier("take", one, "--epoch", 1)
    w.chantier("agents", "set", one, "agent", "--epoch", 1)
    s.start_driver(w, one)

    def show(step):
        c = w.cr(one)
        print(f"after {step}: phase={c.get('phase')!r} detail={c.get('phase_detail')!r}")

    w.chantier("round", one, "--note", "edit")
    show("round")
    s.commit(w, one, "board1.py", "N = 1\n")
    w.chantier("gate", one, s.GATE)
    show("gate (as the scenario calls it: " + w.last_out[0][:40] + ")")
    s.ship(w, one, "feat: board1")
    show("ship")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
