"""Run `just release` in a throwaway clone and compare the tree before and after.

flow.py <clone> <log> [--kill-in-test]

With --kill-in-test, the process tree this script started is killed, by its own PID, once the
test step has printed progress. It reads the output as it comes: no sleep, no poll.
"""

import hashlib
import subprocess
import sys
from pathlib import Path

clone, log = Path(sys.argv[1]), Path(sys.argv[2])
kill = "--kill-in-test" in sys.argv
assert "cr663v" in clone.as_posix(), "throwaway clones only"


def run(*args: str) -> str:
    return subprocess.run(
        args, cwd=clone, capture_output=True, text=True, encoding="utf-8", check=True
    ).stdout.strip()


def state() -> dict[str, str]:
    carriers = run("git", "ls-files").splitlines()
    wanted = [
        f
        for f in carriers
        if f.endswith(("plugin.json", "marketplace.json", "__init__.py", "pyproject.toml"))
        or f == "uv.lock"
    ]
    digest = hashlib.sha256(b"".join((clone / f).read_bytes() for f in wanted)).hexdigest()[:16]
    return {
        "status": run("git", "status", "--porcelain"),
        "version": run("uv", "run", "--script", "scripts/version.py", "show"),
        "head": run("git", "rev-parse", "--short", "HEAD"),
        "version-files": f"{len(wanted)} files sha256 {digest}",
    }


before = state()
print("BEFORE", before)
seen = b""
with subprocess.Popen(
    ["just", "release"], cwd=clone, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
) as proc:
    assert proc.stdout is not None
    killed = False
    while chunk := proc.stdout.read1(4096):
        seen += chunk
        if kill and not killed:
            _, found, progress = seen.partition(b"bringing up nodes")
            if found and progress.count(b".") >= 40:
                done = subprocess.run(
                    ["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                    capture_output=True,
                    check=False,
                )
                killed = True
                lines = done.stdout.decode("mbcs", "replace").strip().splitlines()
                print(f"KILLED own tree at PID {proc.pid}: {len(lines)} processes ended")
    code = proc.wait()
log.write_bytes(seen)
after = state()
print("EXIT", code, "killed" if kill and killed else "")
print("AFTER ", after)
print("status unchanged:", before["status"] == after["status"])
print("version unchanged:", before["version"] == after["version"])
print("version files unchanged:", before["version-files"] == after["version-files"])
print("--- output (first 12 and last 6 lines)")
text = seen.decode("utf-8", "replace").splitlines()
for line in text if len(text) <= 18 else [*text[:12], "...", *text[-6:]]:
    print(line[:220])
