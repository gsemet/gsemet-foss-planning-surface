"""A real Ctrl-C during the commit of `commit-release`, in a throwaway clone.

ctrlc.py <root of the clones> <source repository>. The parent starts itself again in a new hidden console; that
child runs commit-release with a pre-commit hook that announces itself and waits, then sends
CTRL_C_EVENT to its own console, so no process outside it gets the signal.
"""

import ctypes
import signal
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
assert ROOT.name == "cr663v", "throwaway clones only"
CLONE = ROOT / "c-ctrlc"
REPORT = ROOT / "ctrlc.log"


def sh(*args: str) -> str:
    return subprocess.run(
        args, cwd=CLONE, capture_output=True, text=True, encoding="utf-8", check=True
    ).stdout


def inside() -> None:
    kernel32 = ctypes.windll.kernel32
    kernel32.SetConsoleCtrlHandler(None, False)  # children must not inherit an ignored Ctrl-C
    signal.signal(signal.SIGINT, lambda *_: None)
    with subprocess.Popen(
        ["uv", "run", "--script", "scripts/version.py", "commit-release", "patch"],
        cwd=CLONE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    ) as proc:
        assert proc.stdout is not None
        seen = b""
        while b"HOOK" not in seen and (chunk := proc.stdout.read1(4096)):
            seen += chunk
        sent = kernel32.GenerateConsoleCtrlEvent(0, 0)
        seen += proc.stdout.read()
        code = proc.wait()
    REPORT.write_bytes(f"ctrl-c sent: {bool(sent)}; exit {code}\n".encode() + seen)


if "--inside" in sys.argv:
    inside()
    sys.exit()

source = sys.argv[2]  # the clone to copy from
subprocess.run(["git", "clone", "-q", source, str(CLONE)], check=True)
sh("git", "checkout", "-q", "--detach", "3def9938df92bdface70313a28638448dc4781f2")
subprocess.run(
    [sys.executable, str(Path(__file__).with_name("prep.py")), str(CLONE), "0.19.1", "valid"],
    check=True,
)
(CLONE / ".git" / "hooks" / "pre-commit").write_bytes(
    b"#!/bin/sh\necho HOOK >&2\nsleep 20\nexit 0\n"
)
files = [p for p in sh("git", "ls-files").splitlines()]
before = {f: (CLONE / f).read_bytes() for f in files if (CLONE / f).is_file()}
head = sh("git", "rev-parse", "HEAD")
hidden = subprocess.STARTUPINFO()
hidden.dwFlags |= subprocess.STARTF_USESHOWWINDOW
hidden.wShowWindow = 0
subprocess.run(
    [sys.executable, __file__, str(ROOT), "--inside"],
    creationflags=subprocess.CREATE_NEW_CONSOLE,
    startupinfo=hidden,
    timeout=300,
    check=False,
)
print(REPORT.read_text(encoding="utf-8", errors="replace"))
changed = [f for f, data in before.items() if (CLONE / f).read_bytes() != data]
print("tracked files whose bytes changed:", changed)
print("no commit:", sh("git", "rev-parse", "HEAD") == head)
print("version:", sh("uv", "run", "--script", "scripts/version.py", "show").strip())
print("next:", sh("uv", "run", "--script", "scripts/version.py", "next").strip())
