# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""`shots.py <checkout> <out>`: that checkout's `scripts/docs_screenshots.py` (views `panel` and
`batch-kanban`), on its demo, with the same made-up scratch files added to CR-145 of the copy."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

checkout, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
spec = importlib.util.spec_from_file_location("shots_script", checkout / "scripts/docs_screenshots.py")
assert spec and spec.loader
script = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(script)
real = script.make_surface

ADDED = ("notes.txt", "probe.py", "run-1.log")


def with_scratch(parent: Path) -> Path:
    surface = real(parent)
    cr = surface / "projects/shop-api/changes/4-batch/2-actives/145-delivery-dates"
    (cr / "work/scratch").mkdir(parents=True)
    for name in ADDED:
        (cr / "work/scratch" / name).write_text("made-up scratch file\n", encoding="utf-8")
    return surface


script.make_surface = with_scratch
sys.argv = [sys.argv[0], "--out", str(out), "--checkout", str(checkout)]
sys.argv += ["--views", "panel,batch-kanban"]
script.main()
