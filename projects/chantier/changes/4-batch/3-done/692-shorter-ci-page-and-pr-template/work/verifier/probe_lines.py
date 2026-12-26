"""Verifier probe: the `template:` line for each layout and CR kind, in the scratch project.

Run with `uv run --directory <scratch project> --project <worktree> python probe_lines.py`.
Edits only the scratch project (template files, its batch record, restored at the end).
"""

import contextlib
import io
import json
import shutil
from pathlib import Path

from chantier.cli import main

ROOT = Path.cwd()
RECORD = ROOT / ".agents/changes/4-batch/batch.json"
GH = ".github/PULL_REQUEST_TEMPLATE"
GL = ".gitlab/merge_request_templates"


def run(*words: str) -> tuple[int, list[str], str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = main(list(words))
        except SystemExit as e:
            code = e.code
    return code, out.getvalue().splitlines(), err.getvalue()


def clear() -> None:
    for name in (".github", ".gitlab", "docs"):
        shutil.rmtree(ROOT / name, ignore_errors=True)
    for p in ROOT.iterdir():
        if p.name.casefold() == "pull_request_template.md":
            p.unlink()


def lines(out: list[str]) -> list[str]:
    at = ROOT.resolve().as_posix()
    return [x.replace(at, "<project>") for x in out if x.startswith(("template:", "elsewhere:"))]


def show(label: str, files: tuple[str, ...]) -> None:
    clear()
    for name in files:
        (ROOT / name).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / name).write_text("## Summary\n", encoding="utf-8")
    code, out, err = run("handoff", "CR-101", "--batch", "batch-01")
    print(f"{label}: files={list(files)} exit={code} -> {lines(out)}")


print("=== C4: layouts (handoff)")
show("no template", ())
show("upper case", (f"{GH}.md",))
show("lower case", (".github/pull_request_template.md",))
show("mixed case", (".GitHub/Pull_Request_Template.MD",))
show("root", ("pull_request_template.md",))
show("docs", ("docs/pull_request_template.md",))
show(".github before root and docs", ("docs/pull_request_template.md", "pull_request_template.md", f"{GH}.md"))
show("root before docs", ("docs/pull_request_template.md", "pull_request_template.md"))
show("folder of one", (f"{GH}/change.md",))
show("folder of two", (f"{GH}/change.md", f"{GH}/fix.md"))
show("folder without markdown", (f"{GH}/change.txt",))
show("GitLab Default.md among several", (f"{GL}/Bug.md", f"{GL}/Default.md"))
show("GitLab several, no Default.md", (f"{GL}/Bug.md", f"{GL}/Feature.md"))
show("GitLab one", (f"{GL}/Bug.md",))
show("GitHub folder before GitLab", (f"{GH}/change.md", f"{GL}/Default.md"))

print("=== C5: CR kinds (handoff), no template file")
clear()
kept = RECORD.read_bytes()
try:
    for label, fields in (
        ("change", {}),
        ("fix", {"kind": "fix", "fix_for": "CR-100"}),
        ("pruning", {"kind": "pruning"}),
        ("release", {"kind": "release"}),
        ("study (no PR)", {"kind": "study"}),
        ("handed back with no PR", {"status": "ready", "no_pr": {}}),
    ):
        data = json.loads(kept)
        data["crs"][0].update(fields)
        RECORD.write_text(json.dumps(data), encoding="utf-8")
        code, out, err = run("handoff", "CR-101", "--batch", "batch-01")
        print(f"{label}: exit={code} -> {lines(out)} {err.strip()[:120]}")
finally:
    RECORD.write_bytes(kept)
