"""Run one of the real CLIs from a chosen source tree: run_cli.py SRC PROGRAM ARGS..."""

from __future__ import annotations

import sys
from pathlib import Path

src, program, *args = sys.argv[1:]
sys.path.insert(0, src)

import okf_schema  # noqa: E402

assert Path(okf_schema.__file__).resolve().is_relative_to(Path(src).resolve()), okf_schema.__file__

if program == "okfreq":
    from okf_schema.okfreq.cli import okfreq as main
elif program == "okfkb":
    from okf_schema.okfkb.cli import kb as main
else:
    from okf_schema.cli import cli as main

sys.argv = [program, *args]
main(prog_name=program)
