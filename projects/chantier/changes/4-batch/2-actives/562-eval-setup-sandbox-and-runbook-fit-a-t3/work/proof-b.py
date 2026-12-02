"""Proof B of CR-562: the documented audit on a staged T3 Code batch, the venv's chantier.exe held open.

Run from the CR worktree:  uv run --no-sync --project <CR worktree> python <this file> <CR worktree> <scratch worktree>
It stages the dry run's clean T3 Code world (dry_run.Run.t3) in a temporary folder, removed at the end,
holds <CR worktree>/.venv/Scripts/chantier.exe open with no sharing in a child process (stopped by its PID),
runs the two documented commands, then (bonus) the old one-command form once in the scratch worktree.
"""
import subprocess
import sys
import tempfile
import textwrap
import time
from pathlib import Path

CR, SCRATCH = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(CR / "evals" / "kit"))
import dry_run  # noqa: E402

HOLDER = textwrap.dedent("""
    import ctypes, sys, time
    from ctypes import wintypes
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateFileW.restype = wintypes.HANDLE
    k.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
                              wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    h = k.CreateFileW(sys.argv[1], 0x80000000, 0, None, 3, 0, None)  # GENERIC_READ, share 0, OPEN_EXISTING
    if h in (None, wintypes.HANDLE(-1).value):
        print("hold failed", ctypes.get_last_error(), flush=True); sys.exit(1)
    print("held", sys.argv[1], flush=True)
    time.sleep(3600)
""")


def show(cmd, cwd):
    print(f"$ (cwd {cwd}) {subprocess.list2cmdline([str(c) for c in cmd])}", flush=True)
    t = time.time()
    p = subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    print(p.stdout.rstrip())
    print("[stderr]\n" + p.stderr.rstrip() if p.stderr.strip() else "[stderr empty]")
    print(f"exit={p.returncode} ({time.time() - t:.0f} s)\n", flush=True)
    return p


def hold(exe: Path):
    h = subprocess.Popen([sys.executable, "-c", HOLDER, str(exe)], stdout=subprocess.PIPE, text=True)
    line = h.stdout.readline().strip()
    print(f"holder PID {h.pid}: {line}")
    try:
        open(exe, "rb").close()
        print(f"open({exe.name}) from another process: succeeded (NOT held)")
    except OSError as e:
        print(f"open({exe.name}) from another process: {e}")
    return h


def release(h):
    h.terminate()
    h.wait(timeout=30)
    print(f"holder PID {h.pid} stopped, exit {h.returncode}\n", flush=True)


tmp = Path(tempfile.mkdtemp(prefix="cr562-proof-b-")).resolve()
run = dry_run.Run(tmp)
try:
    with dry_run.dry_environment(tmp):
        world, batch = run.t3()
        with dry_run.t3_host(world):
            print(f"staged workspace {world.ws}, batch {batch.data()['id']} host {batch.data()['host']}\n")
            h = hold(CR / ".venv" / "Scripts" / "chantier.exe")
            try:
                show(["uv", "sync", "--locked", "--check", "--project", CR], CR)
                show(["uv", "run", "--no-sync", "--project", CR, "python", "evals/kit/audit.py", world.ws, "--sandbox",
                      "--projects", world.projects], CR)
            finally:
                release(h)
            # bonus: the old form, on the base in the scratch worktree, its chantier.exe held; the scratch's
            # pyproject.toml touched first (no content change) so the venv is stale, as after run 6's code change
            (SCRATCH / "pyproject.toml").touch()
            h = hold(SCRATCH / ".venv" / "Scripts" / "chantier.exe")
            try:
                show(["uv", "run", "--locked", "--project", SCRATCH, "python", "evals/kit/audit.py", world.ws,
                      "--sandbox", "--projects", world.projects], SCRATCH)
            finally:
                release(h)
finally:
    if run.base_repo is not None:
        dry_run.sandbox.remove(run.holder)
    dry_run.sandbox.remove(tmp)
    print(f"removed {tmp}: {not tmp.exists()}")
