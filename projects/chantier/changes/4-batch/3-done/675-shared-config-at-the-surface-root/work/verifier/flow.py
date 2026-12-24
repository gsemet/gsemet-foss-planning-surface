"""CR-675 verifier: the real flow of `models set --surface` on a throwaway surface.

Phases (argument): setup | nosync | board | flow | page <url> <key> | after | stop <url> <key> | clean.
Every chantier call runs the worktree's CLI as a subprocess, aimed at the scratch projects only.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent / "scratch" / "v"
WORKTREE = Path.home() / "Projets" / "chantier.worktrees" / "batch-37-CR-675"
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


def run(label: str, words: list[str], cwd: Path) -> tuple[int, str, str]:
    done = subprocess.run(
        command(*words), cwd=cwd, env=ENV, capture_output=True, text=True, encoding="utf-8"
    )
    say(label)
    for line in done.stdout.splitlines():
        say(f"    {line}")
    for line in done.stderr.splitlines():
        say(f"    [stderr] {line}")
    say(f"    [exit {done.returncode}]")
    return done.returncode, done.stdout, done.stderr


def ch(project: Path, *args: object) -> tuple[int, str, str]:
    name = project.relative_to(SCRATCH).as_posix()
    words = [str(a) for a in args]
    return run(
        f"$ chantier --project <scratch>/{name} {' '.join(words)}",
        ["--project", str(project), *words],
        SCRATCH,
    )


def here(folder: Path, *args: str) -> tuple[int, str, str]:
    return run(f"<scratch>/{folder.name}$ chantier {' '.join(args)}", list(args), folder)


def every_file() -> dict[str, str]:
    """Every file of the scratch surface and repositories, by content; git's own folders, the
    user's config folder left out."""
    return {
        p.relative_to(SCRATCH).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()[:10]
        for p in sorted(SCRATCH.rglob("*"))
        if p.is_file() and ".git" not in p.parts and p.relative_to(SCRATCH).parts[0] not in ("cfg", "o.git")
    }


def show(path: Path) -> None:
    name = path.relative_to(SCRATCH).as_posix()
    if not path.exists():
        say(f"  <{name}: absent>")
        return
    say(f"  <{name}: {path.read_bytes()!r}>")


def refused(label: str, project: Path, *args: str) -> str:
    say(f"-- refusal: {label}")
    before = every_file()
    _, _, err = ch(project, *args)
    after = every_file()
    held = sorted(k for k in before if "chantier.y" in k)
    say(f"  every file's bytes unchanged: {after == before} ({len(before)} files; configuration files {held})")
    return err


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
        (project / "changes").mkdir(parents=True)
        (project / "changes" / ".gitignore").write_text("**/work/scratch/\n", encoding="utf-8")
        (project / "checkout.yml").write_text(
            f"repo: ../../../{code}\nworktrees: ../../../wt\n", encoding="utf-8"
        )
    git("add", ".", cwd=SURF)
    git("commit", "-qm", "init", cwd=SURF)
    git("remote", "add", "origin", SCRATCH / "o.git", cwd=SURF)
    git("push", "-qu", "origin", "main", cwd=SURF)
    say("setup done: surface s (projects demo, other), bare remote o.git, in-repository project r")


SET = ("models", "set", "coder")
CL = ("--host", "claude", "--surface")
READ = ("models", "coder", "--host", "claude")


def nosync() -> None:
    say("== Point 5: no planning sync running (no board started)")
    surface = refused("no planning sync, --surface", DEMO, *SET, "opus", *CL)
    project = refused("no planning sync, project file", DEMO, *SET, "opus", "--host", "claude")
    say(f"  same refusal text with and without --surface: {surface == project}")
    say("  root file exists: " + str(ROOT.exists()))


def board() -> None:
    os.chdir(SCRATCH)
    done = subprocess.run(command("--project", DEMO, "board", "--port", "0", "--stop-idle"), env=ENV)
    sys.exit(done.returncode)


