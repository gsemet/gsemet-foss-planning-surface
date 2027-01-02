"""Race the real `write_atomic` of watch.py against readers of the entry. Changes nothing in the worktree.

python hammer.py <worktree> [seconds per mode]

Modes: `test` is the check of `wait_for_state` (stat, then read when the size matches), `stat` only
stats, `none` reads nothing (control), `retry` is `test` with PermissionError retried.
"""

from __future__ import annotations

import collections
import multiprocessing
import runpy
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
OLD, NEW = "# Title\n\nFirst.\n", "# Title\n\nSecond.\n"


def writer(watch: str, entry: str, stop, result) -> None:
    write_atomic = runpy.run_path(watch)["write_atomic"]
    done, errors = 0, collections.Counter()
    while not stop.is_set():
        try:
            write_atomic(Path(entry), NEW if done % 2 else OLD)
        except PermissionError as error:
            errors[f"winerror {error.winerror}"] += 1
        done += 1
    result.put((done, dict(errors)))


def main() -> None:
    watch = str(Path(sys.argv[1]) / "skills" / "review" / "scripts" / "watch.py")
    seconds = float(sys.argv[2]) if len(sys.argv) > 2 else 10
    for mode in ("none", "test", "stat", "retry"):
        with tempfile.TemporaryDirectory() as folder:
            entry = Path(folder) / "entry"
            entry.write_bytes(NEW.encode())
            stop, result = multiprocessing.Event(), multiprocessing.Queue()
            process = multiprocessing.Process(target=writer, args=(watch, str(entry), stop, result))
            process.start()
            time.sleep(1)
            expected, errors = NEW.encode(), collections.Counter()
            checks = 0
            end = time.monotonic() + seconds
            while time.monotonic() < end:
                if mode == "none":
                    time.sleep(0.1)
                    continue
                step = "stat"
                try:
                    size = entry.stat().st_size
                    if mode != "stat" and size == len(expected):
                        step = "read_bytes"
                        entry.read_bytes()
                except (PermissionError, FileNotFoundError) as error:
                    kind = f"{type(error).__name__} at {step}"
                    errors[f"retried {kind}" if mode == "retry" else kind] += 1
                checks += 1
            stop.set()
            writes, write_errors = result.get()
            process.join()
            print(f"{mode:5}: {checks} reader checks, reader errors {dict(errors)}; "
                  f"{writes} writes, writer PermissionError {write_errors}")


if __name__ == "__main__":
    main()
