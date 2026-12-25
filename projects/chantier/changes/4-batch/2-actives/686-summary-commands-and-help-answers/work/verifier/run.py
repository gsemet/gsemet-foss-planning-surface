"""Verifier's run of the head CLI (the worktree's venv entry point), one subprocess per call."""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXE = shutil.which("chantier", path=str(Path(sys.executable).parent))
BASE_CLI = [sys.executable, str(HERE / "base_cli.py")]


def env(columns="100", **extra):
    out = {k: v for k, v in os.environ.items() if not k.startswith("CHANTIER")}
    out.update(COLUMNS=columns, CHANTIER_CONFIG_HOME=str(HERE / "cfg"), PYTHONUTF8="1")
    out["GIT_CEILING_DIRECTORIES"] = str(HERE)
    out.update(extra)
    return out


def run(*argv, cli=None, cwd=None, columns="100"):
    p = subprocess.run(
        [*(cli or [EXE]), *argv],
        cwd=cwd or HERE / "np",
        env=env(columns),
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=120,
    )
    return p.returncode, p.stdout, p.stderr


def show(label, *argv, full=False, **kw):
    code, out, err = run(*argv, **kw)
    lines = out.splitlines()
    print(f"$ [{label}] chantier {' '.join(argv)}\nexit {code}; stdout {len(lines)} lines")
    if full or len(lines) <= 8:
        print(out, end="")
    else:
        print("\n".join([*lines[:3], f"... ({len(lines) - 6} lines) ...", *lines[-3:]]))
    print(f"stderr: {err.rstrip() or '(empty)'}\n")
    return code, out, err


def snapshot():
    return sorted(
        (str(p.relative_to(HERE)), p.stat().st_size if p.is_file() else -1)
        for root in ("np", "cfg")
        for p in (HERE / root).rglob("*")
    )


def check(name, ok):
    print(f"CHECK {'ok  ' if ok else 'FAIL'} {name}")


def main():
    print("cli:", Path(EXE).relative_to(HERE.anchor).parts[-4:])
    before = snapshot()

    print("\n=== C2")
    _, lease, _ = show("head", "help", "lease")
    code, out, err = show("head", "help", "lease", "nope", "leese", full=False)
    line = (
        "no topic or command: nope, leese (did you mean lease?); help lists the topics, "
        "chantier --help the commands\n"
    )
    check("C2 exit 0, lease topic exactly, then the one line, stderr empty",
          code == 0 and out == lease + line and err == "")

    print("=== C3")
    for name in ("summary", "abandon", "restore"):
        for width in ("60", "100", "160"):
            c1, own, _ = run(name, "--help", columns=width)
            code, out, err = run("help", name, columns=width)
            check(
                f"C3 help {name} width {width}: header + `{name} --help` byte for byte",
                c1 == code == 0 and err == ""
                and out == f"command {name}: chantier {name} --help\n" + own,
            )
    show("head", "help", "summary", full=True)
    show("head", "help", "abandon", full=True)

    print("=== C3 sweep: every name the root parser accepts")
    from chantier.cli import _parser
    from chantier.commands.help import load_topics

    names = list(next(
        a for a in _parser()._actions if isinstance(a, argparse._SubParsersAction)
    ).choices)
    topics = load_topics()
    both = [n for n in names if n in topics]
    only = [n for n in names if n not in topics]
    bad = []
    for n in only:
        _, own, _ = run(n, "--help")
        code, out, err = run("help", n)
        if not (code == 0 and err == "" and out == f"command {n}: chantier {n} --help\n" + own):
            bad.append(n)
    print(f"names {len(names)}: command only {len(only)}: {' '.join(only)}")
    check(f"C3 all {len(only)} command-only names answer as `<name> --help`; differing: {bad}", not bad)

    print("\n=== C6 / D3")
    print(f"both topic and command ({len(both)}): {' '.join(both)}")
    wrong = [n for n in both if not (run("help", n)[1].startswith(f"topic {n}: "))]
    check(f"C6 each of them prints the topic; wrong: {wrong}", not wrong)
    code, out, err = show("head", "help", "lease")
    check("C6 lease: topic, no `command lease:` header",
          out.startswith("topic lease: ") and "command lease: " not in out)

    print("=== C4")
    for host in ("t3code", "claude", "copilot"):
        _, ci, _ = run("help", "ci", "--host", host)
        _, own, _ = run("host", "--help")
        code, out, err = run("help", "ci", "host", "end-turn-background", "--host", host)
        tail = (
            "no topic or command: end-turn-background; help lists the topics, chantier --help "
            "the commands\n"
        )
        check(f"C4 --host {host}: ci topic + host --help + unknown line, in order, exit 0",
              code == 0 and err == "" and out == ci + "command host: chantier host --help\n" + own + tail)
    show("head", "help", "ci", "host", "end-turn-background", "--host", "t3code", full=True)

    print("=== C5")
    code, out, err = show("head", "help", "leas")
    check("C5 leas: exit 2, no stdout, near lease",
          code == 2 and out == "" and err.startswith("error: no topic or command: leas (did you mean lease?)"))
    code, out, err = show("head", "help", "nope", "other")
    check("C5 nope other: exit 2, no stdout, both named",
          code == 2 and out == "" and err.startswith("error: no topic or command: nope, other;"))

    print("=== C7")
    repo = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE / "np", env=env(),
                          capture_output=True, text=True)
    print(f"git in the no-project folder: exit {repo.returncode}: {repo.stderr.strip()[:80]}")
    show("head", "help", "summary", cwd=HERE / "np")
    run("help", "nope")
    run("help", "lease", "summary", "nope")
    after = snapshot()
    check(f"C7 nothing written in the no-project folder or the config folder: {after}",
          before == after == [])

    print("\n=== edges")
    show("head", "help", "nope", "nope", "lease", "lease")
    show("head", "help", "summary", "set")
    show("head", "help", "concepts")
    show("head", "help", "topics", "lease")
    show("head", "help", "heartbeat")
    show("head", "help", "summry")
    show("head", "help", "nope", "--for", "cr-driver")
    show("head", "help", "summary", "--batch", "batch-4")

    print("=== C8: base handler against head, same calls")
    from chantier import roles_data

    calls = [["help"], ["help", "topics"], ["help", "--for", "cr-driver"],
             ["help", "lease", "--for", "cr-driver"], ["help", "--batch", "batch-4", "lease"],
             ["help", "lease", "ci", "lease"]]
    calls += [["help", "--for", r] for r in [*roles_data.names(), "nobody"]]
    calls += [["help", t, "--host", h] for t in topics for h in ("claude", "copilot", "t3code")]
    differ = [c for c in calls if run(*c) != run(*c, cli=BASE_CLI)]
    check(f"C8 {len(calls)} calls, same exit, stdout and stderr as the base; differing: {differ[:5]}",
          not differ)
    for c in calls[:6]:
        show("head", *c)

    print("=== before (base handler)")
    show("base", "help", "lease", "nope", "leese", cli=BASE_CLI)
    show("base", "help", "summary", cli=BASE_CLI)
    show("base", "help", "ci", "host", "end-turn-background", "--host", "t3code", cli=BASE_CLI)
    show("base", "help", "leas", cli=BASE_CLI)

    print("=== help --help")
    show("head", "help", "--help", full=True)


if __name__ == "__main__":
    main()