def flow() -> None:
    say("== Point 1: creates the root file; the project's stays absent; a second project reads it")
    say("-- reset on an absent root file")
    ch(DEMO, *SET, "--reset", *CL)
    show(ROOT)
    ch(DEMO, *SET, "opus", "sonnet", *CL)
    show(ROOT)
    show(DEMO / "chantier.yaml")
    show(OTHER / "chantier.yaml")
    ch(OTHER, *READ)

    say("== Point 2: a root file holding surface.slots and a comment keeps both")
    ROOT.write_bytes(b"# shared by every project\nsurface:\n  slots: 4 # drivers\n")
    show(ROOT)
    ch(DEMO, *SET, "opus", "sonnet", *CL)
    show(ROOT)

    say("== Point 3: the key also in the project's file: named as override, project's list stays")
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        model: haiku\n").encode())
    ch(DEMO, *SET, "sonnet", "opus", *CL)
    show(DEMO / "chantier.yaml")
    ch(DEMO, *READ)
    ch(OTHER, *READ)
    say("-- the code repository's file holds it too: the strongest is named")
    (CODE / "chantier.yaml").write_bytes((HEAD + "        model: sonnet\n").encode())
    ch(DEMO, *SET, "opus", *CL)
    say("-- only the code repository's file holds it")
    (DEMO / "chantier.yaml").unlink()
    ch(DEMO, *SET, "opus", "haiku", *CL)
    (CODE / "chantier.yaml").unlink()
    say("-- the project's file holds `model: default`")
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        model: default\n").encode())
    ch(DEMO, *SET, "haiku", "opus", *CL)
    ch(DEMO, *READ)
    (DEMO / "chantier.yaml").unlink()
    say("-- only ANOTHER project's file holds it, and that file is broken: neither read nor named")
    (OTHER / "chantier.yaml").write_bytes(b"hosts: [not, a, map\n")
    ch(DEMO, *SET, "opus", *CL)
    (OTHER / "chantier.yaml").write_bytes((HEAD + "        model: haiku\n").encode())
    ch(DEMO, *SET, "sonnet", *CL)
    (OTHER / "chantier.yaml").unlink()

    say("== Point 4: --reset --surface removes the key; absent key: nothing written, root named")
    ch(DEMO, *SET, "--reset", *CL)
    show(ROOT)
    before = every_file()
    ch(DEMO, *SET, "--reset", *CL)
    say(f"  every file's bytes unchanged: {every_file() == before}")

    say("== --surface --escalation (no test covers it)")
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        model: haiku\n").encode())
    say("-- project holds `model` only: an escalation write has no override")
    ch(DEMO, *SET, "opus", "--escalation", *CL)
    show(ROOT)
    say("-- project holds `escalation`: the override line names the project's file")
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
    before = every_file()
    ch(DEMO, *SET, "--reset", "--escalation", *CL)
    say(f"  every file's bytes unchanged: {every_file() == before}")

    say("== Point 5: refusals, every file's bytes unchanged (planning sync running)")
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        model: haiku\n").encode())
    refused("--surface on a read", DEMO, "models", "coder", "--surface")
    refused("--surface on a read of all roles", DEMO, "models", "--surface", "--host", "claude")
    refused("unknown model on Claude Code", DEMO, *SET, "nope-model", *CL)
    refused("unknown escalation model", DEMO, *SET, "nope-model", "--escalation", *CL)
    refused("model named default", DEMO, *SET, "default", *CL)
    refused("inherit on Claude Code", DEMO, *SET, "inherit", *CL)
    refused("models and --reset together", DEMO, *SET, "opus", "--reset", *CL)
    refused("--surface without --host", DEMO, *SET, "opus", "--surface")
    pass  # the in-repository refusal runs from its working folder, under point 6
    (SURF / "chantier.yml").write_bytes(b"surface:\n  slots: 2\n")
    refused("both root files present", DEMO, *SET, "opus", *CL)
    (SURF / "chantier.yml").unlink()
    kept = ROOT.read_bytes()
    ROOT.write_bytes(b"hosts: [not, a, map\n")
    refused("root file not valid", DEMO, *SET, "opus", *CL)
    ROOT.write_bytes(kept)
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
    say("-- external surface, without --surface: the project's file")
    ch(DEMO, *SET, "sonnet", "--host", "claude")
    show(DEMO / "chantier.yaml")
    show(ROOT)
    (DEMO / "chantier.yaml").unlink()
    say("-- external surface, with --surface: the root file")
    ch(DEMO, *SET, "opus", *CL)
    show(ROOT)
    show(DEMO / "chantier.yaml")
    ROOT.unlink()
    say("-- in-repository, without --surface: the repository's root file (working folder r)")
    here(INREPO, *SET, "sonnet", "--host", "claude")
    show(INREPO / "chantier.yaml")
    say("-- in-repository, with --surface: refused (with --escalation and --reset too)")
    for extra in (["opus"], ["opus", "--escalation"], ["--reset"]):
        before = every_file()
        status = git("status", "--porcelain", "--untracked-files=all", cwd=INREPO)
        here(INREPO, *SET, *extra, *CL)
        same = git("status", "--porcelain", "--untracked-files=all", cwd=INREPO) == status
        say(f"  every file's bytes unchanged: {every_file() == before}; r git status unchanged: {same}")

    say("== a project's copy is dropped with --reset, and the surface root applies again (docs)")
    ch(DEMO, *SET, "opus", "sonnet", *CL)
    (DEMO / "chantier.yaml").write_bytes((HEAD + "        model: haiku\n").encode())
    ch(DEMO, *READ)
    ch(DEMO, *SET, "--reset", "--host", "claude")
    ch(DEMO, *READ)
    show(DEMO / "chantier.yaml")

    say("== another host, and the help text")
    ch(DEMO, *SET, "inherit", "--host", "t3code", "--surface")
    show(ROOT)
    ch(DEMO, "models", "--help")

    say("== left for the planning sync: the root file with one list")
    ROOT.unlink()
    (DEMO / "chantier.yaml").unlink(missing_ok=True)
    ch(DEMO, *SET, "opus", "sonnet", *CL)


