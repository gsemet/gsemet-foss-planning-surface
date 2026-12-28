"""C4: the launcher for real, plugin mode, cwd a throwaway non-chantier repository."""

import re
import shlex
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLAIN = HERE.parent / "scratch" / "v688" / "plain"
WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-688"
LAUNCHER = f"{WT}/skills/chantier/scripts/chantier.py"


def run(cmd):
    p = subprocess.run(cmd, cwd=PLAIN, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("$", subprocess.list2cmdline(cmd))
    if p.stdout.strip():
        print(p.stdout.rstrip())
    if p.stderr.strip():
        print("[stderr]", p.stderr.rstrip()[-1500:])
    print("exit", p.returncode)
    return p


printed = run(["uv", "run", "--script", LAUNCHER, "--print"]).stdout.strip()
run(["uv", "run", "--script", LAUNCHER, "--sync"])
line = [w.strip('"') for w in shlex.split(printed, posix=False)]
out = run([*line, "brief", "griller"]).stdout
paths = re.findall(r"(\S+griller[^\s`\"]*\.md)", out)
if paths:
    brief = Path(paths[-1])
    facts = [ln for ln in brief.read_text(encoding="utf-8").splitlines() if ln.startswith("cli:")]
    print("brief file:", brief.name, "under the throwaway .git:", str(PLAIN.name) in brief.as_posix())
    for f in facts:
        print(f)
        print("cli fact starts with the --print line:", f.startswith(f"cli: {printed} <command>"), "| exact:", f)
run(["uvx", "--from", WT, "python", "-I", "-c", "import chantier.launch as m; print(m.__file__)"])
