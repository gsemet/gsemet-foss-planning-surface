"""CR-674 Verifier: real `help` runs at the head, in scratch folders under work/scratch/v.
No path is written by hand: everything is derived from this file's own place."""

from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve()
CR = HERE.parents[2]
SURFACE = CR.parents[5]
assert (SURFACE / "projects" / "chantier" / "changes").is_dir()
PROJECT = SURFACE / "projects" / "chantier"
S = CR / "work" / "scratch" / "v"
EVID = CR / "evidence"
W = Path.home() / "Projets" / "chantier.worktrees" / "batch-37-CR-674"
HEAD = "c034d631b551bf403a11d47415406e31061f6fe0"
BASE = "c1505b8f"
LAUNCHER = Path("skills/chantier/scripts/chantier.py")

CLEAN = {
    k: v
    for k, v in os.environ.items()
    if not k.startswith("CHANTIER_") and k not in ("VIRTUAL_ENV",)
}
CLEAN["CHANTIER_CONFIG_HOME"] = str(S / "cfg")


def git(*args: str, cwd: Path) -> str:
    return subprocess.run(
        ["git", "-C", str(cwd), *args], capture_output=True, text=True, check=True
    ).stdout.strip()


def export(rev: str, dest: Path, keep) -> None:
    tar = subprocess.run(
        ["git", "-C", str(W), "archive", "--format=tar", rev], capture_output=True, check=True
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(tar)) as t:
        for m in t.getmembers():
            if m.isfile() and keep(m.name):
                t.extract(m, dest, filter="data")


def run(cmd: list[str], cwd: Path, extra: dict[str, str] | None = None):
    return subprocess.run(cmd, cwd=cwd, env={**CLEAN, **(extra or {})}, capture_output=True)


def launcher(root: Path, *args: str) -> list[str]:
    return ["uv", "run", "--script", str(root / LAUNCHER), *args]


def devform(*args: str) -> list[str]:
    return ["uv", "run", "--no-sync", "--project", str(W), "chantier", *args]


def scrub(text: str) -> str:
    for path, mark in (
        (S / "p", "<plugin copy>"),
        (S, "<scratch>"),
        (PROJECT, "<surface>/projects/chantier"),
        (SURFACE, "<surface>"),
        (W, "<worktree>"),
        (Path.home(), "<home>"),
    ):
        for form in (str(path), path.as_posix()):
            text = text.replace(form, mark)
    return text


def expected(dev: bool) -> str:
    refs = W / "skills" / "chantier" / "references"
    t = json.loads((refs / "topics.json").read_text("utf-8"))["topics"]["sync"]
    out = [f"topic sync: {t['trigger']} ({', '.join(t['roles'])})"]
    out.append("--- references/topics/main-checkout.md ---")
    out += (refs / "topics/main-checkout.md").read_text("utf-8").rstrip("\n").split("\n")
    if dev:
        out.append("--- references/sync-checkout.md ---")
        out += (refs / "sync-checkout.md").read_text("utf-8").rstrip("\n").split("\n")
    else:
        out.append(
            "--- references/sync-checkout.md: only for chantier's own dev mode, not printed ---"
        )
    return "\n".join(out) + "\n"


