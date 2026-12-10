"""Hold a Windows byte-range lock on the scratch project's forge-journal.jsonl (a read of it then
fails with PermissionError), and run the given command while it is held.
Usage: locked_journal.py <journal> <command...>"""
import msvcrt, os, subprocess, sys
path, cmd = sys.argv[1], sys.argv[2:]
with open(path, "r+b") as f:
    size = max(os.path.getsize(path), 1)
    msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, size)
    try:
        open(path, encoding="utf-8").read()
        print("probe: the journal is still readable")
    except OSError as e:
        print(f"probe: reading the journal fails: {type(e).__name__}: {e.strerror}")
    sys.stdout.flush()
    code = subprocess.call(cmd)
    f.seek(0)
    msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, size)
sys.exit(code)
