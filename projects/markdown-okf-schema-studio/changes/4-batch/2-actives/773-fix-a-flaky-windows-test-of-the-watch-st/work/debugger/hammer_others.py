"""The other polls of the test file, and the fix direction. Changes nothing in the worktree.

python hammer_others.py <worktree> [seconds per mode]

`scandir`: the entry's size taken from the directory listing, which opens no handle on the entry,
while `write_atomic` replaces it. `exists/unlink`: `Path.exists()` on the entry while it is written
then unlinked (the deleted-file test).
"""

from __future__ import annotations

import collections
import multiprocessing
import os
import runpy
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True


def writer(watch: str, entry: str, unlink: bool, stop, result) -> None:
    write_atomic = runpy.run_path(watch)["write_atomic"]
    done, errors = 0, collections.Counter()
    while not stop.is_set():
        step = "replace"
        try:
            write_atomic(Path(entry), "# Title\n\n" + ("Second.\n" if done % 2 else "First.\n"))
            if unlink:
                step = "unlink"
                Path(entry).unlink(missing_ok=True)
        except PermissionError as error:
            errors[f"{step} winerror {error.winerror}"] += 1
        done += 1
    result.put((done, dict(errors)))


def main() -> None:
    watch = str(Path(sys.argv[1]) / "skills" / "review" / "scripts" / "watch.py")
    seconds = float(sys.argv[2]) if len(sys.argv) > 2 else 10
    for mode in ("scandir", "exists/unlink"):
        with tempfile.TemporaryDirectory() as folder:
            entry = Path(folder) / "entry"
            stop, result = multiprocessing.Event(), multiprocessing.Queue()
            process = multiprocessing.Process(
                target=writer, args=(watch, str(entry), mode == "exists/unlink", stop, result))
            process.start()
            time.sleep(1)
            errors, checks, seen = collections.Counter(), 0, 0
            end = time.monotonic() + seconds
            while time.monotonic() < end:
                try:
                    if mode == "scandir":
                        with os.scandir(folder) as items:
                            seen += any(item.name == "entry" and item.stat().st_size for item in items)
                    else:
                        seen += entry.exists()
                except OSError as error:
                    errors[type(error).__name__] += 1
                checks += 1
            stop.set()
            writes, write_errors = result.get()
            process.join()
            print(f"{mode}: {checks} reader checks ({seen} saw the entry), reader errors {dict(errors)}; "
                  f"{writes} writes, writer PermissionError {write_errors}")


if __name__ == "__main__":
    main()
