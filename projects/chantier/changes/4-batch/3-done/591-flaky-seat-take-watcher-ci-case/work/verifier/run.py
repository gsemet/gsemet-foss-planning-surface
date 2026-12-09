"""Verifier's runner: run one command with this interpreter, keep its output without home paths.

Usage: python run.py <out file> <cwd> <PYTHONPATH or -> <label> <python args...>
"""

from __future__ import annotations

import getpass
import os
import re
import subprocess
import sys
import time
from pathlib import Path


def clean(text: str) -> str:
    home = Path.home()
    user = getpass.getuser()
    parts = [re.escape(p) for p in home.parts[1:]]
    sep = r"(?:\\\\|\\|/)+"
    pattern = r"(?:[A-Za-z]:|/[a-z])" + sep + sep.join(parts)
    text = re.sub(pattern, "<home>", text, flags=re.I)
    text = re.sub(re.escape(user), "<user>", text, flags=re.I)
    return re.sub(re.escape(home.name), "<user>", text, flags=re.I)


def main() -> int:
    out, cwd, pythonpath, label, *args = sys.argv[1:]
    env = dict(os.environ)  # nothing added: a command runs as the shell gives it
    if pythonpath != "-":
        env["PYTHONPATH"] = pythonpath
    started = time.monotonic()
    done = subprocess.run(
        [sys.executable, *args], cwd=cwd, env=env, capture_output=True,
        text=True, encoding="utf-8", errors="replace",
    )
    body = (
        f"# {label}\n"
        f"# command: python {' '.join(args)}\n"
        f"# cwd: {cwd}\n"
        f"# PYTHONPATH: {pythonpath}\n"
        f"# platform: {sys.platform}; {time.monotonic() - started:.0f} s\n\n"
        f"{done.stdout}{done.stderr}\nexit code: {done.returncode}\n"
    )
    target = Path(out)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(clean(body), encoding="utf-8", newline="\n")
    print(clean(body)[-3500:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
