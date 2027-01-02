"""What watch.py does on Windows when its state entry is busy. Changes nothing in the worktree.

python script_weaknesses.py <worktree>
"""

from __future__ import annotations

import contextlib
import io
import runpy
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
watch = str(Path(sys.argv[1]) / "skills" / "review" / "scripts" / "watch.py")

with tempfile.TemporaryDirectory() as folder:
    tmp = Path(folder)
    module = runpy.run_path(watch)

    # 1. Any open handle of a reader on the entry makes the replace fail.
    entry = tmp / "entry"
    entry.write_bytes(b"old\n")
    with open(entry, "rb"):
        try:
            module["write_atomic"](entry, "new\n")
            print("1. write_atomic with the entry open by a reader: succeeded")
        except PermissionError as error:
            print(f"1. write_atomic with the entry open by a reader: PermissionError winerror {error.winerror}")

    # 2. A PermissionError while reading the entry at start counts as "no state": the baseline is
    #    overwritten and a change saved between two waits is never reported.
    doc, state = tmp / "doc.md", tmp / "state"
    doc.write_bytes(b"Saved between two waits.\n")
    run = module["run"]
    entry = module["state_file"](state, doc)
    module["write_atomic"](entry, "Last report.\n")
    real = run.__globals__["read_text"]
    failed: list[Path] = []

    def read_text(path: Path) -> str:
        if path == entry and not failed:
            failed.append(path)
            raise PermissionError(13, "Permission denied")
        return real(path)

    run.__globals__["read_text"] = read_text
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = run(module["parse"]([str(doc), "--state-dir", str(state), "--delay", "0.1",
                                    "--interval", "0.05", "--timeout", "0.5"]))
    print(f"2. one busy read of the entry at start: exit {code}, stdout {out.getvalue().strip()!r}, "
          f"entry now {entry.read_bytes()!r}")
