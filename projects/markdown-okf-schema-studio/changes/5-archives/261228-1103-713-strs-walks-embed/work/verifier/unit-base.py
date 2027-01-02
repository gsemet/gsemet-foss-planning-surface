"""unit-base.py <CR worktree>: run hostHandBack.test.js against the head, then against the base textControls.ts.

The harness bundles the page from `src/`, so the sources, scripts and compiled tests are copied under the
worktree's ignored `out/verifier-u`, and only that copy of textControls.ts is replaced.
"""
import shutil
import subprocess
import sys
from pathlib import Path

cr = Path(sys.argv[1]).resolve()
scratch = cr / "out" / "verifier-u"
if scratch.exists():
    shutil.rmtree(scratch)
for part in ("out/src", "out/test", "src", "scripts"):
    shutil.copytree(cr / part, scratch / part)

target = scratch / "src" / "page" / "features" / "textControls.ts"


def run(label):
    done = subprocess.run(
        ["node", "--test", "--test-reporter=spec", str(scratch / "out" / "test" / "page" / "hostHandBack.test.js")],
        cwd=scratch, capture_output=True, text=True, encoding="utf-8",
    )
    wanted = ("✔", "✖", "ℹ tests", "ℹ pass", "ℹ fail", "AssertionError", "Error:", "actual:", "expected:", "message:")
    print(f"== {label}: exit {done.returncode}")
    for line in (done.stdout + done.stderr).splitlines():
        if any(mark in line for mark in wanted):
            print(line.replace(str(Path.home()), "<home>").replace(Path.home().as_posix(), "<home>"))


run("head")
old = subprocess.run(["git", "-C", str(cr), "show", "f341e193:src/page/features/textControls.ts"],
                     capture_output=True, check=True).stdout
target.write_bytes(old)
run("base textControls.ts (f341e193)")
shutil.rmtree(scratch)
