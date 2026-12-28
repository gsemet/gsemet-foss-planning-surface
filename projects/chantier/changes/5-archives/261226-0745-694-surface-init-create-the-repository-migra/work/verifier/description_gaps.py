"""Two sentences of the PR's description with no recorded run: `migrate` refuses when `.agents` is a
link, and a process killed while it deletes the old folder leaves a second run refusing, with
nothing lost. The kill is an audit hook that ends the process at the second request's removal."""

import contextlib
import io
import json
import os
import shutil
import stat
import subprocess
import sys

from fixtures import make, refused, surface
from h import EVIDENCE, ROOT, clean, env, sh, tree, write

from chantier.core import clock


def writable(function: object, path: str, _: object) -> None:
    os.chmod(path, stat.S_IWRITE)
    function(path)  # type: ignore[operator]


def main() -> None:
    s = ROOT / "s"
    surface("s")

    state = s / ".git" / "chantier" / "board.json"
    state.parent.mkdir(parents=True, exist_ok=True)
    entry = {"pid": os.getpid(), "started": clock.now(), "state": "synced"}
    state.write_text(json.dumps({"plansync": entry}), encoding="utf-8")
    print("planning sync: a prepared entry of this live process")

    make("z", crs=("Alpha",))
    agents = ROOT / "z" / ".agents"
    agents.rename(ROOT / "z-agents")
    sh("cmd", "/c", "mklink", "/J", agents, ROOT / "z-agents", cwd=ROOT, quiet=True)
    refused(".agents itself is a link", "z")

    make("k", crs=("Alpha", "Beta"))
    changes, target = ROOT / "k" / ".agents" / "changes", s / "projects" / "k" / "changes"
    before = {p: v for p, v in tree(changes).items() if p.endswith("request.md")}
    hook = ROOT / "kill.py.hook"
    hook.write_text(
        """import os, runpy, sys
seen = []


def kill(event, args):
    if event == "os.remove" and str(args[0]).endswith("request.md"):
        seen.append(1)
        if len(seen) == 2:
            os._exit(9)


sys.addaudithook(kill)
sys.argv = ["chantier", *sys.argv[1:]]
runpy.run_module("chantier", run_name="__main__")
""",
        encoding="utf-8",
    )
    r = subprocess.run(
        [sys.executable, str(hook), "--project", str(s / "projects" / "k"), "migrate", "--yes"],
        cwd=s,
        env=env(),
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=300,
    )
    print("### killed while deleting the old folder")
    print(clean(f"{r.stdout}{r.stderr}-> exit {r.returncode}"))
    left = {p: v for p, v in tree(changes).items() if p.endswith("request.md")}
    held = tree(target)
    print(f"requests before: {len(before)}, left in the source: {len(left)}")
    print("every request is whole in the target:", all(held.get(p) == v for p, v in before.items()))
    refused("the second run", "k")


ROOT.mkdir(parents=True)
write(
    ROOT,
    {
        "gitconfig": "[user]\n\tname = t\n\temail = t@example.com\n[init]\n\tdefaultBranch = main\n",
        "cfg/.keep": "",
    },
)
said = io.StringIO()
try:
    with contextlib.redirect_stdout(said):
        main()
finally:
    text = clean(said.getvalue())
    (EVIDENCE / "description-gaps.txt").write_text(text, encoding="utf-8")
    print(text)
    shutil.rmtree(ROOT, onexc=writable)
