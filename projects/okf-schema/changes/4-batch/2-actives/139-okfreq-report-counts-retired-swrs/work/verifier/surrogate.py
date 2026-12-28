"""Both CLIs on a name with a lone surrogate, outputs redirected to files.

surrogate.py SRC WORK: prints every command that ends in a traceback, and for ``validate``
the exit code and the line that names the file.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

SRC, WORK = sys.argv[1], Path(sys.argv[2])
LAUNCHER = str(Path(__file__).resolve().parent / "run_cli.py")
NAME = "bad\udc80.md"
NOTE = (
    "---\ntype: Concept\ntitle: A\ndescription: About A.\ntimestamp: 2026-01-01T00:00:00Z\n"
    "---\n\n# A\n"
)
CONTENTS = {
    "broken_yaml": b"---\ntitle: [\n---\nbody\n",
    "not_utf8": b"---\ntitle: caf\xe9\n---\nbody\n",
    "no_frontmatter": b"plain\n",
    "valid": NOTE.encode(),
}
B = ["--path", "."]
PROGRAMS = {
    "okfkb": [["validate", "."], ["update", ".", "--check"], ["update", ".", "--diff"],
              ["update", "."], ["search", "A", "."], ["read", "."], ["query", "."],
              ["get", NAME, "."]],
    "okf-schema": [["validate", *B], ["lint", *B, "--check"], ["lint", *B, "--diff"], ["lint", *B],
                   ["list", *B], ["index", *B], ["stats", *B], ["validate-md", "--input", NAME],
                   ["show", *B, NAME], ["backlinks", *B, NAME], ["trust", *B, NAME],
                   ["kb", "validate", "."]],
}

env = {k: v for k, v in os.environ.items() if k not in {"PYTHONIOENCODING", "PYTHONUTF8"}}
count = 0
for kind, content in CONTENTS.items():
    for program, commands in PROGRAMS.items():
        for args in commands:
            root = WORK / "bundle"
            shutil.rmtree(root, ignore_errors=True)
            root.mkdir(parents=True)
            (root / NAME).write_bytes(content)
            out, err = WORK / "stdout.bin", WORK / "stderr.bin"
            with out.open("wb") as o, err.open("wb") as e:
                code = subprocess.run(
                    [sys.executable, "-I", "-B", LAUNCHER, SRC, program, *args],
                    cwd=root, env=env, stdout=o, stderr=e, check=False,
                ).returncode
            count += 1
            stdout, stderr = out.read_bytes(), err.read_bytes()
            label = " ".join(a for a in args if a != NAME)
            if b"Traceback" in stderr:
                last = stderr.decode("utf-8", "backslashreplace").strip().splitlines()[-1]
                print("TRACEBACK", kind, program, label, "->",
                      last[:120].encode("ascii", "backslashreplace").decode())
            elif args[0] in ("validate", "kb") or args[:2] == ["update", "."] and "--check" in args:
                named = [(s, line) for s, data in (("stdout", stdout), ("stderr", stderr))
                         for line in data.splitlines() if b"bad\\udc80" in line]
                shown = (named[0][0], named[0][1][-110:]) if named else "name not printed"
                print("ok", kind, program, label, "exit", code, shown)
print("runs", count)
shutil.rmtree(WORK / "bundle", ignore_errors=True)
