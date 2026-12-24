"""CR-674 Verifier, evidence 4: the CR's changed tests on the base's code, and the walking tests on a
head copy whose dev file is gone. Only the CR's own tests run. Needs run_cells.py's scratch folder."""

from __future__ import annotations

import io
import os
import subprocess
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve()
CR = HERE.parents[2]
S = CR / "work" / "scratch" / "v"
W = Path.home() / "Projets" / "chantier.worktrees" / "batch-37-CR-674"
HEAD = "c034d631b551bf403a11d47415406e31061f6fe0"
BASE = "c1505b8f"
TESTS = "skills/chantier/scripts/cli/tests"
PAGES = f"{TESTS}/test_help_pages.py"
WALK = f"{TESTS}/test_help_topics.py::test_every_topic_resolves_on_every_host"


def export(rev: str, dest: Path, only: tuple[str, ...] = ()) -> None:
    cmd = ["git", "-C", str(W), "archive", "--format=tar", rev, *only]
    tar = subprocess.run(cmd, capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(tar)) as t:
        for m in t.getmembers():
            if m.isfile() and not m.name.startswith(("docs/demo/", ".agents/")):
                t.extract(m, dest, filter="data")


def pytest_in(root: Path, *targets: str) -> list[str]:
    env = {k: v for k, v in os.environ.items() if not k.startswith("CHANTIER_")}
    env.pop("VIRTUAL_ENV", None)
    env["PYTHONPATH"] = str(root / "skills/chantier/scripts/cli/src")
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    python = ["uv", "run", "--no-sync", "--project", str(W), "python"]
    where = subprocess.run(
        [*python, "-c", "import chantier; print(chantier.__file__)"],
        cwd=root, env=env, capture_output=True, text=True, check=True,
    ).stdout.strip()
    done = subprocess.run(
        [*python, "-m", "pytest", "-p", "no:cacheprovider", "-q", "-rf", "--tb=no",
         "-c", str(root / "pyproject.toml"), "--rootdir", str(root), *targets],
        cwd=root, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )  # fmt: skip
    keep = [
        line
        for line in done.stdout.splitlines()
        if line.startswith(("FAILED", "ERROR")) or " passed" in line or " failed" in line
    ]
    out = [f"chantier imported from: {where}", f"exit {done.returncode}", *keep]
    text = "\n".join(out)
    for path, mark in ((W, "<worktree>"), (root, "<copy>"), (Path.home(), "<home>")):
        for form in (str(path), path.as_posix()):
            text = text.replace(form, mark)
    return text.split("\n")


def main() -> None:
    base, gone = S / "b", S / "h"
    export(BASE, base)
    export(HEAD, base, (PAGES, f"{TESTS}/test_help_topics.py"))
    export(HEAD, gone)
    (gone / "skills/chantier/references/sync-checkout.md").unlink()
    report = [
        "# Verifier: evidence 4",
        "",
        f"## The head's help tests on the base's code ({BASE}): test_help_pages.py and the walking test",
        "",
        *pytest_in(base, PAGES, WALK),
        "",
        f"## The same targets on the head's code ({HEAD}), in the worktree",
        "",
        *pytest_in(W, PAGES, WALK),
        "",
        "## A head copy with the dev file sync-checkout.md removed: the tests that walk the readings",
        "",
        *pytest_in(
            gone,
            f"{PAGES}::test_every_topic_file_has_a_topic",
            f"{PAGES}::test_every_topic_holds_a_text_of_its_own",
            WALK,
        ),
        "",
    ]
    (CR / "evidence" / "verifier-tests.md").write_text("\n".join(report), "utf-8", newline="\n")
    print("\n".join(report))


main()
