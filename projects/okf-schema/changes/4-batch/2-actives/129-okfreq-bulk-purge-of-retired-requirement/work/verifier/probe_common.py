"""Helpers of the CR-129 verifier probes: scratch projects, the real CLI, sanitized transcripts."""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parent.parent
SCRATCH = WORK / "scratch"
EVIDENCE = WORK / "verifier" / "evidence"
TREE = Path("C:/Users/gaeta/Projets/okf-schema.worktrees/batch-03-CR-129")
OKFREQ = TREE / ".venv/Scripts/okfreq.exe"
PYTHON = TREE / ".venv/Scripts/python.exe"
HEAD = "30db8d203280d7549eb2cb6e03c971f3a1a11e8c"

CONFIG_SCOPES = """scopes:
  core: {id_token: DEMO-CORE, source_dirs: [src], test_dirs: [tests]}
  export: {id_token: DEMO-EXPORT, source_dirs: [src], test_dirs: [tests]}
"""

_LOG: list[str] = []
FAILED: list[str] = []
COUNT = [0]


def clean(text: str, project: Path | None = None) -> str:
    """Replace every path of this machine by a placeholder."""
    pairs = []
    if project is not None:
        pairs.append((project, "<project>"))
    pairs += [(SCRATCH, "<scratch>"), (WORK, "<work>"), (TREE, "<worktree>"), (Path.home(), "<home>")]
    for path, name in pairs:
        for form in (str(path), path.as_posix(), str(path).replace("\\", "\\\\")):
            text = re.sub(re.escape(form), lambda _: name, text, flags=re.I)
    return text.replace(Path.home().name, "<user>")


def say(text: str = "", project: Path | None = None) -> None:
    text = clean(text, project)
    _LOG.append(text)
    print(text)


def check(claim: str, ok: bool, detail: str = "") -> None:
    COUNT[0] += 1
    if not ok:
        FAILED.append(f"{claim}: {detail}")
    say(f"[{'ok' if ok else 'FAIL'}] {claim}" + (f" -- {detail}" if detail and not ok else ""))


def save(name: str) -> None:
    say(f"checks: {COUNT[0]}, failed: {len(FAILED)}")
    for line in FAILED:
        say(f"  FAILED {line}")
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    (EVIDENCE / name).write_text(f"Head: {HEAD}\n" + "\n".join(_LOG) + "\n", encoding="utf-8")


def run(project: Path, *args: str, show: bool = True, env: dict[str, str] | None = None, cmd=None):
    """Run the real okfreq in *project*."""
    result = subprocess.run(
        [*(cmd or [str(OKFREQ)]), *args],
        cwd=project,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env={**os.environ, "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1", **(env or {})},
    )
    if show:
        say(f"$ okfreq {' '.join(args)}", project)
        if result.stdout:
            say(result.stdout.rstrip("\n"), project)
        if result.stderr:
            say("stderr:\n" + result.stderr.rstrip("\n"), project)
        say(f"exit={result.returncode}")
    return result


def ok(project: Path, *args: str):
    result = run(project, *args, show=False)
    if result.returncode:
        say(f"setup failed: {args}\n{result.stdout}\n{result.stderr}", project)
        raise SystemExit(1)
    return result


def _rm(function, path, _):
    os.chmod(path, stat.S_IWRITE)
    function(path)


def fresh(relative: str) -> Path:
    path = SCRATCH / relative
    if path.exists():
        shutil.rmtree(path, onexc=_rm)
    path.mkdir(parents=True)
    return path


def git_init(project: Path) -> None:
    subprocess.run(["git", "init", "-q", str(project)], check=True)


def snapshot(project: Path) -> dict[str, str]:
    """Every file and folder of the project, byte for byte."""
    found = {}
    for path in sorted(project.rglob("*")):
        name = path.relative_to(project).as_posix()
        if name == ".git" or name.startswith(".git/"):
            continue
        found[name] = "dir" if path.is_dir() else hashlib.sha256(path.read_bytes()).hexdigest()
    return found


def difference(before: dict[str, str], after: dict[str, str]) -> dict[str, list[str]]:
    return {
        "added": sorted(set(after) - set(before)),
        "removed": sorted(set(before) - set(after)),
        "changed": sorted(k for k in set(before) & set(after) if before[k] != after[k]),
    }


def copy(base: Path, relative: str) -> Path:
    path = SCRATCH / relative
    if path.exists():
        shutil.rmtree(path, onexc=_rm)
    shutil.copytree(base, path)
    return path


def new_project(relative: str) -> Path:
    """A git repository with a bundle `requirements/` of scopes core and export."""
    project = fresh(relative)
    git_init(project)
    ok(project, "init", "requirements")
    config = project / "requirements/config.yml"
    text = config.read_text(encoding="utf-8")
    config.write_text(
        text[: text.index("scopes:")] + "# kept comment of the scopes\n" + CONFIG_SCOPES,
        encoding="utf-8",
    )
    return project


def req(project: Path, identifier: str) -> Path:
    found = list((project / "requirements/tiers").rglob(f"{identifier}.md"))
    assert len(found) == 1, (identifier, found)
    return found[0]


def exists(project: Path, identifier: str) -> bool:
    return bool(list((project / "requirements/tiers").rglob(f"{identifier}.md")))


def edit(project: Path, identifier: str, old: str, new: str) -> None:
    path = req(project, identifier)
    text = path.read_bytes().decode("utf-8")
    assert old in text, (identifier, old)
    path.write_bytes(text.replace(old, new, 1).encode("utf-8"))


def write_req(
    project: Path,
    identifier: str,
    state: str = "proposed",
    fields: str = "",
    body: str = "",
    tier: str = "SwRS",
) -> Path:
    """Write one requirement file by hand, in the shape `okfreq new` gives."""
    scope = "export" if "EXPORT" in identifier else "legacy" if "LEGACY" in identifier else "core"
    folder = project / "requirements/tiers" / tier.lower() / scope
    folder.mkdir(parents=True, exist_ok=True)
    derives = "[]" if tier == "StRS" or "derives_from:" in fields else "[StRS-DEMO-CORE-001]"
    derives_line = "" if "derives_from:" in fields else f"derives_from: {derives}\n"
    need = "user_need: Users need it.\n" if tier == "StRS" else ""
    number = int(identifier.rsplit("-", 1)[1])
    path = folder / f"{identifier}.md"
    path.write_text(
        f"---\ntype: {tier}\nid: {identifier}\n"
        f"uuid: 00000000-0000-4000-8000-{hashlib.sha1(identifier.encode()).hexdigest()[:12]}\n"
        f"title: Requirement {number} of {scope}\n"
        + ("" if "description:" in fields else "description: When asked, the tool SHALL act.\n")
        + ("annotation_exemption: false\n" if tier == "SwRS" else "")
        + f"project: DEMO\nscope: {scope}\nreq_lifecycle: {state}\nstatus: stable\n"
        f"origin: native\ntier: {tier}\n{derives_line}{need}{fields}---\n\n"
        f"## Requirement {number}\n\n### Normative behavior\n\nWhen asked, the tool SHALL act.\n{body}",
        encoding="utf-8",
    )
    return path
