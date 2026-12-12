"""Verifier's real-flow probe of `chantier gate` over a scratch repository.

usage: python flow.py <cli tree> <scratch repo folder to create>
<cli tree> is a chantier checkout (head or base); its CLI source is put first on sys.path.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

tree = Path(sys.argv[1]).resolve()
work = Path(sys.argv[2]).resolve()
skill = tree / "skills" / "chantier"
home = work.with_name(work.name + "h")
home.mkdir(parents=True)
work.mkdir()

env = {
    k: v
    for k, v in os.environ.items()
    if not k.startswith(("CHANTIER", "CLAUDE", "T3CODE", "COPILOT")) and k != "AI_AGENT"
}
env.update(
    PYTHONPATH=str(skill / "scripts" / "cli" / "src"),
    CHANTIER_SKILL_DIR=str(skill),
    CHANTIER_PLUGIN_ROOT=str(tree),
    CHANTIER_HOST="claude",
    CLAUDE_CODE_ENTRYPOINT="claude-desktop",
    CHANTIER_CONFIG_HOME=str(home),
    HOME=str(home),
    USERPROFILE=str(home),
    PYTHONUTF8="1",
)
HIDE = str(Path.home())


def clean(text: str) -> str:
    for h in (HIDE, HIDE.replace("\\", "/")):
        text = text.replace(h, "~")
    return text


def say(text: str) -> None:
    print(clean(text))


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=work, check=True, capture_output=True, text=True, env=env
    ).stdout.strip()


def cli(*args: object, quiet: bool = True) -> tuple[int, str, str]:
    p = subprocess.run(
        [sys.executable, "-m", "chantier", *map(str, args)],
        cwd=work,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if not quiet:
        say(f"$ chantier {' '.join(map(str, args))}\n[exit {p.returncode}]\n{p.stdout}{p.stderr}")
    return p.returncode, p.stdout, p.stderr


def must(*args: object) -> str:
    code, out, err = cli(*args)
    if code:
        raise SystemExit(clean(f"{args}: exit {code}\n{out}{err}"))
    return out


say(
    "cli source: "
    + subprocess.run(
        [sys.executable, "-c", "import chantier;print(chantier.__file__)"],
        env=env,
        cwd=work,
        capture_output=True,
        text=True,
    ).stdout.strip()
)

slow = home / "slow.py"
slow.write_text("print('suite running', flush=True)\nimport time\ntime.sleep(60)\n")
py = Path(sys.executable).as_posix()
late_ok, late_bad = home / "late_ok.py", home / "late_bad.py"
body = "print('suite running', flush=True)\nimport time\ntime.sleep(3)\n"
late_ok.write_text(body)
late_bad.write_text(body + "raise SystemExit(3)\n")
git("init", "--quiet", "-b", "main")
git("config", "user.name", "verifier")
git("config", "user.email", "verifier@example.com")
(work / "AGENTS.md").write_text("# Project instructions\n\nDefault branch: `main`.\n")
(work / ".gitignore").write_text(".agents/\n")
(work / "chantier.yaml").write_text(
    "long_gate:\n  commands:\n"
    f"    ok: '\"{py}\" -c \"print(1)\"'\n"
    f"    bad: '\"{py}\" -c \"print(2); raise SystemExit(3)\"'\n"
    f"    late_ok: '\"{py}\" \"{late_ok.as_posix()}\"'\n"
    f"    late_bad: '\"{py}\" \"{late_bad.as_posix()}\"'\n"
    f"    slow: '\"{py}\" \"{slow.as_posix()}\"'\n"
)
git("add", ".")
git("commit", "--quiet", "-m", "init")
git("remote", "add", "origin", "git@gitlab.example.com:acme/demo.git")

out = must("file", "g")
folder = work / out.splitlines()[0].removeprefix("filed ").split(";")[0]
(folder / "03-change-spec.md").write_text("# g\n\nDo it.\n")
must("open", folder, "--default-branch", "main")
state = work / ".agents" / "changes" / "4-batch"


def record() -> dict:
    return json.loads((state / "batch.json").read_text("utf-8"))


env["CHANTIER_BATCH"] = record()["id"]
must("foreman", "set", "local_foreman_t", "--epoch", 1)
cr = record()["crs"][0]
must("take", cr["id"], "--epoch", 1)
git("worktree", "add", "--quiet", "-b", cr["branch"], cr["worktree"], "HEAD")
cid = cr["id"]


def gate_events() -> list[dict]:
    lines = (state / "events.jsonl").read_text("utf-8").splitlines()
    keep = ("kind", "result", "name")
    return [{k: e[k] for k in keep if k in e} for e in map(json.loads, lines) if e["kind"] == "gate"]


def logs() -> list[Path]:
    return sorted((work / ".agents" / "changes").glob("**/work/gates/*.log"))


seen = 0
for name in ("ok", "bad"):
    say(f"\n## ordinary run: {name}")
    before = set(logs())
    cli("gate", cid, name, quiet=False)
    say("gate events added: " + json.dumps(gate_events()[seen:]))
    seen = len(gate_events())
    (new,) = set(logs()) - before
    say("log file:\n" + new.read_text("utf-8"))
    time.sleep(1.1)  # the log's name is stamped to the second

def move_under(name: str, stop: bool) -> None:
    """Run `gate`, and rename its log folder as soon as the system lets go of the log."""
    say(f"\n## log folder moved before the last note: {name}{' then --stop' if stop else ''}")
    before = set(logs())
    p = subprocess.Popen(
        [sys.executable, "-m", "chantier", "gate", cid, name],
        cwd=work, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, encoding="utf-8",
    )
    deadline = time.monotonic() + 30
    new: set[Path] = set()
    while time.monotonic() < deadline:
        new = set(logs()) - before
        if new and "\nsuite running" in next(iter(new)).read_text("utf-8"):
            break
        time.sleep(0.05)
    (log,) = new
    time.sleep(0.5)
    stopper = None
    if stop:
        stopper = subprocess.Popen(
            [sys.executable, "-m", "chantier", "gate", cid, "--stop"],
            cwd=work, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8",
        )
    dest = log.parent.with_name(f"moved-{name}{'-stop' if stop else ''}")
    refused = 0
    while True:
        try:
            log.parent.rename(dest)
            break
        except PermissionError:
            refused += 1
            if time.monotonic() > deadline:
                raise
    if stopper:
        o, e = stopper.communicate(timeout=60)
        say(f"gate --stop [exit {stopper.returncode}]\n{o}{e}")
    out, err = p.communicate(timeout=60)
    say(f"$ chantier gate {cid} {name}\n[exit {p.returncode}]\n--- stdout\n{out}--- stderr\n{err}")
    say(f"renames refused while the suite held the log: {refused > 0}")
    say("Traceback in stderr: " + str("Traceback" in err))
    global seen
    say("gate events added: " + json.dumps(gate_events()[seen:]))
    seen = len(gate_events())
    kept = (dest / log.name).read_text("utf-8")
    say("moved log holds a result: line: " + str("result:" in kept))
    say("moved log:\n" + kept)
    time.sleep(1.1)


move_under("late_ok", False)
move_under("late_bad", False)
move_under("late_ok", True)

say("\n## cancel while the gate runs")
before = set(logs())
running = subprocess.Popen(
    [sys.executable, "-m", "chantier", "gate", cid, "slow"],
    cwd=work,
    env=env,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    encoding="utf-8",
)
lock = work / ".agents" / "changes" / ".long-gate.lock"
deadline = time.monotonic() + 30
while time.monotonic() < deadline:
    try:
        with open(lock, encoding="utf-8") as f:
            f.seek(1)
            if " pg" in f.read():
                break
    except OSError:
        pass
    time.sleep(0.05)
else:
    running.kill()
    raise SystemExit("the gate never named its process group")
time.sleep(1)
(old,) = set(logs()) - before
drop = must("order", "drop", cid, "--note", "trash")
must("order", "done", re.search(r"order (O-\d+)", drop).group(1), "--epoch", 1)
cli("cancel", cid, "--epoch", 1, quiet=False)
out, err = running.communicate(timeout=120)
say(f"$ chantier gate {cid} slow\n[exit {running.returncode}]\n--- stdout\n{out}--- stderr\n{err}")
say("Traceback in stderr: " + str("Traceback" in err))
say("log still at its start path: " + str(old.exists()))
say("cr path now: " + record()["crs"][0].get("path", "?"))
say("gate events added: " + json.dumps(gate_events()[seen:]))
for p in logs():
    if p.name == old.name:
        say(f"moved log {p.relative_to(work).as_posix()}:\n{p.read_text('utf-8')}")
