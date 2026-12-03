"""CR-568 verifier: run the evidence plan by the real flow, in a throwaway uv cache and clones.

Usage: python -I ev.py <repository to clone> <head sha> <base sha> <case>...
Everything is made beside this file. Logs are written with placeholders for the folders.
"""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import stat
import subprocess
import sys
import zipfile
from pathlib import Path

V = Path(__file__).resolve().parent
SOURCE_REPO, HEAD, BASE = sys.argv[1], sys.argv[2], sys.argv[3]
CASES_ASKED = sys.argv[4:]
EDITED = "skills/chantier/scripts/cli/src/chantier/commands/help.py"
DROPPED = {"PYTHONPATH", "CHANTIER_SKILL_DIR", "VIRTUAL_ENV", "UV_OFFLINE",
           "UV_PROJECT_ENVIRONMENT"}
ENV = {k: v for k, v in os.environ.items() if k.upper() not in DROPPED}
ENV["UV_CACHE_DIR"] = str(V / "u")
ENV["UV_TOOL_DIR"] = str(V / "td")
ENV["PYTHONUTF8"] = "1"
HOME = Path.home()
USER = HOME.name
LOG: list[str] = []


def clean(text: str) -> str:
    """No folder of this machine and no username, in any slash form."""
    sep = r"(?:\\\\\\\\|\\\\|\\|/|%5C|%2F)"

    def pattern(path: Path) -> str:
        parts = [p for p in re.split(r"[\\/]", str(path)) if p]
        drive = parts[0].rstrip(":")
        head = rf"(?:{drive}(?::|%3A)|/{drive.lower()})"
        return head + "".join(sep + re.escape(p) for p in parts[1:])

    text = re.sub(pattern(V), "<v>", text, flags=re.I)
    text = re.sub(pattern(HOME), "<home>", text, flags=re.I)
    return re.sub(re.escape(USER), "<user>", text, flags=re.I)


def say(line: str = "") -> None:
    line = clean(line)
    LOG.append(line)
    sys.stdout.buffer.write((line + "\n").encode("utf-8", "replace"))
    sys.stdout.flush()


