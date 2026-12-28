"""Shared helpers: run `okfreq` as a user, on the head (worktree) or on the base (extracted src)."""

import os
import shutil
import subprocess
from pathlib import Path

WT = Path.home() / "Projets" / "okf-schema.worktrees" / "batch-04-CR-135"
WORK = Path(__file__).resolve().parents[1]
SCRATCH = WORK / "scratch" / "v"
BASE_SRC = SCRATCH / "base" / "src"
VENV = WT / ".venv" / "Scripts"


def env(side, extra=None):
    e = dict(os.environ, PYTHONIOENCODING="utf-8", NO_COLOR="1", PYTHONDONTWRITEBYTECODE="1")
    e.pop("PYTHONPATH", None)
    if side == "base":
        e["PYTHONPATH"] = str(BASE_SRC)
    e.update(extra or {})
    return e


def run(side, args, cwd=None, extra=None, wrapper=None):
    """Run the okfreq command line; *wrapper* is an injection script run before it."""
    if wrapper:
        command = [str(VENV / "python.exe"), str(wrapper), *args]
    elif side == "base":
        code = "from okf_schema.okfreq.cli import okfreq; okfreq(prog_name='okfreq')"
        command = [str(VENV / "python.exe"), "-c", code, *args]
    else:
        command = [str(VENV / "okfreq.exe"), *args]
    return subprocess.run(
        command,
        cwd=cwd or SCRATCH,
        env=env(side, extra),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def clean(text):
    """Hide the home folder in what is recorded."""
    for form in (str(SCRATCH), SCRATCH.as_posix(), str(SCRATCH).replace("\\", "\\\\")):
        text = text.replace(form, "<v>")
    for form in (str(WT), WT.as_posix()):
        text = text.replace(form, "<worktree>")
    home = Path.home()
    for form in (str(home), home.as_posix(), str(home).replace("\\", "\\\\")):
        text = text.replace(form, "<home>")
    return text


def show(label, result, limit=12):
    print(f"[{label}] exit={result.returncode}")
    for name, stream in (("out", result.stdout), ("err", result.stderr)):
        lines = clean(stream).splitlines()
        if "Traceback (most recent call last):" in lines:
            print(f"   {name}: TRACEBACK ... {lines[-1]}")
            continue
        for line in lines[:limit]:
            print(f"   {name}: {line}")
        if len(lines) > limit:
            print(f"   {name}: ... ({len(lines) - limit} more lines)")


def fresh(name):
    folder = SCRATCH / name
    if folder.exists():
        shutil.rmtree(folder, onexc=lambda f, p, _: (os.chmod(p, 0o700), f(p)))
    folder.mkdir(parents=True)
    return folder


def git_init(project):
    subprocess.run(["git", "init", "-q", str(project)], check=True)


def tree(folder):
    return {
        p.relative_to(folder).as_posix(): p.read_bytes() if p.is_file() else None
        for p in folder.rglob("*")
        if ".git" not in p.relative_to(folder).parts
    }


def ok(result):
    assert result.returncode == 0, (result.args, result.stdout, result.stderr)
    return result


def project(name):
    """A project made with the command line: one StRS, two SwRS, scopes default and export."""
    folder = fresh(name)
    git_init(folder)
    ok(run("head", ["init", str(folder / "requirements")]))
    config = folder / "requirements" / "config.yml"
    text = config.read_text(encoding="utf-8")
    assert "\nscopes:\n" in text
    text = text.replace("\nscopes:\n", "\nscopes:\n  export: {source_dirs: [export], test_dirs: [export_tests]}\n")
    config.write_text(text, encoding="utf-8")
    common = ["--project", "demo", "--path", str(folder)]
    ok(run("head", ["new", "strs", "A user exports data", "--description", "The tool SHALL export data.",
                    "--user-need", "Users need exports.", *common]))
    for title in ("CSV output", "TSV output"):
        ok(run("head", ["new", "swrs", title, "--description", f"The tool SHALL write {title}.",
                        "--derives-from", "StRS-default-001", *common]))
    (folder / "src").mkdir()
    (folder / "src" / "export.py").write_text("# @implements_req SwRS-default-001\nX = 1\n", encoding="utf-8")
    return folder


def requirement_file(folder, identifier):
    (found,) = (folder / "requirements" / "tiers").rglob(f"{identifier}*.md")
    return found


def set_lifecycle(folder, identifier, value):
    import re

    path = requirement_file(folder, identifier)
    text = path.read_text(encoding="utf-8")
    new, count = re.subn(r"(?m)^lifecycle: \w+", f"lifecycle: {value}", text)
    assert count == 1
    path.write_text(new, encoding="utf-8")
