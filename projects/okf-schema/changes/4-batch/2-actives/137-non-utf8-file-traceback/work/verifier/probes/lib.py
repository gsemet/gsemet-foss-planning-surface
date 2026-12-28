"""Shared helpers of the verifier probes. Disposable bundles only, under this folder."""

import hashlib
import os
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
WT = Path(os.environ["CR_WORKTREE"])  # the CR worktree, at the head under test
BIN = WT / ".venv" / "Scripts"
BASE_SRC = HERE / "base" / "src"


def run(side, cwd, *argv):
    """Run an installed CLI. side: 'head' (worktree) or 'base' (a1b286d sources)."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    env.pop("PYTHONPATH", None)
    if side == "base":
        env["PYTHONPATH"] = str(BASE_SRC)
    p = subprocess.run(
        [str(BIN / f"{argv[0]}.exe"), *argv[1:]],
        cwd=cwd,
        env=env,
        capture_output=True,
        stdin=subprocess.DEVNULL,
    )
    out = p.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    err = p.stderr.decode("utf-8", "replace").replace("\r\n", "\n")
    return p.returncode, out, err


def tb(out, err):
    return "Traceback (most recent call last)" in out + err


def snap(root):
    return {
        p.relative_to(root).as_posix(): hashlib.sha1(p.read_bytes()).hexdigest()[:10]
        for p in sorted(Path(root).rglob("*"))
        if p.is_file()
    }


def changed(before, after):
    return sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))


def fresh(name, source):
    """Copy the folder *source* to a fresh probe folder *name* and return it."""
    dest = HERE / "b" / name
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(source, dest)
    return dest


def put(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
