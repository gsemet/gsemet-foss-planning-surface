"""Verifier helpers: drive the real okfreq CLI in disposable projects (CR-130)."""

import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
SCRATCH = WORK / "scratch" / "s"
EVIDENCE = HERE / "evidence"
TREE = Path("C:/Users/gaeta/Projets/okf-schema.worktrees/batch-03-CR-130")
OKFREQ = TREE / ".venv" / "Scripts" / "okfreq.exe"

_log = []
failures = []


def clean(text):
    for path, name in ((SCRATCH, "<scratch>"), (TREE, "<worktree>"), (Path.home(), "<home>")):
        for form in (str(path), path.as_posix(), str(path).replace("\\", "\\\\")):
            text = text.replace(form, name)
    return text


def say(*parts):
    line = clean(" ".join(str(p) for p in parts))
    _log.append(line)
    print(line)


def quiet(*parts):
    _log.append(clean(" ".join(str(p) for p in parts)))


def check(label, ok, detail=""):
    say(("PASS " if ok else "FAIL ") + label + ("" if ok else f" :: {detail}"))
    if not ok:
        failures.append(label)


def save(name):
    EVIDENCE.mkdir(exist_ok=True)
    (EVIDENCE / f"{name}.log").write_text("\n".join(_log) + "\n", encoding="utf-8")
    print(f"--- {len(failures)} failure(s): {failures}")
    _log.clear()


def run(proj, *args, exe=None, show=True):
    cmd = [str(a) for a in (exe or [OKFREQ])] + [str(a) for a in args]
    res = subprocess.run(cmd, cwd=proj, capture_output=True, encoding="utf-8", errors="replace")
    out = res.stdout + res.stderr
    log = say if show else quiet
    log("$ okfreq " + " ".join(f'"{a}"' if " " in str(a) else str(a) for a in args))
    log(out.rstrip())
    log(f"[exit {res.returncode}]")
    return res.returncode, clean(out)


def new_project(name, exe=None):
    proj = SCRATCH / name
    if proj.exists():
        shutil.rmtree(proj)
    proj.mkdir(parents=True)
    subprocess.run(["git", "init", "-q"], cwd=proj, check=True)
    return proj


def init(name, exe=None):
    proj = new_project(name)
    run(proj, "init", "requirements", exe=exe, show=False)
    return proj


def bundle(proj):
    for candidate in (proj / "requirements", proj / ".agents" / "requirements"):
        if (candidate / "config.yml").exists():
            return candidate
    for found in proj.rglob("config.yml"):
        return found.parent
    raise SystemExit(f"no bundle in {proj}")


def set_wording(proj, block):
    """Replace the whole ``wording`` block of config.yml; None removes it."""
    path = bundle(proj) / "config.yml"
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"(?ms)^wording:.*?(?=^[A-Za-z_])|^wording:.*\Z", "", text)
    if block is not None:
        if not text.endswith("\n"):
            text += "\n"
        text += block.rstrip() + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")


def set_config(proj, old, new):
    path = bundle(proj) / "config.yml"
    text = path.read_text(encoding="utf-8")
    assert old in text, (old, text)
    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")


DEFAULT_BODY_STRS = """## {title}

### Normative behavior

{description}

## User Need

Readers need the rows elsewhere.
"""
DEFAULT_BODY_SWRS = """## {title}

### Normative behavior

{description}

### Scenario S1 (nominal): Rows selected

- GIVEN rows are selected
- WHEN an export is requested
- THEN the file holds them

### Verification notes

- Method: test
"""


def requirement(proj, tier, number=1, title=None, description=None, body=None, lifecycle="draft",
                front=None, raw_description=None):
    """Write one requirement file by hand, so that each text is exactly the one under test."""
    folder = bundle(proj) / "tiers" / {"StRS": "strs", "SwRS": "swrs"}[tier]
    folder.mkdir(parents=True, exist_ok=True)
    ident = f"{tier}-A-{number:03d}"
    title = title if title is not None else (
        "A reader exports the selected rows" if tier == "StRS"
        else "The export writes the selected rows"
    )
    description = description if description is not None else (
        "When a reader asks, the service SHALL write the rows."
    )
    body = body if body is not None else (
        DEFAULT_BODY_STRS if tier == "StRS" else DEFAULT_BODY_SWRS
    )
    body = body.replace("{title}", title).replace("{description}", description)
    quoted = raw_description or "'" + description.replace("'", "''") + "'"
    lines = [
        "---",
        f"type: {tier}",
        f"id: {ident}",
        f"uuid: 00000000-0000-4000-8000-{(1 if tier == 'StRS' else 2):04d}{number:08d}",
        "title: '" + title.replace("'", "''") + "'",
        f"description: {quoted}",
        "project: A",
        "scope: default",
        f"req_lifecycle: {lifecycle}",
        "status: " + ("deprecated" if lifecycle in ("deprecated", "superseded")
                      else "draft" if lifecycle in ("draft", "proposed") else "stable"),
        "origin: native",
        f"tier: {tier}",
    ]
    if tier == "StRS":
        lines += ["derives_from: []", "user_need: Readers need the rows elsewhere."]
    else:
        lines += ["derives_from:", "- StRS-A-001", "annotation_exemption: false",
                  "exemption_reason:"]
    lines += front or []
    path = folder / f"{ident}.md"
    path.write_text("\n".join(lines) + "\n---\n\n" + body, encoding="utf-8", newline="\n")
    return path


def tree_hash(folder):
    return {
        str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(folder.rglob("*"))
        if p.is_file()
    }


def wording_lines(out):
    return [line for line in out.splitlines() if "wording rule" in line]


if __name__ == "__main__":
    sys.exit("library")