def api(url: str, key: str, op: str, body: dict) -> tuple[int, dict]:
    request = urllib.request.Request(
        f"{url}/api/v1/call/{op}",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "X-Chantier-Board-Key": key},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as reply:
            return reply.status, json.loads(reply.read() or b"{}").get("data") or {}
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read() or b"{}")


def page(url: str, key: str) -> None:
    say("== D3: the board's Configuration page writes a role in the project's file, as before")
    status, listed = api(url, key, "board.get", {})
    found = [p["id"] for p in listed.get("projects", [])]
    say(f"board.get -> {status}, projects {found}")
    demo = "demo"  # a project's id is its folder under projects/
    show(ROOT)
    change = {"host": "claude", "role": "coder", "key": "model", "value": ["claude-haiku-5-5"]}
    status, body = api(url, key, "config.put", {"project": demo, "changes": [change]})
    say(f"config.put role -> {status}, lines {body.get('lines')}, journal ok {bool(body.get('journal'))}, error {body.get('error')}")
    show(DEMO / "chantier.yaml")
    show(ROOT)
    say("-- and the surface key still goes to the root file, its role list kept")
    _, view = api(url, key, "config.get", {"project": demo})
    base = view["surface"]["sha256"]
    status, body = api(url, key, "config.put", {"project": demo, "changes": [{"key": "surface.slots", "value": 3}], "base_sha256": base})
    say(f"config.put surface.slots -> {status}, lines {body.get('lines')}, error {body.get('error')}")
    show(ROOT)
    say("-- config.get on the other project reads the root's list")
    other = "other"
    status, view = api(url, key, "config.get", {"project": other})
    row = next(r for r in view["hosts"]["claude"]["roles"] if r["role"] == "coder")
    say(f"config.get other -> {status}, coder model layer {row['model']['layer']}, list {[m['id'] for m in row['model']['list']]}")


def after() -> None:
    say("== the planning sync published the root file to the bare remote")
    say("remote main log:\n" + git("-C", SCRATCH / "o.git", "log", "--oneline", "-5", "main"))
    say("remote main:chantier.yaml:\n" + git("-C", SCRATCH / "o.git", "show", "main:chantier.yaml"))
    say("local == remote: " + str(git("rev-parse", "main", cwd=SURF) == git("-C", SCRATCH / "o.git", "rev-parse", "main")))
    say("surface status: " + repr(git("status", "--porcelain", cwd=SURF)))


def stop(url: str, key: str) -> None:
    status, body = api(url, key, "board.stop", {})
    say(f"POST /api/v1/call/board.stop (X-Chantier-Board-Key: <key>) -> {status} {body}")


def gone(url: str) -> None:
    held = SURF / ".git" / "chantier" / "board.json"
    data = json.loads(held.read_text(encoding="utf-8")) if held.is_file() else {}
    say(f"board entry in the scratch surface's chantier/board.json: {'present' if data.get('board') else 'gone'}")
    try:
        urllib.request.urlopen(url, timeout=5)
        say("the address still answers")
    except urllib.error.HTTPError as error:
        say(f"the address still answers: {error.code}")
    except (urllib.error.URLError, OSError) as error:
        say(f"the address no longer answers: {type(error).__name__}")


def rootkeys() -> None:
    say("== D2: the root file as the configure card writes it for all projects (model, effort, context)")
    (DEMO / "chantier.yaml").unlink(missing_ok=True)
    ROOT.write_bytes(
        (HEAD + "        model: opus\n        effort: low\ncontext:\n  autocompact: 250000\n").encode()
    )
    show(ROOT)
    ch(OTHER, "playbook", "--host", "claude")


def clean() -> None:
    def writable(func, path, _exc):  # git's objects are read-only on Windows
        os.chmod(path, stat.S_IWRITE)
        func(path)

    shutil.rmtree(SCRATCH, onerror=writable)
    say(f"removed: {not SCRATCH.exists()}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    phases = (setup, nosync, board, flow, page, after, stop, gone, rootkeys, clean)
    {f.__name__: f for f in phases}[sys.argv[1]](*sys.argv[2:])