def run(*args: str, cwd: Path = V, lines: int = 3, err_lines: int = 0, show: bool = True,
        extra: dict[str, str] | None = None) -> tuple[int, str, str]:
    p = subprocess.run(args, cwd=cwd, env=ENV | (extra or {}), capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if show:
        say(f"$ {' '.join(args)}")
        for ln in p.stdout.strip().splitlines()[:lines]:
            say(f"  {ln}")
        err = p.stderr.strip().splitlines()
        for ln in err[-err_lines:] if err_lines else []:
            say(f"  [stderr] {ln}")
        say(f"  -> exit {p.returncode}")
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def rmtree(path: Path) -> None:
    def retry(fn, p, _exc):
        os.chmod(p, stat.S_IWRITE)
        fn(p)

    if path.exists():
        shutil.rmtree(path, onexc=retry)


def clone(name: str, sha: str) -> Path:
    path = V / name
    rmtree(path)
    for args in (("git", "clone", "--quiet", SOURCE_REPO, str(path)),
                 ("git", "-C", str(path), "checkout", "--quiet", "--detach", sha)):
        code, _, err = run(*args, show=False)
        if code:
            raise SystemExit(clean(f"{args}: exit {code}: {err}"))
    say(f"(clone <v>/{name} at {sha[:8]})")
    return path


def copy_without_git(source: Path, name: str) -> Path:
    path = V / name
    rmtree(path)
    shutil.copytree(source, path, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__"))
    say(f"(copy <v>/{name} of <v>/{source.name}, .git there: {(path / '.git').exists()})")
    return path


def edit(source: Path, marker: str) -> None:
    file = source / EDITED
    data = file.read_bytes().decode("utf-8")
    text, found = re.subn(r'f"topics[^:"]*: \{len', f'f"topics {marker}: {{len', data)
    assert found == 1, found
    file.write_bytes(text.encode("utf-8"))
    say(f"# edit the line `help` prints in <v>/{source.name}: 'topics {marker}:' (no version change)")


def helps(source: Path, *uvx: str) -> str:
    code, out, err = run("uvx", *uvx, "--from", source.as_posix(), "chantier", "--skill",
                         (source / "skills" / "chantier").as_posix(), "help", lines=1)
    if code:
        say(f"  [stderr] {err[-600:]}")
    return out.splitlines()[0] if code == 0 and out else f"exit {code}"


def expect(label: str, ok: bool) -> None:
    say(f"** {'PASS' if ok else 'FAIL'}: {label}")


PROBE = ("import chantier, pathlib; p = pathlib.Path(chantier.__file__).resolve(); "
         "print(p.parent.as_posix())")


def pth_files(source: Path) -> None:
    """The `.pth` file the build installed, from inside the build's own environment."""
    code = ("import sys, pathlib\n"
            "for d in sys.path:\n"
            "    for f in pathlib.Path(d).glob('_chantier_checkout.pth'):\n"
            "        b = f.read_bytes(); print('ascii:', b.isascii(), '|', b.decode().strip())\n"
            "print('python', sys.version.split()[0])")
    run("uvx", "--from", source.as_posix(), "python", "-c", code, lines=4)


def case_before_after() -> None:
    say("## 1. Before: base, steps 1-3")
    b = clone("b", BASE)
    first = helps(b)
    edit(b, "one")
    second = helps(b)
    expect("base serves the OLD line after the edit",
           first.startswith("topics: ") and second == first)

    say()
    say("## 1. After: head, steps 1-3")
    a = clone("a", HEAD)
    first = helps(a)
    edit(a, "one")
    second = helps(a)
    expect("head serves the NEW line after the edit",
           first.startswith("topics: ") and second.startswith("topics one: "))

    say()
    say("## 1. After: head, dev sync, further edit, dev check, git status")
    c1, _, _ = run("uv", "sync", "--locked", "--project", a.as_posix(), err_lines=3)
    edit(a, "twice")
    c2, _, _ = run("uv", "sync", "--locked", "--check", "--project", a.as_posix(), err_lines=3)
    third = helps(a)
    _, status, _ = run("git", "-C", a.as_posix(), "status", "--short", lines=10)
    expect("sync 0, check 0, uvx prints the newest line",
           c1 == 0 and c2 == 0 and third.startswith("topics twice: "))
    expect("git status lists only the edited file", status.strip() == f"M {EDITED}")
    c3, _, _ = run("uv", "lock", "--check", "--project", a.as_posix(), err_lines=2)
    expect("uv lock --check green", c3 == 0)
    pth_files(a)
    caches = sorted((a / "skills/chantier/scripts/cli/src/chantier").rglob("__pycache__"))
    say(f"__pycache__ folders in the checkout's source: {len(caches)}")

    say()
    say("## Build identity: plugin-mode run and dev run of one checkout")
    _, plugin, _ = run("uvx", "--from", a.as_posix(), "python", "-c",
                       "from chantier.hub import state; print(state.build_source())")
    _, dev, _ = run("uv", "run", "--no-sync", "--project", a.as_posix(), "python", "-c",
                    "from chantier.hub import state; print(state.build_source())")
    expect("same build source", plugin == dev and plugin.endswith("cli/src/chantier"))

    say()
    say("## The dev mode's editable install, base and head")
    run("uv", "sync", "--locked", "--project", b.as_posix(), err_lines=1)
    for tree in (b, a):
        for f in sorted((tree / ".venv").rglob("*.pth")):
            if "chantier" in f.name:
                say(f"<v>/{tree.name}: {f.name}: {f.read_text(encoding='utf-8').strip()}")


def wheel(source: Path, out: str, *flags: str) -> dict[str, str]:
    folder = V / out
    rmtree(folder)
    code, _, err = run("uv", "build", *flags, source.as_posix(), "--out-dir",
                       folder.as_posix(), err_lines=3)
    if code:
        say(err[-1500:])
        return {}
    path = next(folder.glob("*.whl"))
    with zipfile.ZipFile(path) as z:
        return {n: hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist()}


def compare(label: str, one: dict[str, str], two: dict[str, str]) -> None:
    keep = lambda d: {k: v for k, v in d.items() if not k.endswith("/RECORD")}
    x, y = keep(one), keep(two)
    only_x, only_y = sorted(set(x) - set(y)), sorted(set(y) - set(x))
    differ = sorted(k for k in set(x) & set(y) if x[k] != y[k])
    pth = [n for n in (*one, *two) if n.endswith(".pth")]
    say(f"{label}: {len(one)} and {len(two)} files; only first {only_x[:5]}; only second "
        f"{only_y[:5]}; differing (RECORD aside) {differ[:5]}; .pth files {pth}")
    expect(label, bool(x) and not only_x and not only_y and not differ and not pth)


def case_wheels() -> None:
    say("## 2. Wheels (`uv build --wheel`)")
    f, g = clone("f", HEAD), clone("g", BASE)
    hn, bn = copy_without_git(f, "hn"), copy_without_git(g, "bn")
    head_copy, base_copy = wheel(hn, "wh", "--wheel"), wheel(bn, "wb", "--wheel")
    compare("head with no .git vs base with no .git", head_copy, base_copy)
    compare("head with no .git vs base clone with .git", head_copy, wheel(g, "wg", "--wheel"))
    say("sample: " + ", ".join(sorted(head_copy)[:4]) + " ...")
    say(f"web client files: {sum('/clients/web/' in n for n in head_copy)}; "
        f"role/pyc check: {sum(n.endswith('.pyc') for n in head_copy)} .pyc")
    run(sys.executable, "-m", "compileall", "-q",
        (hn / "skills/chantier/scripts/cli/src/chantier").as_posix(), show=False)
    pycs = len(list((hn / "skills").rglob("*.pyc")))
    again = wheel(hn, "wh2", "--wheel")
    say(f"after compileall in the copy ({pycs} .pyc on disk): .pyc in the wheel: "
        f"{sum(n.endswith('.pyc') for n in again)}")
    expect("no bytecode copied", pycs > 0 and not any(n.endswith(".pyc") for n in again))
    checkout = wheel(f, "wf", "--wheel")
    say("wheel of a git checkout: " + ", ".join(sorted(checkout)))
    expect("a wheel built directly from a checkout holds only the path",
           [n for n in checkout if ".dist-info/" not in n] == ["_chantier_checkout.pth"])
    say("(`uv build` with no flag: sdist, then the wheel from the unpacked sdist)")
    compare("`uv build` of the checkout (wheel via sdist) vs copy wheel", wheel(f, "ws"),
            head_copy)


def case_worktree() -> None:
    say("## 3a. A linked worktree (of a throwaway clone)")
    c = clone("c", HEAD)
    w = V / "w"
    rmtree(w)
    run("git", "-C", c.as_posix(), "worktree", "add", "--quiet", "--detach", w.as_posix(), HEAD)
    say(f".git in the worktree is a file: {(w / '.git').is_file()}")
    first = helps(w)
    edit(w, "one")
    second = helps(w)
    expect("the linked worktree serves its edit",
           first.startswith("topics: ") and second.startswith("topics one: "))
    pth_files(w)
    run("git", "-C", c.as_posix(), "worktree", "remove", "--force", w.as_posix())


def case_accent() -> None:
    say("## 3b. A path with a space and an accent")
    e = clone("é c", HEAD)
    first = helps(e)
    edit(e, "one")
    second = helps(e)
    expect("serves its edit", first.startswith("topics: ") and second.startswith("topics one: "))
    pth_files(e)
    say("(the same with Python 3.11)")
    third = helps(e, "--python", "3.11")
    edit(e, "twice")
    fourth = helps(e, "--python", "3.11")
    expect("serves its edit on 3.11",
           third.startswith("topics one: ") and fourth.startswith("topics twice: "))


def case_side_by_side() -> None:
    say("## 3c. Two checkouts side by side")
    one, two = clone("x", HEAD), clone("y", HEAD)
    helps(one), helps(two)
    edit(one, "first")
    edit(two, "second")
    x, y = helps(one), helps(two)
    again = helps(one)
    expect("each serves its own code", x.startswith("topics first: ")
           and y.startswith("topics second: ") and again == x)
    for tree in (one, two):
        run("uvx", "--from", tree.as_posix(), "python", "-c", PROBE)


def case_transition() -> None:
    say("## 3d. Transition: a stale build of the base, then the same clone at the head")
    t = clone("t", BASE)
    first = helps(t)
    edit(t, "one")
    stale = helps(t)
    expect("stale on the base", stale == first)
    run("uv", "sync", "--locked", "--project", t.as_posix(), err_lines=1)
    run("git", "-C", t.as_posix(), "checkout", "--quiet", "--detach", HEAD)
    run("git", "-C", t.as_posix(), "status", "--short")
    c1, _, _ = run("uv", "sync", "--locked", "--check", "--project", t.as_posix(), err_lines=4)
    c2, _, _ = run("uv", "sync", "--locked", "--project", t.as_posix(), err_lines=3)
    c3, _, _ = run("uv", "sync", "--locked", "--check", "--project", t.as_posix(), err_lines=1)
    expect("the dev check says outdated once, then green", (c1, c2, c3) == (1, 0, 0))
    new = helps(t)
    edit(t, "twice")
    newer = helps(t)
    expect("the stale build is replaced at the next call, then follows edits",
           new.startswith("topics one: ") and newer.startswith("topics twice: "))
    say("(back to the base: a commit older than the change builds a copy again)")
    run("git", "-C", t.as_posix(), "checkout", "--quiet", "--detach", BASE)
    back = helps(t)
    edit(t, "thrice!")
    held = helps(t)
    expect("copy again at the older commit",
           back.startswith("topics twice: ") and held == back)


def case_dependency() -> None:
    say("## 3e. An added dependency")
    d = clone("d", HEAD)
    helps(d)
    probe = "import six, pathlib; print('six', six.__version__)"
    c1, _, _ = run("uvx", "--from", d.as_posix(), "python", "-c", probe, err_lines=1)
    project = d / "pyproject.toml"
    text = project.read_bytes().decode("utf-8")
    new = text.replace('"pydantic==2.14.3",', '"pydantic==2.14.3",\n    "six==1.17.0",', 1)
    assert new != text
    project.write_bytes(new.encode("utf-8"))
    say('# add "six==1.17.0" to the dependencies in <v>/d/pyproject.toml (no version change)')
    c2, out, _ = run("uvx", "--from", d.as_posix(), "python", "-c", probe, err_lines=3)
    edit(d, "one")
    line = helps(d)
    expect("rebuilt, the dependency installed, edits still served",
           c1 != 0 and c2 == 0 and out == "six 1.17.0" and line.startswith("topics one: "))


def case_copy_and_git() -> None:
    say("## 4. A copy with no .git stays stale")
    src = clone("k", HEAD)
    n = copy_without_git(src, "n")
    first = helps(n)
    edit(n, "one")
    second = helps(n)
    expect("the copy prints the old line", first.startswith("topics: ") and second == first)

    code = ("import chantier, pathlib; s = pathlib.Path(chantier.__file__).parents[1]; "
            "print(s.name); print('pth', len(list(s.glob('_chantier_checkout.pth'))))")
    say()
    say("## 4. git+file://<clone>@<full sha>")
    c, out, _ = run("uvx", "--from", f"git+{src.as_uri()}@{HEAD}", "python", "-c", code,
                    err_lines=2)
    expect("package copy in site-packages, no .pth", c == 0 and out.split() ==
           ["site-packages", "pth", "0"])
    say()
    say("## git+https://github.com/gsemet/chantier@<head>")
    c, out, _ = run("uvx", "--from", f"git+https://github.com/gsemet/chantier@{HEAD}", "python",
                    "-c", code, err_lines=2)
    expect("package copy in site-packages, no .pth", c == 0 and out.split() ==
           ["site-packages", "pth", "0"])
    say(f"CACHEDIR.TAG at the throwaway cache's root: {(V / 'u' / 'CACHEDIR.TAG').exists()}")
    checkouts = list((V / "u").glob("git-v*/checkouts/*/*"))
    say(f"git checkouts inside the cache: {len(checkouts)}, each holding .git: "
        f"{all((p / '.git').exists() for p in checkouts)}")


def case_gone() -> None:
    say("## The pointed folder gone: it fails to import, no older copy runs")
    m = clone("m", HEAD)
    helps(m)
    (m / "skills/chantier/scripts/cli/src").rename(m / "skills/chantier/scripts/cli/src-moved")
    say("# rename the clone's source folder")
    c, _, _ = run("uvx", "--from", m.as_posix(), "chantier", "help", err_lines=1)
    expect("fails", c != 0)


def case_warnings() -> None:
    say("## stderr of a cached call (the .pth import line)")
    a = V / "x"
    for args in ((), ("--python", "3.15")):
        helps(a, *args)
        _, _, err = run("uvx", *args, "--from", a.as_posix(), "chantier", "--skill",
                        (a / "skills" / "chantier").as_posix(), "help", show=False)
        say(f"  uvx {' '.join(args)}: stderr of the second call: {err[-800:]!r}")


CASES = {
    "before_after": case_before_after,
    "wheels": case_wheels,
    "worktree": case_worktree,
    "accent": case_accent,
    "side_by_side": case_side_by_side,
    "transition": case_transition,
    "dependency": case_dependency,
    "copy_and_git": case_copy_and_git,
    "gone": case_gone,
    "warnings": case_warnings,
}

for name in CASES_ASKED:
    start = len(LOG)
    run("uv", "--version", show=name == "before_after")
    CASES[name]()
    say()
    (V / f"{name}.log").write_bytes(("\n".join(LOG[start:]) + "\n").encode("utf-8"))
