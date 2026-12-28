"""Run ``okfkb`` with standard output on a real (hidden) Windows console.

console_check.py SRC WORK: for a name with a lone surrogate, prints the exit code and the
last line of standard error. The paths of SRC are never printed.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
LAUNCHER = str(HERE.parent / "run_cli.py")
NAME = "bad\udc80.md"


def child(src: str, work: Path) -> None:
    lines = []
    for args in (["validate", "."], ["update", ".", "--check"]):
        root = work / "bundle"
        shutil.rmtree(root, ignore_errors=True)
        root.mkdir(parents=True)
        (root / NAME).write_bytes(b"# A\n")
        console = os.open("CONOUT$", os.O_RDWR | os.O_BINARY)
        tty = os.isatty(console)
        result = subprocess.run(
            [sys.executable, "-I", "-B", LAUNCHER, src, "okfkb", *args],
            cwd=root, stdout=console, stderr=subprocess.PIPE, check=False,
        )
        os.close(console)
        error = result.stderr.decode("utf-8", "backslashreplace").strip().splitlines()
        traceback = any(line.startswith("Traceback") for line in error)
        last = error[-1][:110] if traceback else "-"
        lines.append(
            f"okfkb {' '.join(args)}: stdout console={tty} exit={result.returncode} "
            f"traceback={traceback} last={last}"
        )
    shutil.rmtree(work / "bundle", ignore_errors=True)
    text = "\n".join(lines).encode("ascii", "backslashreplace").decode()
    (work / "result.txt").write_text(text + "\n", encoding="ascii")


if __name__ == "__main__":
    if sys.argv[1] == "--child":
        child(sys.argv[2], Path(sys.argv[3]))
    else:
        src, work = str(Path(sys.argv[1]).resolve()), Path(sys.argv[2]).resolve()
        work.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [sys.executable, "-B", str(HERE), "--child", src, str(work)],
            creationflags=subprocess.CREATE_NO_WINDOW, check=True, timeout=90,
        )
        print((work / "result.txt").read_text(encoding="ascii"), end="")