def setup() -> None:
    if S.exists():
        shutil.rmtree(S, onexc=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
    for name in ("chan", "other", "none", "cfg"):
        (S / name).mkdir(parents=True)
    for name in ("chan", "other"):
        subprocess.run(["git", "init", "-q", str(S / name)], check=True)
    (S / "chan" / ".claude-plugin").mkdir()
    (S / "chan" / ".claude-plugin" / "plugin.json").write_text('{"name": "chantier"}', "utf-8")
    wanted = ("skills/", ".claude-plugin/", "config/", "scripts/", "pyproject.toml", "uv.lock")
    export(HEAD, S / "p", lambda n: n.startswith(wanted) and "/tests/" not in n)


def cells() -> list[str]:
    ceiling = {"GIT_CEILING_DIRECTORIES": str(S)}
    live = ["--project", str(PROJECT)]
    p = S / "p"
    # (id, checkout/copy, project, command, cwd, env, sync-checkout printed)
    rows = [
        ("1a", "checkout", "chantier (the live surface project)", devform(*live, "help", "sync"), W, None, True),
        ("1b", "checkout", "chantier (worktree as cwd, launcher)", launcher(W, "help", "sync"), W, None, True),
        ("1c", "checkout", "chantier (scratch repository, launcher)", launcher(W, "help", "sync"), S / "chan", None, True),
        ("2a", "checkout", "another (launcher: uvx)", launcher(W, "help", "sync"), S / "other", None, False),
        ("2b", "checkout", "another (dev form)", devform("help", "sync"), S / "other", None, False),
        ("3", "plugin copy", "chantier (launcher: uvx)", launcher(p, "help", "sync"), S / "chan", None, False),
        ("3b", "plugin copy", "chantier (the live surface project)", launcher(p, *live, "help", "sync"), S / "chan", None, False),
        ("4", "plugin copy", "another (launcher: uvx)", launcher(p, "help", "sync"), S / "other", None, False),
        ("5a", "checkout", "none found (launcher: uvx)", launcher(W, "help", "sync"), S / "none", ceiling, False),
        ("5b", "checkout", "none found (dev form)", devform("help", "sync"), S / "none", ceiling, False),
        ("5c", "checkout", "ambiguous surface (several projects, none named)", devform("help", "sync"), S, None, False),
        ("5d", "checkout", "--project names no folder", devform("--project", str(S / "gone"), "help", "sync"), S / "other", None, False),
        ("5e", "checkout", "CHANTIER_ROOT names no folder", devform("help", "sync"), S / "other", {"CHANTIER_ROOT": str(S / "gone")}, False),
        ("5f", "plugin copy", "none found (launcher: uvx)", launcher(p, "help", "sync"), S / "none", ceiling, False),
    ]
    table = [
        "| cell | plugin root | session's project | exit | stdout = expected from shipped files | sync-checkout.md | bytes (CRLF) | bytes (LF) |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for ident, root, project, cmd, cwd, env, dev in rows:
        done = run(cmd, cwd, env)
        text = done.stdout.decode("utf-8").replace("\r\n", "\n")
        same = text == expected(dev)
        state = "whole" if dev else "one line"
        table.append(
            f"| {ident} | {root} | {project} | {done.returncode} | {'yes' if same else 'NO'} | "
            f"{state} | {len(done.stdout)} | {len(text.encode('utf-8'))} |"
        )
        (EVID / f"verifier-help-sync-{ident}.txt").write_text(scrub(text), "utf-8", newline="\n")
        if done.returncode or not same:
            table.append(scrub(f"stderr {ident}: {done.stderr.decode('utf-8', 'replace')}"))
    return table


def served() -> list[str]:
    """The build check: which source each launch form serves."""
    out = []
    code = "import chantier; print(chantier.__file__)"
    for label, cmd in (
        ("uv run --project <worktree>", ["uv", "run", "--no-sync", "--project", str(W), "python", "-c", code]),
        ("uvx --from <worktree>", ["uvx", "--from", str(W), "python", "-c", code]),
        ("uvx --from <plugin copy>", ["uvx", "--from", str(S / "p"), "python", "-c", code]),
    ):
        done = run(cmd, S / "other")
        out.append(f"{label}: exit {done.returncode}: {scrub(done.stdout.decode().strip())}")
    return out


def lookups() -> list[str]:
    """E2: the git calls each `help` makes (GIT_TRACE), from the CLI itself."""
    out = []
    for topics in (["lease"], ["sync"], ["sync", "lease", "sync"], ["topics"], ["--for", "foreman"]):
        for label, cwd, root in (
            ("other repository", S / "other", []),
            ("ambiguous surface", S, []),
            ("--project the live surface project", S / "other", ["--project", str(PROJECT)]),
        ):
            trace = S / "trace.log"
            trace.unlink(missing_ok=True)
            done = run(devform(*root, "help", *topics), cwd, {"GIT_TRACE": trace.as_posix()})
            lines = trace.read_text("utf-8", "replace").splitlines() if trace.exists() else []
            calls = [ln.split("built-in: ", 1)[1] for ln in lines if "built-in: " in ln]
            out.append(
                f"help {' '.join(topics)} | {label} | exit {done.returncode} | git calls {len(calls)}"
                + (f": {'; '.join(scrub(c) for c in calls)}" if calls else "")
            )
    status = git("status", "--porcelain", "--untracked-files=all", cwd=S / "other")
    out.append(f"git status of the 'other' repository after all runs: {status!r}")
    return out


def refusals() -> list[str]:
    """E3: prepared topics.json in the scratch plugin copy, read by the real CLI with --skill."""
    skill = S / "p" / "skills" / "chantier"
    path = skill / "references" / "topics.json"
    original = path.read_bytes()
    (skill / "references" / "v.md").write_text("# V\n\n## Void\n\n## Full\n\ntext\n", "utf-8")
    cases = [
        ("dev file missing", {"dev": "gone.md"}),
        ("dev section empty", {"dev": "v.md#Void"}),
        ("dev heading missing", {"dev": "v.md#Nope"}),
        ("unknown key alone", {"devel": "sync-checkout.md"}),
        ("dev plus another key", {"dev": "sync-checkout.md", "devel": "sync-checkout.md"}),
        ("dev plus a host key", {"dev": "sync-checkout.md", "claude": "sync-checkout.md"}),
        ("dev value empty", {"dev": ""}),
        ("dev value not a string", {"dev": ["sync-checkout.md"]}),
        ("control: dev#heading valid", {"dev": "v.md#Full"}),
    ]
    out = []
    try:
        for label, reading in cases:
            data = json.loads(original)
            data["topics"]["sync"]["readings"][1] = reading
            path.write_text(json.dumps(data), "utf-8")
            done = run(devform("--skill", str(skill), "help", "sync"), S / "other")
            said = done.stderr.decode("utf-8", "replace").strip()
            if done.returncode == 0:
                said = done.stdout.decode("utf-8").replace("\r\n", "\n").strip().split("\n")[-1]
            out.append(f"{label} {json.dumps(reading)} | exit {done.returncode} | {scrub(said)}")
        subprocess.run(["git", "init", "-q", str(S / "p")], check=True)  # the copy as a checkout
        done = run(devform("--skill", str(skill), "help", "sync"), S / "chan")
        tail = done.stdout.decode("utf-8").replace("\r\n", "\n").strip().split("\n")[-3:]
        shutil.rmtree(S / "p" / ".git", onexc=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
        out.append(
            "same dev#heading reading, the copy made a checkout, chantier project | "
            f"exit {done.returncode} | last three lines: {[t[:60] for t in tail]}"
        )
    finally:
        path.write_bytes(original)
        (skill / "references" / "v.md").unlink()
    return out


def main() -> None:
    EVID.mkdir(exist_ok=True)
    assert git("rev-parse", "HEAD", cwd=W) == HEAD
    assert git("status", "--porcelain", cwd=W) == ""
    setup()
    report = [
        f"# Verifier: real `help` runs at {HEAD}",
        "",
        "`<worktree>` is the CR's checkout (a `.git` file), `<plugin copy>` a `git archive` of the head",
        "with no `.git`, `<scratch>` throwaway folders under the CR folder. Script: `work/verifier/run_cells.py`.",
        "",
        "## Served source",
        "",
        *served(),
        "",
        "## `help sync` by mode",
        "",
        *cells(),
        "",
        "## Project lookups (GIT_TRACE)",
        "",
        *lookups(),
        "",
        "## Prepared topics.json",
        "",
        *refusals(),
        "",
    ]
    (EVID / "verifier-runs.md").write_text("\n".join(report), "utf-8", newline="\n")
    print("\n".join(report))


main()
