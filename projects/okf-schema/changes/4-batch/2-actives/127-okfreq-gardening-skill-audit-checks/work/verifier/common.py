"""Helpers of the CR-127 probes: disposable projects driven by the real okfreq CLI."""

import hashlib
import os
import re
import shutil
import stat
import subprocess
from pathlib import Path

WORKTREE = Path("C:/Users/gaeta/Projets/okf-schema.worktrees/batch-03-CR-127")
HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent / "scratch"
OKFREQ = WORKTREE / ".venv/Scripts/okfreq.exe"
PYTHON = WORKTREE / ".venv/Scripts/python.exe"

ADVICE = (
    "Put the marker beside the code or the test that already does this; never add one only "
    "to silence this finding. If no marker can apply, ask the owner for an annotation_exemption "
    "with its exemption_reason."
)


def shown(text):
    """Hide the user's folders in printed output."""
    for form in (str(SCRATCH), SCRATCH.as_posix(), str(SCRATCH).replace("\\", "\\\\")):
        text = text.replace(form, "<scratch>")
    for form in (str(WORKTREE), WORKTREE.as_posix()):
        text = text.replace(form, "<worktree>")
    home = str(Path.home())
    for form in (home, home.replace("\\", "/"), home.replace("\\", "\\\\")):
        text = text.replace(form, "<home>")
    return text


def say(*parts):
    print(shown(" ".join(str(part) for part in parts)))


def run(args, *, quiet=False, base=None, cwd=None):
    """Run okfreq of the head, or of the extracted tree *base*."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    command = [str(OKFREQ)]
    if base is not None:
        env["PYTHONPATH"] = str(Path(base) / "src")
        command = [str(PYTHON), "-c", "from okf_schema.okfreq.cli import okfreq; okfreq(prog_name='okfreq')"]
    done = subprocess.run(
        command + [str(a) for a in args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        cwd=str(cwd or WORKTREE),
    )
    out = done.stdout + done.stderr
    if not quiet:
        say("$ okfreq", *args)
        say(out.rstrip() or "(no output)")
        say(f"[exit {done.returncode}]")
    return done.returncode, out


def _drop_readonly(func, path, _):
    os.chmod(path, stat.S_IWRITE)
    func(path)


def project(name, **kw):
    """A fresh disposable project with its own git repository and bundle."""
    root = SCRATCH / name
    if root.exists():
        shutil.rmtree(root, onexc=_drop_readonly)
    root.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    code, out = run(["init", root / "requirements"], quiet=True, **kw)
    assert code == 0, out
    return root


def new(root, kind, title, *extra, lifecycle="proposed", **kw):
    code, out = run(
        [
            "new",
            kind,
            title,
            "--description",
            f"The tool SHALL {title.lower()}.",
            "--project",
            "probe",
            "--lifecycle",
            lifecycle,
            "--path",
            root / "requirements",
            *extra,
        ],
        quiet=True,
        **kw,
    )
    assert code == 0, out
    ident = re.findall(r"((?:StRS|SwRS)[A-Za-z0-9_-]*-\d{3})\.md", out)[-1]
    return ident


def doc(root, ident):
    return next((root / "requirements/tiers").rglob(f"{ident}.md"))


def edit(path, old, new_text, count=1):
    text = path.read_text(encoding="utf-8")
    assert old in text, (path.name, old)
    path.write_text(text.replace(old, new_text, count), encoding="utf-8", newline="\n")


def add_front(path, lines):
    text = path.read_text(encoding="utf-8")
    head, rest = text.split("\n---\n", 1)
    path.write_text(f"{head}\n{lines}\n---\n{rest}", encoding="utf-8", newline="\n")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def config(root):
    return root / "requirements/config.yml"


def set_key(root, key, value):
    path = config(root)
    text = path.read_text(encoding="utf-8")
    text = re.sub(rf"(?m)^{key}:.*\n", "", text)
    if value is not None:
        text += f"{key}: {value}\n"
    path.write_text(text, encoding="utf-8", newline="\n")


def marker(kind, ident, fragment=""):
    return f"# @{kind}_req {ident}{fragment}\n"


def snapshot(root):
    return {
        p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in root.rglob("*")
        if p.is_file() and ".git" not in p.parts
    }


def w006(out):
    return [line for line in out.splitlines() if "W006" in line]
