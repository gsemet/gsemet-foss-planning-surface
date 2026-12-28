"""Verifier probe at the CR's head: the real CLI on throwaway surfaces under work/scratch.

Arguments: the worktree, the scratch folder, the output file. Every path in the output is masked.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

worktree, scratch, output = (Path(a).resolve() for a in sys.argv[1:4])
CLI = str(worktree / ".venv" / "Scripts" / "chantier.exe")
MARK = "s3cret"
HOST = "github.com/octocat/Hello-World"
lines: list[str] = []


def mask(text: str) -> str:
    home = str(Path.home())
    for form, to in (
        (str(scratch), "<scratch>"),
        (scratch.as_posix(), "<scratch>"),
        (str(worktree), "<worktree>"),
        (worktree.as_posix(), "<worktree>"),
        (home, "<home>"),
        (home.replace("\\", "/"), "<home>"),
    ):
        text = text.replace(form, to)
    return text.replace(Path.home().name, "<user>")


def say(text: str = "") -> None:
    lines.append(mask(text))


def run(*args: str, cwd: Path | None = None, env: dict[str, str] | None = None):
    base = {k: v for k, v in os.environ.items() if not k.startswith(("CHANTIER", "CLAUDE"))}
    base["CHANTIER_CONFIG_HOME"] = str(scratch / "config")
    base["PYTHONUTF8"] = "1"
    return subprocess.run(
        list(args),
        cwd=cwd or scratch,
        env={**base, **(env or {})},
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
        check=False,
    )


def surface(name: str) -> Path:
    root = scratch / name / "s"
    if (scratch / name).exists():
        shutil.rmtree(scratch / name, onexc=lambda f, p, e: (os.chmod(p, stat.S_IWRITE), f(p)))
    root.mkdir(parents=True)
    run("git", "init", "--quiet", "-b", "main", str(root))
    return root


def tree(root: Path) -> dict[str, str]:
    return {
        p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        if p.is_file()
        else ""
        for p in sorted(root.rglob("*"))
        if ".git" not in p.relative_to(root).parts
    }


def files_with_mark(root: Path, seeded: tuple[str, ...]) -> list[str]:
    return [
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file()
        and ".git" not in p.relative_to(root).parts
        and p.relative_to(root).as_posix() not in seeded
        and MARK.encode() in p.read_bytes()
    ]


def cli(project: Path, *args: str):
    return run(CLI, "--project", str(project), *args)


say("head " + run("git", "-C", str(worktree), "rev-parse", "HEAD").stdout.strip())

PASSWORDS = {
    "hash": f"pa#{MARK}",
    "question": f"pa?{MARK}",
    "slash": f"pa/{MARK}",
    "space": f"pa {MARK}",
    "at": f"pa@{MARK}",
    "plain": MARK,
    "all": f"p/a?b#{MARK}",
}
SHAPES = {
    "bare": "https://u:{p}@" + HOST,
    "link": "[octocat/Hello-World](https://u:{p}@" + HOST + ")",
    "backtick": "`https://u:{p}@" + HOST + "`",
    "ssh": "ssh://git:{p}@" + HOST,
    "noscheme": "git:{p}@github.com:octocat/Hello-World.git",
}


def bare_url(shape: str, password: str) -> str:
    return SHAPES[shape if shape in ("ssh", "noscheme") else "bare"].format(p=password)


n = 0
bad: list[str] = []
say()
say("===== A. a password on project.md's Remote: line: init, init --remote <clean>, preflight")
for shape, form in SHAPES.items():
    for key, password in PASSWORDS.items():
        n += 1
        root = surface(f"a{n}")
        project = root / "projects" / "Hello-World"
        project.mkdir(parents=True)
        seeded = "projects/Hello-World/project.md"
        (root / seeded).write_text(f"# h\n\n- Remote: {form.format(p=password)}\n", "utf-8")
        before = tree(root)
        first = cli(project, "init")
        unchanged = tree(root) == before
        second = cli(project, "init", "--remote", f"https://{HOST}")
        third = cli(project, "preflight")
        leaked = [
            label
            for label, p in (("init", first), ("init --remote", second), ("preflight", third))
            if MARK in p.stdout + p.stderr
        ]
        written = files_with_mark(root, (seeded,))
        say(
            f"- {shape}/{key}: init exit {first.returncode}, wrote nothing {unchanged}; "
            f"password printed by: {leaked or 'none'}; written elsewhere: {written or 'none'}"
        )
        if leaked or written or first.returncode == 0 or not unchanged:
            bad.append(f"A {shape}/{key}")
            for label, p in (("init", first), ("init --remote", second), ("preflight", third)):
                say(f"    {label}: " + " | ".join((p.stdout + p.stderr).strip().splitlines())[:1500])
        if shape == "bare" and key == "hash":
            say("    init said: " + (first.stdout + first.stderr).strip())
            say(
                "    init --remote differs: "
                + " | ".join(x for x in second.stdout.splitlines() if x.startswith("differs"))
            )
            say(
                "    preflight P8: "
                + " | ".join(x for x in third.stdout.splitlines() if x.startswith("P8"))
            )

say()
say("===== B. --remote with a password: refused, nothing written, not repeated")
for shape in ("bare", "ssh", "noscheme"):
    for key, password in PASSWORDS.items():
        n += 1
        root = surface(f"b{n}")
        project = root / "projects" / "Hello-World"
        before = tree(root)
        p = cli(project, "init", "--remote", bare_url(shape, password))
        unchanged = tree(root) == before
        printed = MARK in p.stdout + p.stderr
        say(f"- {shape}/{key}: exit {p.returncode}, wrote nothing {unchanged}, printed {printed}")
        if printed or p.returncode == 0 or not unchanged:
            bad.append(f"B {shape}/{key}")
            say("    " + " | ".join((p.stdout + p.stderr).strip().splitlines())[:1500])
        if shape == "bare" and key == "slash":
            say("    said: " + (p.stdout + p.stderr).strip())

say()
say("===== C. a clone's origin with a password (checkout.yml -> .repo)")
for shape in ("bare", "ssh", "noscheme"):
    for key, password in PASSWORDS.items():
        n += 1
        root = surface(f"c{n}")
        project = root / "projects" / "Hello-World"
        project.mkdir(parents=True)
        (project / "checkout.yml").write_text("repo: .repo\n", "utf-8")
        clone = project / ".repo"
        run("git", "init", "--quiet", str(clone))
        run("git", "-C", str(clone), "remote", "add", "origin", bare_url(shape, password))
        before = tree(project.parent)
        p = cli(project, "init")
        unchanged = tree(project.parent) == before
        printed = MARK in p.stdout + p.stderr
        say(f"- {shape}/{key}: exit {p.returncode}, wrote nothing {unchanged}, printed {printed}")
        if printed or p.returncode == 0 or not unchanged:
            bad.append(f"C {shape}/{key}")
            say("    " + " | ".join((p.stdout + p.stderr).strip().splitlines())[:1500])

say()
say("===== D. a password in the surface's origin: not in the proposed planning line")
for key, password in PASSWORDS.items():
    n += 1
    root = surface(f"d{n}")
    run("git", "-C", str(root), "remote", "add", "origin", f"https://u:{password}@github.com/a/plan.git")
    p = cli(root / "projects" / "demo", "init")
    proposed = [x for x in p.stdout.splitlines() if "- planning:" in x]
    printed = MARK in p.stdout + p.stderr
    say(f"- {key}: exit {p.returncode}, printed {printed}; {' '.join(proposed)}")
    if printed or files_with_mark(root, ()):
        bad.append(f"D {key}")

say()
say("===== E. no false refusal; prose and URLs without a password stay as written")
for i, url in enumerate(
    (
        "git@github.com:octocat/Hello-World.git",
        "ssh://git@github.com/octocat/Hello-World",
        "https://github.com/octocat/Hello-World",
        "ssh://git@github.com:22/octocat/Hello-World",
    )
):
    root = surface(f"e{i}")
    p = cli(root / "projects" / "Hello-World", "init", "--remote", url)
    md = root / "projects" / "Hello-World" / "project.md"
    got = [x for x in md.read_text("utf-8").splitlines() if "Remote:" in x] if md.is_file() else []
    say(f"- --remote {url}: exit {p.returncode}; project.md {got}")
    if p.returncode != 0 or url not in " ".join(got):
        bad.append(f"E {url}")
root = surface("eprose")
project = root / "projects" / "demo"
project.mkdir(parents=True)
prose = "see https://github.com and mail me@x.org"
(project / "project.md").write_text(f"# d\n\n- Remote: https://x.org:8 {prose}\n", "utf-8")
p = cli(project, "init", "--remote", "https://github.com/octocat/Hello-World")
said = [x for x in p.stdout.splitlines() if x.startswith("differs")]
say(f"- prose on the Remote: line: exit {p.returncode}; {said}")
if p.returncode != 0 or not any(prose in x for x in said):
    bad.append("E prose")

say()
say("===== F. the other C9 refusals and the accepted bare root")


def refused(label: str, root: Path, project: Path, *args: str, expect: bool = True) -> None:
    before = tree(root)
    p = run(CLI, "--project", str(project), *args)
    unchanged = tree(root) == before
    say(f"- {label}: exit {p.returncode}, unchanged {unchanged}")
    say("    " + " | ".join((p.stdout + p.stderr).strip().splitlines())[:400])
    if expect and (p.returncode == 0 or not unchanged):
        bad.append(f"F {label}")


root = surface("f")
refused("other/x", root, root / "other" / "x", "init")
refused("projects/a/b", root, root / "projects" / "a" / "b", "init")
refused("name .hid", root, root / "projects" / ".hid", "init")
refused("name -x", root, root / "projects" / "-x", "init")
refused("name with a space", root, root / "projects" / "a b", "init")
refused("the surface root", root, root, "init")
refused("another command, missing folder", root, root / "projects" / "nope", "validate")
run("git", "-C", str(root), "-c", "user.name=v", "-c", "user.email=v@x", "commit", "--quiet",
    "--allow-empty", "-m", "i")
linked = root.parent / "wt"
run("git", "-C", str(root), "worktree", "add", "--quiet", "-b", "wt", str(linked))
refused("linked worktree", linked, linked / "projects" / "x", "init")
code = surface("fcode")
(code / ".agents" / "changes").mkdir(parents=True)
refused("root with .agents/changes/", code, code / "projects" / "x", "init")
plain = scratch / "fplain"
if not plain.exists():
    run("git", "init", "--quiet", "-b", "main", str(plain))
    (plain / ".agents" / "changes").mkdir(parents=True)
refused("--remote with no surface", plain, plain, "init", "--remote", "https://github.com/a/b")
bare_root = surface("fbare")
p = cli(bare_root / "projects" / "demo", "init")
say(f"- root with neither: exit {p.returncode}; {p.stdout.splitlines()[:1]}")
if p.returncode != 0 or "taken as the planning surface" not in p.stdout:
    bad.append("F bare root")

say()
say(f"cases not as expected: {bad or 'none'}")
output.write_text("\n".join(lines) + "\n", "utf-8", newline="\n")
print("\n".join(lines))
