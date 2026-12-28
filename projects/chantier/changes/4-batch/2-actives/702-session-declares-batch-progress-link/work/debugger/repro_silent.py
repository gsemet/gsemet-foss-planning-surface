"""Which end line a seatless watcher prints when its link is not answered, on a given source tree.

usage: python -B -I repro_silent.py <checkout> <empty scratch folder>
No server, no process of the Board, no sleep: the tests' `FakeBoard` stands for the server.
"""

import json
import os
import shutil
import stat
import subprocess
import sys
import timeit
from pathlib import Path

checkout, work = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
cli = checkout / "skills" / "chantier" / "scripts" / "cli"
sys.path[:0] = [str(cli / "src"), str(cli / "tests")]
for var in list(os.environ):
    if var.startswith(("CHANTIER_", "T3CODE_", "CLAUDE", "COPILOT", "AI_AGENT")):
        del os.environ[var]
os.environ["CHANTIER_SKILL_DIR"] = str(checkout / "skills" / "chantier")
os.environ["CHANTIER_PLUGIN_ROOT"] = str(checkout)

from watch_fakes import FakeBoard, serving  # noqa: E402

import chantier  # noqa: E402
from chantier.core.repo import Repo  # noqa: E402
from chantier.forge import autostart  # noqa: E402
from chantier.forge.watch import END  # noqa: E402
from chantier.forge.watch_seatless import SeatlessWatch  # noqa: E402

print("chantier from", Path(chantier.__file__).parent)
autostart.session_key = lambda: "s-griller"
repo_dir = work / "r"
repo_dir.mkdir(parents=True)
subprocess.run(["git", "init", "-q", str(repo_dir)], check=True)
os.chdir(repo_dir)
changes = repo_dir / ".agents" / "changes"
changes.mkdir(parents=True)
try:
    for case in ("no seat", "seat taken before the 20 s are over"):
        (changes / "seat.json").unlink(missing_ok=True)
        repo = Repo.find()
        board = FakeBoard(repo, starts=serving, transport=None)  # no `Linked` ever comes
        watch = SeatlessWatch(repo, 0, "0", board=board)
        watch.start()
        if case != "no seat":
            (changes / "seat.json").write_text(json.dumps({"session": "c", "transcript": "c"}))
        while (reason := watch.poll(board.clock())) != END and board.now < 60:
            board.sleep(1)
        print(f"[{case}] {reason} at {board.now:.0f} s: {watch.lines(reason)[-1][:120]}")
        watch.close()
    try:  # only on a tree with CR-702
        from chantier.board.key import public_key
        from chantier.board.projects import project_name
        from chantier.board.start_lines import progress_lines
    except ImportError:
        print("added call: not in this tree")
    else:
        repo = Repo.find()
        folder = repo.git_dir / "chantier"
        folder.mkdir(exist_ok=True)
        (folder / "board.json").write_text(json.dumps({"key": "k", "read_key": "r"}))

        def added():
            return progress_lines("127.0.0.1", 1, public_key(repo), project_name(repo))

        each = timeit.timeit(added, number=200) / 200
        print(f"added call off T3 Code: returns {added()}, {each * 1000:.2f} ms")
finally:
    os.chdir(work)

    def writable(func, path, _exc):
        os.chmod(path, stat.S_IWRITE)
        func(path)

    shutil.rmtree(repo_dir, onerror=writable)
