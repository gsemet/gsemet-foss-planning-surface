"""CR-675 verifier: the real flow of `models set --surface` on a throwaway surface.

Phases (argument): setup | nosync | board | flow | after | clean.
Every chantier call runs the worktree's CLI as a subprocess, aimed at the scratch projects only.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent / "scratch" / "v"
WORKTREE = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-675")
SURF = SCRATCH / "s"
DEMO = SURF / "projects" / "demo"
OTHER = SURF / "projects" / "other"
CODE = SCRATCH / "c"
CODE2 = SCRATCH / "c2"
INREPO = SCRATCH / "r"
ROOT = SURF / "chantier.yaml"
HEAD = "hosts:\n  claude:\n    roles:\n      coder:\n"

ENV = {
    k: v
    for k, v in os.environ.items()
    if not k.startswith(("CHANTIER_", "CLAUDE_CODE", "T3CODE", "COPILOT", "AI_AGENT", "VIRTUAL_ENV"))
}
ENV["CHANTIER_CONFIG_HOME"] = str(SCRATCH / "cfg")
ENV["CHANTIER_PLANSYNC_TEST_TIMES"] = "1:1:2:5:300"


def clean_text(text: str) -> str:
    for path, name in ((SCRATCH, "<scratch>"), (WORKTREE, "<worktree>"), (Path.home(), "<home>")):
        for form in (str(path), path.as_posix()):
            text = text.replace(form, name)
    return text


def say(text: str) -> None:
    print(clean_text(text), flush=True)


def git(*args: object, cwd: Path | None = None) -> str:
    done = subprocess.run(
        ["git", *map(str, args)], cwd=cwd, capture_output=True, text=True, encoding="utf-8"
    )
    if done.returncode:
        say(f"git {args} -> {done.returncode}: {done.stderr}")
    return done.stdout


def command(*args: object) -> list[str]:
    return ["uv", "run", "--no-sync", "--project", str(WORKTREE), "chantier", *map(str, args)]


def ch(project: Path, *args: object) -> tuple[int, str]:
    done = subprocess.run(
        command("--project", project, *args),
        cwd=SCRATCH,
        env=ENV,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    name = project.relative_to(SCRATCH).as_posix()
    say(f"$ chantier --project <scratch>/{name} {' '.join(map(str, args))}")
    for line in done.stdout.splitlines():
        say(f"    {line}")
    for line in done.stderr.splitlines():
        say(f"    [stderr] {line}")
    say(f"    [exit {done.returncode}]")
    return done.returncode, done.stdout


def here(folder: Path, *args: object) -> None:
    done = subprocess.run(
        command(*args), cwd=folder, env=ENV, capture_output=True, text=True, encoding="utf-8"
    )
    say(f"<scratch>/{folder.name}$ chantier {' '.join(map(str, args))}")
    for line in done.stdout.splitlines():
        say(f"    {line}")
    for line in done.stderr.splitlines():
        say(f"    [stderr] {line}")
    say(f"    [exit {done.returncode}]")


def tree(folder: Path) -> dict[str, str]:
    return {
        p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()[:12]
        for p in sorted(folder.rglob("*"))
        if p.is_file() and ".git" not in p.parts
    }


def inrepo() -> None:
    (INREPO / "chantier.yaml").unlink(missing_ok=True)
    say("== Point 6, in-repository project (working folder r, no --project)")
    here(INREPO, "models", "set", "coder", "sonnet", "--host", "claude")
    show(INREPO / "chantier.yaml")
    say("== Point 5 and 6: --surface refused there, with and without --reset/--escalation")
    for extra in ([], ["--escalation"]):
        before = tree(INREPO)
        here(INREPO, "models", "set", "coder", "opus", "--host", "claude", "--surface", *extra)
        say(f"  every file of r unchanged: {tree(INREPO) == before} {before}")
    before = tree(INREPO)
    here(INREPO, "models", "set", "coder", "--reset", "--host", "claude", "--surface")
    say(f"  every file of r unchanged: {tree(INREPO) == before}")
    say("  surface root file untouched by r: " + str(sorted(configs())))


def drop() -> None:
    say("== docs: a project's copy is dropped with --reset, and the surface root applies again")
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        model: haiku\n").encode())
    ch(DEMO, "models", "coder", "--host", "claude")
    ch(DEMO, "models", "set", "coder", "--reset", "--host", "claude")
    ch(DEMO, "models", "coder", "--host", "claude")
    show(DEMO / "chantier.yaml")


def configs() -> dict[str, str]:
    found = {}
    for path in sorted(SCRATCH.rglob("chantier.y*ml")):
        found[path.relative_to(SCRATCH).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()[:12]
    return found


def show(path: Path) -> None:
    name = path.relative_to(SCRATCH).as_posix()
    if not path.exists():
        say(f"  <{name}: absent>")
        return
    say(f"  <{name}: {path.read_bytes()!r}>")


def refused(label: str, project: Path, *args: object) -> None:
    say(f"-- refusal: {label}")
    before = configs()
    ch(project, *args)
    say(f"  configuration files unchanged: {configs() == before} {before}")


def make_repo(path: Path) -> None:
    git("init", "--quiet", "-b", "main", path)
    git("config", "user.name", "t", cwd=path)
    git("config", "user.email", "t@example.com", cwd=path)
    (path / "README.md").write_text("demo\n", encoding="utf-8")
    (path / "AGENTS.md").write_text("# Project instructions\n", encoding="utf-8")
    git("add", ".", cwd=path)
    git("commit", "-qm", "init", cwd=path)


def setup() -> None:
    SCRATCH.mkdir(parents=True)
    (SCRATCH / "cfg").mkdir()
    for repo in (CODE, CODE2, INREPO):
        make_repo(repo)
    git("init", "--quiet", "--bare", "-b", "main", SCRATCH / "o.git")
    git("init", "--quiet", "-b", "main", SURF)
    git("config", "user.name", "t", cwd=SURF)
    git("config", "user.email", "t@example.com", cwd=SURF)
    git("config", "core.autocrlf", "false", cwd=SURF)
    for project, code in ((DEMO, "c"), (OTHER, "c2")):
        project.mkdir(parents=True)
        (project / "checkout.yml").write_text(
            f"repo: ../../../{code}\nworktrees: ../../../wt\n", encoding="utf-8"
        )
    git("add", ".", cwd=SURF)
    git("commit", "-qm", "init", cwd=SURF)
    git("remote", "add", "origin", SCRATCH / "o.git", cwd=SURF)
    git("push", "-qu", "origin", "main", cwd=SURF)
    say("setup done: surface s (projects demo, other), bare remote o.git, in-repository project r")


def nosync() -> None:
    say("== Point 5: no planning sync running (no board started)")
    refused("no planning sync, --surface", DEMO, "models", "set", "coder", "opus", "--host", "claude", "--surface")
    say("  root file exists: " + str(ROOT.exists()))


def board() -> None:
    os.chdir(SCRATCH)
    done = subprocess.run(
        command("--project", SURF, "board", "--port", "0", "--stop-idle"), env=ENV
    )
    sys.exit(done.returncode)


SET = ("models", "set", "coder")
CL = ("--host", "claude", "--surface")
READ = ("models", "coder", "--host", "claude")


def flow() -> None:
    say("== Point 1: creates the root file; the project's stays absent; a second project reads it")
    ch(DEMO, *SET, "--reset", *CL)
    show(ROOT)
    ch(DEMO, *SET, "opus", "sonnet", *CL)
    show(ROOT)
    show(DEMO / "chantier.yaml")
    ch(OTHER, *READ)

    say("== Point 2: a root file holding surface.slots and a comment keeps both")
    ROOT.write_bytes(b"# shared by every project\nsurface:\n  slots: 4 # drivers\n")
    show(ROOT)
    ch(DEMO, *SET, "opus", "sonnet", *CL)
    show(ROOT)

    say("== Point 3: the key also in the project's file: named as override, project's list stays")
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        model: haiku\n").encode())
    ch(DEMO, *SET, "sonnet", "opus", *CL)
    ch(DEMO, *READ)
    ch(OTHER, *READ)
    say("-- the code repository's file holds it too: the strongest is named")
    (CODE / "chantier.yaml").write_bytes((HEAD + "        model: sonnet\n").encode())
    ch(DEMO, *SET, "opus", *CL)
    say("-- only the code repository's file holds it")
    (DEMO / "chantier.yaml").unlink()
    ch(DEMO, *SET, "opus", "haiku", *CL)
    say("-- the project's file holds `default`: no override")
    (CODE / "chantier.yaml").unlink()
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        model: default\n").encode())
    ch(DEMO, *SET, "opus", *CL)
    (DEMO / "chantier.yaml").unlink()

    say("== Point 4: --reset --surface removes the key; absent key: nothing written, root named")
    ch(DEMO, *SET, "--reset", *CL)
    show(ROOT)
    before = configs()
    ch(DEMO, *SET, "--reset", *CL)
    say(f"  configuration files unchanged: {configs() == before}")

    say("== --surface --escalation (no test covers it)")
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        model: haiku\n").encode())
    say("-- project holds `model` only: an escalation write has no override")
    ch(DEMO, *SET, "opus", "--escalation", *CL)
    show(ROOT)
    say("-- project holds `escalation`: override line names the project's file")
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        escalation: sonnet\n").encode())
    ch(DEMO, *SET, "opus", "fable", "--escalation", *CL)
    show(ROOT)
    show(DEMO / "chantier.yaml")
    ch(OTHER, *READ)
    say("-- the code repository's file holds escalation too: the strongest is named")
    (CODE / "chantier.yaml").write_bytes((HEAD + "        escalation: haiku\n").encode())
    ch(DEMO, *SET, "opus", "--escalation", *CL)
    (CODE / "chantier.yaml").unlink()
    (DEMO / "chantier.yaml").unlink()
    say("-- reset of the escalation, then again: nothing written")
    ch(DEMO, *SET, "--reset", "--escalation", *CL)
    show(ROOT)
    ch(DEMO, *SET, "--reset", "--escalation", *CL)

    say("== Point 5: refusals, every configuration file unchanged")
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        model: haiku\n").encode())
    refused("--surface on a read", DEMO, "models", "coder", "--surface")
    refused("--surface on a read of all roles", DEMO, "models", "--surface", "--host", "claude")
    refused("unknown model on Claude Code", DEMO, *SET, "nope-model", *CL)
    refused("unknown escalation model", DEMO, *SET, "nope-model", "--escalation", *CL)
    refused("--surface without --host", DEMO, *SET, "opus", "--surface")
    refused("no surface (in-repository project)", INREPO, *SET, "opus", *CL)
    (SURF / "chantier.yml").write_bytes(b"surface:\n  slots: 2\n")
    refused("both root files present", DEMO, *SET, "opus", *CL)
    (SURF / "chantier.yml").unlink()
    (DEMO / "chantier.yaml").unlink()

    say("== chantier.yml when that is the one present (BOM and comment kept)")
    ROOT.unlink()
    yml = SURF / "chantier.yml"
    yml.write_bytes(b"\xef\xbb\xbf# team\r\nsurface:\r\n  slots: 3\r\n")
    ch(DEMO, *SET, "opus", "sonnet", *CL)
    show(yml)
    show(ROOT)
    ch(DEMO, *SET, "--reset", *CL)
    show(yml)
    yml.unlink()

    say("== Point 6: where the write goes")
    ch(DEMO, *SET, "sonnet", "--host", "claude")
    show(DEMO / "chantier.yaml")
    show(ROOT)
    (DEMO / "chantier.yaml").unlink()
    ch(INREPO, *SET, "sonnet", "--host", "claude")
    show(INREPO / "chantier.yaml")
    status = git("status", "--porcelain", "--untracked-files=all", cwd=INREPO)
    refused("in-repository project with --surface", INREPO, *SET, "opus", *CL)
    say(f"  r git status unchanged: {git('status', '--porcelain', '--untracked-files=all', cwd=INREPO) == status}")

    say("== another host, and the configure card's other keys at the root")
    ch(DEMO, *SET, "inherit", "--host", "t3code", "--surface")
    show(ROOT)
    ROOT.write_bytes(
        (HEAD + "        model: opus\n        effort: low\ncontext:\n  autocompact: 250000\n").encode()
    )
    ch(OTHER, "playbook", "--host", "claude")

    say("== left for the planning sync: the root file with one list")
    ROOT.unlink()
    ch(DEMO, *SET, "opus", "sonnet", *CL)


def after() -> None:
    say("== the planning sync published the root file to the bare remote")
    say("remote main log: " + git("-C", SCRATCH / "o.git", "log", "--oneline", "-5", "main"))
    say("remote main:chantier.yaml:\n" + git("-C", SCRATCH / "o.git", "show", "main:chantier.yaml"))
    say("local == remote: " + str(git("rev-parse", "main", cwd=SURF) == git("-C", SCRATCH / "o.git", "rev-parse", "main")))
    say("surface status: " + repr(git("status", "--porcelain", cwd=SURF)))


def clean() -> None:
    def writable(func, path, _exc):  # git's objects are read-only on Windows
        os.chmod(path, stat.S_IWRITE)
        func(path)

    shutil.rmtree(SCRATCH, onerror=writable)
    say(f"removed: {not SCRATCH.exists()}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    {f.__name__: f for f in (setup, nosync, board, flow, inrepo, drop, after, clean)}[sys.argv[1]]()
