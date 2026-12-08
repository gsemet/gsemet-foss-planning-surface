"""CR-586's evidence: `changed_tests.py` against CR-580's `selected(..., "imports")`, on change sets
made in a scratch clone of the repository (reset and cleaned between two sets).

    python compare_selection.py <changed_tests.py> <02-analyse.py> <scratch clone>

Run from a folder that is not the clone. The clone must be clean at the head to compare.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path
from types import ModuleType

sys.dont_write_bytecode = True  # leave no cache beside the study's script


def load(name: str, path: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


MINE = load("changed_tests", sys.argv[1])
STUDY = load("analyse", sys.argv[2])
CLONE = Path(sys.argv[3]).resolve()
assert CLONE.name == "repo" and CLONE.parent.name == "scratch", CLONE  # it gets reset and cleaned
TESTS, SRC = MINE.TESTS, MINE.SRC


def git(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(CLONE), *args], check=True, capture_output=True, encoding="utf-8"
    ).stdout


def append(path: str) -> None:
    with (CLONE / path).open("a", encoding="utf-8", newline="\n") as handle:
        handle.write("\n# probe\n")


def new(path: str) -> None:
    (CLONE / path).write_text("# probe\n", encoding="utf-8")


CARD = "skills/chantier/references/coder.md"
MODULE = f"{SRC}/rails_idle.py"
RENAMED = f"{SRC}/rails_idle_renamed.py"
SETS: list[tuple[str, Callable[[], object], set[str]]] = [
    ("one source module (unstaged)", lambda: append(f"{SRC}/near_misses.py"),
     {f"{SRC}/near_misses.py"}),
    ("one tests helper", lambda: append(f"{TESTS}/batch_helpers.py"), {f"{TESTS}/batch_helpers.py"}),
    ("one card only", lambda: append(CARD), {CARD}),
    ("one source module, staged", lambda: (append(MODULE), git("add", MODULE)), {MODULE}),
    ("untracked card", lambda: new("skills/chantier/references/probe.md"),
     {"skills/chantier/references/probe.md"}),
    ("deleted module", lambda: git("rm", "-q", MODULE), {MODULE}),
    ("renamed module", lambda: git("mv", MODULE, RENAMED), {MODULE, RENAMED}),
]


def listed(root: Path, paths: set[str], study: bool) -> set[str]:
    if study:
        files = STUDY.test_files(root)
        return {name.split("/")[1] for name in STUDY.selected(files, sorted(paths), "imports")}
    return {Path(p).name for p in MINE.select(root, paths)[0]}


assert not git("status", "--porcelain"), "the clone is not clean"
print(f"head {git('rev-parse', 'HEAD').strip()}")
for title, make, expected in SETS:
    make()
    paths = MINE.changed_paths(CLONE, "HEAD")
    mine, study = listed(CLONE, paths, False), listed(CLONE, paths, True)
    print(f"\n== {title}")
    print(f"changed: {sorted(paths)} (as made: {paths == expected})")
    MINE.main(["HEAD", "--list"], root=CLONE)
    print(f"study: {len(study)} files; same list: {mine == study}")
    print(f"only changed_tests.py: {sorted(mine - study)}; only the study: {sorted(study - mine)}")
    sys.stdout.flush()
    git("reset", "-q", "--hard")
    git("clean", "-qfd")

committed = set(git("diff", "--name-only", "--no-renames", "HEAD~2", "HEAD").split())
print(f"\n== committed changes since HEAD~2: same files as git's diff: "
      f"{MINE.changed_paths(CLONE, 'HEAD~2') == committed} ({len(committed)} files)")
