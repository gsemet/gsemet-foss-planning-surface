"""At 5bfe42a: exit codes with a directory symbolic link leaving tiers/ (the PR's "used to work").

Run: uv run --no-project --python 3.12 python -I <this file>
"""

import os
import subprocess
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parent.parent
S = WORK / "scratch" / "verifier-base-probe"
WT = Path("<worktree>")  # set to the CR worktree to run again
ENV = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "VIRTUAL_ENV")}
ENV["PYTHONUTF8"] = "1"
UVX = ["uvx", "--quiet", "--python", "3.12", "--from", f"git+{WT.as_uri()}@5bfe42a1139e2614884ab79c1f08ed1ea72773e1", "okfreq"]


def cli(args, cwd):
    p = subprocess.run([*UVX, *args], cwd=str(cwd), env=ENV, capture_output=True, timeout=300)
    return p.returncode, (p.stdout + p.stderr).decode("utf-8", "replace")


NEW = ["--description", "The tool SHALL second.", "--project", "demo"]
R = "requirements"
CMDS = [
    ["index", R],
    ["search", "tool", R],
    ["trace", R],
    ["status", R],
    ["graph", R],
    ["update-coverage", R],
    ["generate-report", R],
    ["new", "strs", "Second", *NEW, "--path", R],
    ["new", "swrs", "Second", *NEW, "--derives-from", "StRS-default-001", "--path", R],
    ["archive", "SwRS-default-001", "--path", R, "--yes"],
    ["retire", "SwRS-default-002", "--path", R, "--yes"],
    ["supersede", "SwRS-default-001", "SwRS-default-002", "--path", R, "--yes"],
]

sys.stdout.reconfigure(encoding="utf-8")
S.mkdir(parents=True)
for number, argv in enumerate(CMDS):
    c = S / str(number)
    c.mkdir()
    assert subprocess.run(["git", "init", "-q", str(c)]).returncode == 0
    common = ["--project", "demo", "--path", R]
    for step in (
        ["init", R],
        ["new", "strs", "Export", "--description", "The tool SHALL export.", "--user-need", "Export.", *common],
        ["new", "swrs", "First", "--description", "The tool SHALL first.", "--derives-from", "StRS-default-001", "--lifecycle", "proposed", *common],
        ["new", "swrs", "Draft", "--description", "The tool SHALL draft.", "--derives-from", "StRS-default-001", *common],
        ["update-coverage", R],
        ["lint", R],
    ):
        rc, out = cli(step, c)
        assert rc == 0, out
    outside = c / "elsewhere"
    outside.mkdir()
    (outside / "notes.md").write_text("# Notes\n", encoding="utf-8")
    link = c / R / "tiers/swrs/ext"
    os.symlink(outside, link, target_is_directory=True)
    rc, out = cli(argv, c)
    name = " ".join(argv[:2]) if argv[0] == "new" else argv[0]
    print(f"5bfe42a symlink [{name}] exit={rc} refusal={'outside the bundle' in out}", flush=True)
