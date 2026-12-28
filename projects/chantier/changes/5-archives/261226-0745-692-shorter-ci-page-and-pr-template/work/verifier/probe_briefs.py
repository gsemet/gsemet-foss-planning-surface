"""Verifier probe: the lines in `round`, `handoff`, the Driver's brief and a Coder's brief,
then `elsewhere:` for a CR whose Driver runs on a described machine (second argument `env`)."""

import contextlib
import io
import re
import sys
from pathlib import Path

from chantier.cli import main
from chantier.core import environments
from chantier.core.repo import Repo

ROOT = Path.cwd()


def run(*words: str) -> tuple[int, list[str], str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = main(list(words))
        except SystemExit as e:
            code = e.code
    return code, out.getvalue().splitlines(), err.getvalue()


def clean(x: str) -> str:
    return x.replace(ROOT.resolve().as_posix(), "<project>")


def lines(text: list[str]) -> list[str]:
    return [clean(x) for x in text if x.startswith(("template:", "elsewhere:")) or "help remote-driver" in x]


def brief_file(out: list[str]) -> list[str]:
    for x in out:
        found = re.search(r"(\S+-(?:driver|coder)\.md)", x)
        if found:
            return Path(found[1]).read_text(encoding="utf-8").splitlines()
    return out


def show(label: str, *words: str, brief: bool = False) -> None:
    code, out, err = run(*words)
    text = brief_file(out) if brief and code == 0 else out
    said = "" if code == 0 else clean(err.strip())[:200]
    facts = "=== facts" in text
    print(f"{label}: exit={code} read={'brief file' if facts else 'command output'} -> {lines(text)} {said}")


B = ("--batch", "batch-01")
if sys.argv[1:] == ["env"]:
    paths = ("/m/demo", "/m/demo.worktrees", "uvx", "darwin", "0")
    environments.register(Repo.find(), environments.Environment("Mac", *paths))
    show("take --environment Mac", "take", "CR-101", "--epoch", "0", "--environment", "Mac", *B)
    show("handoff", "handoff", "CR-101", *B)
    show("brief cr-driver", "brief", "cr-driver", "CR-101", "--lease", "1", *B, brief=True)
    show("brief coder", "brief", "coder", "CR-101", *B, brief=True)
else:
    (ROOT / ".github").mkdir(exist_ok=True)
    (ROOT / ".github/PULL_REQUEST_TEMPLATE.md").write_text("## Summary\n", encoding="utf-8")
    show("round", "round", "CR-101", "--note", "one", "--lease", "1", *B)
    show("handoff", "handoff", "CR-101", *B)
    show("brief cr-driver", "brief", "cr-driver", "CR-101", "--lease", "1", *B, brief=True)
    show("brief coder", "brief", "coder", "CR-101", *B, brief=True)
