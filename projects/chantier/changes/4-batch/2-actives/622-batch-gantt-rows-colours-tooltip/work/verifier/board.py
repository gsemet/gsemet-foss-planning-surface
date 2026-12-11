"""A throwaway board over a copy of one checkout's demo, in the scratch folder (CR-622 verifier).

`with board(checkout, name) as (url, surface)`: the surface and the board of `scripts/docs_screenshots.py`
(clock fixed), plus `--stop-idle`; stopped by `server.stop`, the stop confirmed. The key is never printed.
"""

import contextlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

WORK = Path(__file__).resolve().parent.parent
SCRATCH = WORK / "scratch"
PR_TREE = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-35-CR-622")
sys.path.insert(0, str(PR_TREE / "scripts"))
import docs_screenshots as ds  # noqa: E402


@contextlib.contextmanager
def board(checkout: Path, name: str):
    ds.Cfg.root = checkout
    ds.Cfg.demo = checkout / "docs" / "demo"
    parent = SCRATCH / name
    shutil.rmtree(parent, onexc=_writable)
    parent.mkdir(parents=True)
    surface = ds.make_surface(parent)
    home = parent / "home"
    (home / "no-transcripts").mkdir(parents=True)
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    env |= {
        "HOME": str(home),
        "USERPROFILE": str(home),
        "CHANTIER_ROOT": str(surface),
        "CHANTIER_CLAUDE_PROJECTS": str(home / "no-transcripts"),
        "CHANTIER_CONFIG_HOME": str(home / "config"),
        "PYTHONUTF8": "1",
    }
    proc = subprocess.Popen(
        ["uv", "run", "--locked", "--project", str(checkout), "chantier", "serve",
         "--host", "127.0.0.1", "--port", "0", "--stop-idle", "--clock", ds.CLOCK],
        cwd=surface, env=env, stdout=subprocess.PIPE, text=True, encoding="utf-8",
    )  # fmt: skip
    url = None
    while line := proc.stdout.readline():
        if found := re.match(r"board on (\S+) over", line):
            url = found[1]
            break
    if url is None:
        raise SystemExit("the board did not print its address")
    parts = urlsplit(url)
    key = (parse_qs(parts.query).get("k") or parse_qs(parts.fragment).get("k"))[0]
    address = f"{parts.scheme}://{parts.netloc}"
    print(f"[board {name}] started on {address}, pid {proc.pid}")
    try:
        yield url, surface
    finally:
        request = urllib.request.Request(
            f"{address}/api/v1/call/server.stop",
            data=b"{}",
            method="POST",
            headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as answer:
                print(f"[board {name}] server.stop with <key>: {answer.status}")
        except urllib.error.HTTPError as error:
            print(f"[board {name}] server.stop refused: {error.code} {error.read()!r}")
        proc.wait(timeout=90)
        record = surface / ".git" / "chantier" / "server.json"
        entry = json.loads(record.read_text(encoding="utf-8")).get("server") if record.exists() else None
        silent = False
        try:
            urllib.request.urlopen(address, timeout=5)
        except urllib.error.HTTPError:
            pass
        except (urllib.error.URLError, OSError):
            silent = True
        print(f"[board {name}] exit {proc.returncode}; server entry: {entry}; address silent: {silent}")
        time.sleep(0.5)


def _writable(function, path, error):
    """git's object files are read-only on Windows; a missing folder is nothing to remove."""
    if isinstance(error, FileNotFoundError):
        return
    os.chmod(path, 0o700)
    function(path)
