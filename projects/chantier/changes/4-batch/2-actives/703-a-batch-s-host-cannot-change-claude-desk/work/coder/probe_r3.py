"""Run the scenario's own Copilot `close` code (the source of `refused` and of the Copilot part of
`close_refusals`, taken from run_scenario.py) on a prepared state, in-process.

`<tree>/.venv/Scripts/python.exe probe_r3.py <tree> [git-ref]`: the scenario file is <tree>'s
working copy, or the one of <git-ref>; the product code is <tree>'s. Nothing is written in <tree>."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

if __name__ == "__main__":
    tree = Path(sys.argv[1]).resolve()
    cli = tree / "skills" / "chantier" / "scripts" / "cli"
    env = {
        **os.environ,
        "PYTHONPATH": os.pathsep.join([str(cli / "src"), str(cli / "tests"), str(HERE)]),
        "PYTHONDONTWRITEBYTECODE": "1",
        "PROBE_TREE": str(tree),
        "PROBE_REF": sys.argv[2] if len(sys.argv) > 2 else "",
    }
    code = (
        "import sys, pytest; sys.exit(pytest.main(['-q', '-s', '-p', 'conftest', '-p', "
        f"'no:cacheprovider', '--rootdir', {str(HERE)!r}, {str(HERE / 'probe_r3.py')!r}]))"
    )
    sys.exit(subprocess.run([sys.executable, "-c", code], env=env, cwd=HERE, check=False).returncode)


import json  # noqa: E402
import shlex  # noqa: E402
import textwrap  # noqa: E402
from datetime import datetime, timedelta, timezone  # noqa: E402
from types import SimpleNamespace  # noqa: E402

import pytest  # noqa: E402
from batch_helpers import changes, open_batch, record, write_record  # noqa: E402
from conftest import Chantier  # noqa: E402
from cost_world import msg, slug  # noqa: E402


def say(*words: object) -> None:
    print(*words, file=sys.__stdout__, flush=True)  # past capsys, which `chantier` reads


def block(source: str, first: str, last: str) -> str:
    """The lines of `source` from the one starting with `first` to the next starting with `last`."""
    lines = source.splitlines()
    a = next(i for i, x in enumerate(lines) if x.startswith(first))
    b = next(i for i in range(a, len(lines)) if lines[i].startswith(last))
    return textwrap.dedent("\n".join(lines[a : b + 1]))


def test_copilot_section(
    repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    tree, ref = os.environ["PROBE_TREE"], os.environ["PROBE_REF"]
    if ref:
        source = subprocess.run(
            ["git", "-C", tree, "show", f"{ref}:scenario/run_scenario.py"],
            capture_output=True, encoding="utf-8", check=True,
        ).stdout
    else:
        source = (Path(tree) / "scenario" / "run_scenario.py").read_text(encoding="utf-8")

    projects = tmp_path / "claude-projects"
    monkeypatch.setenv("CHANTIER_CLAUDE_PROJECTS", str(projects))
    (cr,) = open_batch(repo, chantier, monkeypatch, "Held", seat=False)
    assert chantier("foreman", "set", "local_foreman_t", "--epoch", 1)[0] == 0
    code, out, err = chantier("foreman", "transcript", "uuid-foreman", "--epoch", 1)
    assert code == 0, err
    main = projects / slug(repo) / "uuid-foreman.jsonl"
    main.parent.mkdir(parents=True, exist_ok=True)
    main.write_text(msg("f0", 300, timestamp="2999-01-01T00:00:00.000Z"), encoding="utf-8")

    data = record(repo)
    done = changes(repo) / "4-batch" / "3-done"
    done.mkdir(exist_ok=True)
    entry = data["crs"][0]
    folder = changes(repo) / entry["path"]
    folder.rename(done / folder.name)
    entry.update(status="merged", path=f"4-batch/3-done/{folder.name}")
    data.update(status="paused")
    write_record(repo, data)
    say("claims before the Copilot part:", data["foreman_claims"])

    state = next(changes(repo).rglob("batch.json"))
    d = json.loads(state.read_text())
    failed: list[str] = []
    checks: list[str] = []

    def check(label: str, ok: object, detail: object = "") -> None:
        checks.append(label)
        if not ok:
            failed.append(label)
            say("FAIL", label, "|", str(detail)[:200])

    world = SimpleNamespace(root=tmp_path, last_stderr="", folder=lambda: state.parent)

    def run(*args: object, env: dict | None = None, expect: int | None = None, **_: object):
        with monkeypatch.context() as m:
            for key, value in (env or {}).items():
                m.setenv(key, value)
            code, out, err = chantier(*args)
        world.last_stderr = err
        check(f"`{' '.join(map(str, args))}` exits {expect}", expect is None or code == expect,
              f"exit {code}")
        return code, out

    world.chantier = run
    names = {
        "w": world, "state": state, "d": d, "base": json.dumps(d), "name": "batch-01",
        "main": main, "check": check, "age_sessions": lambda w: None, "json": json, "os": os,
        "sys": sys, "shlex": shlex, "subprocess": subprocess, "datetime": datetime,
        "timedelta": timedelta, "timezone": timezone,
    }
    exec(block(source, "    def refused(", "        state.write_text(base)"), names)
    exec(block(source, "    # Copilot: the session's events file", "    state.write_text(base)"),
         names)
    say(f"{len(checks) - len(failed)}/{len(checks)} checks passed ({ref or 'working copy'})")
    assert not failed
