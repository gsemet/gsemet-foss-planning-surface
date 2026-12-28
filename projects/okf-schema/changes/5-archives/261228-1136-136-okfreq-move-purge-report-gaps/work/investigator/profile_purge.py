"""Time and profile okfreq purge on the bundle of tests._large(672).

Run: uv run --no-project --python 3.12 --with ... python profile_purge.py WORKTREE OUT MODE
MODE is ``time`` or ``profile``. OUT is an empty or absent folder.
"""

import cProfile
import importlib.metadata
import io
import os
import pstats
import shutil
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
worktree, out, mode = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
sys.path[:0] = [str(worktree / "src"), str(worktree)]
os.environ["GIT_CEILING_DIRECTORIES"] = str(out.resolve().parent)

_version = importlib.metadata.version
importlib.metadata.version = lambda name: "0" if name == "okf_schema" else _version(name)

from okf_schema.okfreq import purge as purge_module  # noqa: E402
from tests.test_okfreq_purge import _large  # noqa: E402

pristine = out / "pristine"
if not pristine.exists():
    start = time.perf_counter()
    _large(pristine, 672)
    print(f"generated in {time.perf_counter() - start:.1f} s")


def fresh() -> Path:
    target = out / "run"
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(pristine / "project", target / "project")
    return target / "project" / "requirements"


def preview(root: Path) -> None:
    purge_module.plan_purge(root)


def confirmed(root: Path) -> None:
    purge_module.apply_purge(purge_module.plan_purge(root))


for name, run in (("preview", preview), ("--yes", confirmed)):
    root = fresh()
    if mode == "time":
        start = time.perf_counter()
        run(root)
        print(f"{name}: {time.perf_counter() - start:.1f} s")
        continue
    profile = cProfile.Profile()
    profile.enable()
    run(root)
    profile.disable()
    for order, count in (("tottime", 15), ("cumulative", 30)):
        buffer = io.StringIO()
        pstats.Stats(profile, stream=buffer).sort_stats(order).print_stats(count)
        text = buffer.getvalue().replace(str(worktree), "<wt>").replace(str(Path.home()), "~")
        print(f"===== {name} by {order}")
        print(text)
