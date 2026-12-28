"""Run the PR's new tests, and only them, on a copy of the base's code under scratch/.

Usage: python onbase.py <worktree> <scratch copy>. The copy is removed by the caller.
"""

import io
import subprocess
import sys
import tarfile
from pathlib import Path

worktree, copy = sys.argv[1], Path(sys.argv[2])
HEAD = "6dc4df23"
BASE = sys.argv[3] if len(sys.argv) > 3 else "72474399"  # HEAD as a control
CLI = "skills/chantier/scripts/cli"


def git(*args):
    return subprocess.run(["git", "-C", worktree, *args], capture_output=True, check=True).stdout


copy.mkdir(parents=True)
subprocess.run(["git", "init", "-q", str(copy)], check=True)  # its own repository
with tarfile.open(fileobj=io.BytesIO(git("archive", BASE, "skills", "pyproject.toml", "uv.lock", "agents", "com.github.copilot", "hooks", ".claude-plugin", "scripts"))) as t:
    t.extractall(copy, filter="data")
for name in ("test_board_config_surface.py", "test_web_config.py", "web_config.mjs"):
    (copy / CLI / "tests" / name).write_bytes(git("show", f"{HEAD}:{CLI}/tests/{name}"))
new = [
    "the_machines_are_saved_whole",
    "a_refused_list",
    "a_list_wrong_in_the_file",
    "a_write_of_another_key",
    "the_comment_heading",
    "not_utf8",
    "environments_described",
    "another_writers_machines",
    "what_is_done_to_the_machines",
]
runner = copy / "run.py"
runner.write_text(
    "import sys, pytest\n"
    "sys.dont_write_bytecode = True\n"
    f"sys.path.insert(0, {str(copy / CLI / 'src')!r})\n"
    "import chantier\n"
    "print('chantier from', 'the base copy' if 'scratch' in chantier.__file__ else chantier.__file__)\n"
    "sys.exit(pytest.main(sys.argv[1:]))\n",
    encoding="utf-8",
)
done = subprocess.run(
    [
        sys.executable,
        "-B",
        str(runner),
        str(copy / CLI / "tests" / "test_board_config_surface.py"),
        str(copy / CLI / "tests" / "test_web_config.py"),
        "-k",
        " or ".join(new),
        "-q",
        "--tb=line" if len(sys.argv) > 3 else "--tb=no",
        "-rfEp",
        "-p",
        "no:cacheprovider",
        "-p",
        "no:randomly",
        "--rootdir",
        str(copy),
        "-c",
        str(copy / "pyproject.toml"),
    ],
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="replace",
    cwd=copy,
)
keep = ("chantier from", "PASSED", "FAILED", "ERROR", "passed", "failed", "Error", "assert")
for line in (done.stdout + done.stderr).splitlines():
    if any(word in line for word in keep):
        print(line[:200])
print("exit", done.returncode)
