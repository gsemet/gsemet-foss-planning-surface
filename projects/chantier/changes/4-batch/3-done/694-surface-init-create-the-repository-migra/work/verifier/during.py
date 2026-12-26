"""Two sentences of the PR's description: a write in the old folder while the move runs is kept and
named, and a git repository inside a CR folder is moved and said to block the sync. The write is made
from an audit hook, after the first copied file."""

import subprocess
import sys

from fixtures import make
from h import ROOT, clean, env, git, tree, write

s = ROOT / "s"
make("y", crs=("Alpha",))
changes, target = ROOT / "y" / ".agents" / "changes", s / "projects" / "y" / "changes"
git("init", "-q", changes / "1-inbox" / "alpha" / "work" / "nested", cwd=ROOT, quiet=True)
request = changes / "1-inbox" / "alpha" / "intake" / "request.md"
hook = ROOT / "during.py.hook"
hook.write_text(
    f"""import runpy, sys
done = []


def late(event, args):
    if event == "shutil.copystat" and str(args[0]).endswith("request.md") and not done:
        done.append(1)
        with open({str(request)!r}, "ab") as f:
            f.write(b"written during the move\\n")
        with open({str(changes / "1-inbox" / "alpha" / "late.md")!r}, "wb") as f:
            f.write(b"new during the move\\n")


sys.addaudithook(late)
sys.argv = ["chantier", *sys.argv[1:]]
runpy.run_module("chantier", run_name="__main__")
""",
    encoding="utf-8",
)
r = subprocess.run(
    [sys.executable, str(hook), "--project", str(s / "projects" / "y"), "migrate", "--yes"],
    cwd=s,
    env=env(),
    capture_output=True,
    text=True,
    encoding="utf-8",
    timeout=300,
)
print(clean(f"{r.stdout}{r.stderr}-> exit {r.returncode}"))
print("left in the source:", sorted(p for p, v in tree(changes).items() if v != "dir"))
print("the changed file keeps the late line:", request.read_bytes().endswith(b"during the move\n"))
print("nested repository moved:", (target / "1-inbox" / "alpha" / "work" / "nested" / ".git").is_dir())
