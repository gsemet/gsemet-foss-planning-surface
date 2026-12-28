"""C14: the targeted tests and the two okfreq checks, in the detached worktree at the head."""

import os
import subprocess

from lib import BIN, V, Log, clean

log = Log("C14-targeted.txt")
W = V / "w"
env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8", NO_COLOR="1")
env.pop("VIRTUAL_ENV", None)


def run(label, *args):
    done = subprocess.run(
        args, cwd=W, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        encoding="utf-8", errors="replace", timeout=580,
    )
    out = clean(done.stdout, W).rstrip()
    log(f"$ {label}\n{out}\nexit {done.returncode}\n")
    log.check(done.returncode == 0, f"{label}: exit 0")


tests = ["tests/test_public_specs.py", *sorted(f"tests/{p.name}" for p in (W / "tests").glob("test_okf03_*.py"))]
run(
    "python -m pytest tests/test_public_specs.py tests/test_okf03_*.py -q -n auto --no-cov",
    str(BIN["head"] / "python.exe"), "-m", "pytest", *tests, "-q", "-n", "auto", "--no-cov",
)
okfreq = str(BIN["head"] / "okfreq.exe")
run(
    "okfreq lint requirements --check --check-links --project-root .",
    okfreq, "lint", "requirements", "--check", "--check-links", "--project-root", ".",
)
run("okfreq update-coverage requirements --check", okfreq, "update-coverage", "requirements", "--check")
log.close()
print((log.path).read_text(encoding="utf-8"))
