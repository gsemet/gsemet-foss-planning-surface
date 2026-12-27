"""Helpers of the verifier probe."""

import difflib
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

V = Path(sys.argv[2]).resolve()
W = Path(sys.argv[1]).resolve()
EXE = str(W / ".venv/Scripts/okfreq.exe")
PY = str(W / ".venv/Scripts/python.exe")
TMP = V / "tmp"
ENV = dict(os.environ, TEMP=str(TMP), TMP=str(TMP), PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")


def clean(text):
    for form in (str(V), V.as_posix(), str(V).replace("\\", "\\\\")):
        text = text.replace(form, "<scratch>")
    for form in (str(W), W.as_posix()):
        text = text.replace(form, "<worktree>")
    for form in (str(Path.home()), Path.home().as_posix()):
        text = text.replace(form, "<home>")
    return text


def say(text=""):
    print(clean(str(text)))


def run(cwd, *args, show=True, exe=EXE):
    done = subprocess.run([exe, *args], cwd=cwd, env=ENV, capture_output=True)
    out = done.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    err = done.stderr.decode("utf-8", "replace").replace("\r\n", "\n")
    if show:
        say(f"$ okfreq {' '.join(args)}   -> exit {done.returncode}")
        if out:
            say(out.rstrip("\n"))
        if err:
            say("[stderr] " + err.rstrip("\n").replace("\n", "\n[stderr] "))
    return done.returncode, out, err


def snap(project):
    return {
        p.relative_to(project).as_posix(): (p.read_bytes() if p.is_file() else None)
        for p in sorted(project.rglob("*"))
        if ".git" not in p.relative_to(project).parts
    }


def changed(before, after):
    return sorted(n for n in {*before, *after} if before.get(n, b"-absent-") != after.get(n, b"-absent-"))


def leftovers():
    return sorted(p.name for p in TMP.glob("okfreq-move-*"))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def sub(path, old, new, count=1):
    data = path.read_bytes()
    assert old.encode() in data, (path.name, old)
    path.write_bytes(data.replace(old.encode(), new.encode(), count))


CORE, EXPORT = "SwRS-DEMO-CORE", "SwRS-DEMO-EXPORT"
STRS = "StRS-DEMO-CORE-001"
CONFIG_SCOPES = """scopes:
  core: # the first scope
    folder: core
    id_token: DEMO-CORE
    owner_email: alice@example.org
    source_dirs: [src]
    test_dirs: [tests]
  export:
    folder: export
    id_token: DEMO-EXPORT
    owner_email: bob@example.org
    source_dirs: [src]
    test_dirs: [tests]
"""


def build(project):
    req = project / "requirements"
    cfg = req / "config.yml"
    text = cfg.read_text(encoding="utf-8")
    text = text[: text.index("scopes:\n")] + CONFIG_SCOPES
    text = text.replace("approval_lock: false", "approval_lock: true")
    text = text.replace("retired_ids: []", "# Retired IDs are never reused.\nretired_ids: []")
    write(cfg, text)

    def new(tier, title, scope, *extra):
        args = ["new", tier, title, "--description", f"The tool SHALL {title.lower()}.",
                "--project", "DEMO", "--scope", scope, "--path", "requirements", *extra]
        code, out, err = run(project, *args, show=False)
        assert code == 0, (out, err)

    new("strs", "Export data", "core", "--user-need", "Rows leave the tool.")
    new("swrs", "Export rows", "core", "--derives-from", STRS)
    new("swrs", "Count rows", "core", "--derives-from", STRS)
    new("swrs", "Old way", "core", "--derives-from", STRS)
    new("swrs", "Send rows", "export", "--derives-from", STRS)
    files = {p.stem: p for p in (req / "tiers").rglob("*.md") if p.stem.startswith(("SwRS", "StRS"))}
    approval = "req_lifecycle: approved\napproved_by: alice@example.org\napproved_at: '2026-01-02T09:00:00+01:00'"
    for name in (f"{CORE}-001", f"{CORE}-002"):
        sub(files[name], "req_lifecycle: draft", approval)
        sub(files[name], "status: draft", "status: stable")
    one, two, three = files[f"{CORE}-001"], files[f"{CORE}-002"], files[f"{CORE}-003"]
    sub(one, "req_lifecycle: approved", "x-team: blue # the team\nreq_lifecycle: approved")
    one.write_bytes(one.read_bytes() + (
        f"\nSee [me]({CORE}-001.md), [count]({CORE}-002.md) and `{CORE}-001#S2`.\n"
        f"Longer {CORE}-0010, web https://example.org/{CORE}-001.\n"
    ).encode())
    two.write_bytes(two.read_bytes() + (
        f"\nIt counts the rows of {CORE}-001, see [it](/swrs/core/{CORE}-001.md).\n"
    ).encode())
    sub(three, "req_lifecycle: draft", f"superseded_by: {CORE}-002.md\nreq_lifecycle: superseded")
    sub(three, "status: draft", "status: stable")
    write(project / "src/export.py",
          f'"""Docstring naming {CORE}-001."""\r\n# @implements_req {CORE}-001\r\ndef export():\r\n    pass\r\n')
    write(project / "tests/test_export.py",
          f"# @tests_req {CORE}-001\n# @tests_req {CORE}-001#S1\n# @tests_req {CORE}-001#S1\n"
          f"# @accepts_req {CORE}-001#S2\n# @tests_req {CORE}-002, {CORE}-001\n")
    write(project / "docs/export.md", f"# Export\n\nSee {CORE}-001.\n")
    write(project / "tool.sh", f"echo {CORE}-001\n")
    write(project / ".gitignore", "ignored/\n")
    write(project / "ignored/note.md", f"{CORE}-001\n")
    log = req / "tiers/log.md"
    log.write_bytes(log.read_bytes() + f"\n## 2026-01-01\n\n- Added [{CORE}-001](swrs/core/{CORE}-001.md).\n".encode())
    for args in (["update-coverage", "requirements"], ["lint", "requirements"]):
        code, out, err = run(project, *args, show=False)
        assert code == 0, (args, out, err)


def commit(project):
    for args in (["add", "-A"], ["-c", "user.name=v", "-c", "user.email=v@example.org", "commit", "-qm", "x"]):
        subprocess.run(["git", "-C", str(project), "-c", "core.autocrlf=false", *args], check=True, capture_output=True)

