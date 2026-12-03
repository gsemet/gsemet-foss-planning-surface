"""CR-568 verifier, supplementary pass: the two items the first pass could not capture.

Usage: python -I ev3.py <throwaway folder> <repository to clone> <head sha> <case>...
Cases: accent, git. Long paths are allowed to git by GIT_CONFIG_* in the child processes'
environment only; no git config is written. Logs hold placeholders for this machine's folders.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

V = Path(sys.argv[1])
SOURCE_REPO, HEAD = sys.argv[2], sys.argv[3]
CASES_ASKED = sys.argv[4:]
NOTES = Path(__file__).resolve().parent
PKG = "skills/chantier/scripts/cli/src/chantier"
EDITED = f"{PKG}/commands/help.py"
DROPPED = {"PYTHONPATH", "CHANTIER_SKILL_DIR", "VIRTUAL_ENV", "UV_OFFLINE",
           "UV_PROJECT_ENVIRONMENT"}
ENV = {k: v for k, v in os.environ.items()
       if k.upper() not in DROPPED and not k.upper().startswith("GIT_CONFIG")}
LONGPATHS = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "core.longpaths",
             "GIT_CONFIG_VALUE_0": "true"}
ENV |= LONGPATHS
ENV["UV_CACHE_DIR"] = str(V / "u")
ENV["UV_TOOL_DIR"] = str(V / "td")
ENV["PYTHONUTF8"] = "1"
HOME = Path.home()
LOG: list[str] = []


def clean(text: str) -> str:
    """No folder of this machine and no username, in any slash form."""
    sep = r"(?:\\\\\\\\|\\\\|\\|/|%5C|%2F)"

    def pattern(path: str) -> str:
        parts = [p for p in re.split(r"[\\/]", path) if p]
        drive = parts[0].rstrip(":")
        head = rf"(?:{drive}(?::|%3A)|/{drive.lower()})"
        return head + "".join(sep + re.escape(p) for p in parts[1:])

    text = re.sub(pattern(str(V)), "<w>", text, flags=re.I)
    text = re.sub(pattern(SOURCE_REPO), "<worktree>", text, flags=re.I)
    text = re.sub(pattern(str(HOME)), "<home>", text, flags=re.I)
    return re.sub(re.escape(HOME.name), "<user>", text, flags=re.I)


def say(line: str = "") -> None:
    line = clean(line)
    LOG.append(line)
    sys.stdout.buffer.write((line + "\n").encode("utf-8", "replace"))
    sys.stdout.flush()


def run(*args: str, lines: int = 3, err_lines: int = 0, show: bool = True) -> tuple[int, str, str]:
    p = subprocess.run(args, env=ENV, capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if show:
        say(f"$ {' '.join(args)}")
        for ln in p.stdout.strip().splitlines()[:lines]:
            say(f"  {clean(ln)[:300]}")
        err = p.stderr.strip().splitlines()
        for ln in err[-err_lines:] if err_lines else []:
            say(f"  [stderr] {ln}")
        say(f"  -> exit {p.returncode}")
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def expect(label: str, ok: bool) -> None:
    say(f"** {'PASS' if ok else 'FAIL'}: {label}")


def clone(name: str) -> Path:
    path = V / name
    assert not path.exists(), path
    for args in (("git", "clone", "--quiet", SOURCE_REPO, str(path)),
                 ("git", "-C", str(path), "checkout", "--quiet", "--detach", HEAD)):
        code, _, err = run(*args)
        if code:
            say(err[-2000:])
            raise SystemExit(1)
    code, out, _ = run("git", "-C", str(path), "rev-parse", "HEAD")
    expect(f"clone <w>/{name} is at the head, checkout complete",
           out == HEAD and not run("git", "-C", str(path), "status", "--short")[1])
    return path


def edit(source: Path, marker: str) -> None:
    file = source / EDITED
    data = file.read_bytes().decode("utf-8")
    text, found = re.subn(r'f"topics[^:"]*: \{len', f'f"topics {marker}: {{len', data)
    assert found == 1, found
    file.write_bytes(text.encode("utf-8"))
    say(f"# edit the line `help` prints in <w>/{source.name}: 'topics {marker}:' (no version change)")


def helps(source: Path, *uvx: str) -> str:
    code, out, err = run("uvx", *uvx, "--from", source.as_posix(), "chantier", "--skill",
                         (source / "skills" / "chantier").as_posix(), "help", lines=1)
    if code:
        say(f"  [stderr] {err[-1200:]}")
    return out.splitlines()[0] if code == 0 and out else f"exit {code}"


def case_accent() -> None:
    say("## A path with a space and an accent")
    e = clone("é c")
    first = helps(e)
    edit(e, "one")
    second = helps(e)
    expect("serves its edit", first.startswith("topics: ") and second.startswith("topics one: "))
    code = ("import sys, pathlib, chantier\n"
            "print('chantier from', pathlib.Path(chantier.__file__).resolve().parent.as_posix())\n"
            "for d in sys.path:\n"
            "    for f in pathlib.Path(d).glob('_chantier_checkout.pth'):\n"
            "        b = f.read_bytes(); print('ascii:', b.isascii(), '|', b.decode().strip())\n"
            "print('python', sys.version.split()[0])")
    _, out, _ = run("uvx", "--from", e.as_posix(), "python", "-c", code, lines=4)
    expect("the package is imported from this checkout, by an ASCII .pth",
           f"chantier from {(e / PKG).resolve().as_posix()}" in out and "ascii: True" in out)
    say("# the same with Python 3.11")
    third = helps(e, "--python", "3.11")
    edit(e, "twice")
    fourth = helps(e, "--python", "3.11")
    expect("serves its edit on 3.11",
           third.startswith("topics one: ") and fourth.startswith("topics twice: "))
    _, status, _ = run("git", "-C", e.as_posix(), "status", "--short", lines=10)
    expect("only the edited source file changed (no version change)", status == f"M {EDITED}")


PROBE = ("import sys, pathlib, chantier\n"
         "p = pathlib.Path(chantier.__file__).resolve().parent\n"
         "print('in', p.parent.name)\n"
         "print('checkout_pth', sum(len(list(pathlib.Path(d).glob('_chantier_checkout.pth')))"
         " for d in sys.path if d))\n"
         "print('files', sum(f.is_file() and '__pycache__' not in f.parts"
         " for f in p.rglob('*')))")


def case_git() -> None:
    k = clone("k")
    _, tracked, _ = run("git", "-C", k.as_posix(), "ls-files", PKG, show=False)
    count = len(tracked.splitlines())
    say(f"files git tracks under {PKG} at the head: {count}")
    for label, source in (("git+file://<clone>@<head>", f"git+{k.as_uri()}@{HEAD}"),
                          ("git+https://github.com/gsemet/chantier@<head>",
                           f"git+https://github.com/gsemet/chantier@{HEAD}")):
        say()
        say(f"## {label}")
        code, out, err = run("uvx", "--from", source, "python", "-c", PROBE, lines=4,
                             err_lines=4)
        if code:
            say(err[-2000:])
        expect("package copy in site-packages, no _chantier_checkout.pth",
               code == 0 and out.splitlines() ==
               ["in site-packages", "checkout_pth 0", f"files {count}"])
        code, out, err = run("uvx", "--from", source, "chantier", "help", lines=1)
        if code:
            say(err[-1200:])
        expect("that build runs `help`", code == 0 and out.startswith("topics: "))
    say()
    say(f"CACHEDIR.TAG at the throwaway cache's root: {(V / 'u' / 'CACHEDIR.TAG').exists()}")
    checkouts = list((V / "u").glob("git-v*/checkouts/*/*"))
    say(f"git checkouts inside the cache: {len(checkouts)}, each holding .git: "
        f"{bool(checkouts) and all((p / '.git').exists() for p in checkouts)}")


CASES = {"accent": case_accent, "git": case_git}

for name in CASES_ASKED:
    start = len(LOG)
    say("environment of every child process: " +
        " ".join(f"{k}={v}" for k, v in LONGPATHS.items()) + " UV_CACHE_DIR=<w>/u")
    run("uv", "--version")
    CASES[name]()
    say()
    (NOTES / f"supp_{name}.log").write_bytes(("\n".join(LOG[start:]) + "\n").encode("utf-8"))
