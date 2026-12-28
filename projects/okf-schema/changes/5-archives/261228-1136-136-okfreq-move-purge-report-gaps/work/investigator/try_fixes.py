"""Time purge with the two candidate fixes patched in, and compare the results with the base.

Run like profile_purge.py, without MODE: WORKTREE OUT. OUT holds the bundle it generated.
The worktree is not changed.
"""

import importlib.metadata
import os
import shutil
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
worktree, out = Path(sys.argv[1]), Path(sys.argv[2])
sys.path[:0] = [str(worktree / "src"), str(worktree)]
os.environ["GIT_CEILING_DIRECTORIES"] = str(out.resolve().parent)

_version = importlib.metadata.version
importlib.metadata.version = lambda name: "0" if name == "okf_schema" else _version(name)

from okf_schema import file_links  # noqa: E402
from okf_schema.okfreq import move as move_module  # noqa: E402
from okf_schema.okfreq import purge as purge_module  # noqa: E402

inspect = move_module.inspect_file_links
load = move_module.load_requirements
scan = move_module.marker_scan


def shared_index() -> None:
    """One filename-stem index for the whole plan."""
    context = file_links._FileLinkContext()
    move_module.inspect_file_links = lambda *a, **k: inspect(*a, _context=context, **k)


def one_load_less() -> None:
    """_check reads the requirement IDs from the counts that marker_scan just returned."""
    seen: dict[str, object] = {}

    def recording(root):
        result = scan(root)
        seen.clear()
        seen.update(result["marker_counts"])
        return result

    move_module.marker_scan = recording
    move_module.load_requirements = lambda root: seen if seen else load(root)


def run(label: str, confirm: bool) -> tuple:
    target = out / "run"
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(out / "pristine" / "project", target / "project")
    start = time.perf_counter()
    plan = purge_module.plan_purge(target / "project" / "requirements")
    closing = purge_module.apply_purge(plan) if confirm else []
    print(f"{label} {'--yes' if confirm else 'preview'}: {time.perf_counter() - start:.1f} s")
    files = {
        path.relative_to(target).as_posix(): path.read_bytes()
        for path in sorted(target.rglob("*"))
        if path.is_file()
    }
    return [*plan.report, *closing], files


base = [run("base", False), run("base", True)]
shared_index()
index = [run("shared index", False), run("shared index", True)]
one_load_less()
both = [run("both", False), run("both", True)]
print("same report and files:", base == index == both)
