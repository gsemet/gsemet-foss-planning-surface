"""Claim 3 by the real command on a copy of the host files; the steering briefs; and the restart
lines a real run cannot easily reach (refused key, refused watcher, stray server, Foreman ends),
in-process, at the base and at the head.

argv: <head worktree> <base worktree> <scratch folder> <evidence folder>
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

head, base, scratch, out = (Path(a) for a in sys.argv[1:5])
py = head / ".venv" / "Scripts" / "python.exe"
SRC = Path("skills/chantier/scripts/cli/src")
LOG: list[str] = []


def say(text: str) -> None:
    for path, name in ((head, "<head>"), (base, "<base>"), (scratch, "<scratch>"), (Path.home(), "<home>")):
        for form in (str(path), path.as_posix(), str(path).replace("\\", "\\\\")):
            text = text.replace(form, name)
    LOG.append(text)
    print(text, flush=True)


def env(tree: Path, host: str, **extra: str) -> dict[str, str]:
    e = {
        k: v
        for k, v in os.environ.items()
        if not k.startswith(("CHANTIER", "T3CODE", "COPILOT", "CLAUDE", "AI_AGENT"))
    }
    e.update(PYTHONPATH=str(tree / SRC), PYTHONUTF8="1", CHANTIER_HOST=host, CHANTIER_CONFIG_HOME=str(scratch / "cfg-w"), **extra)
    return e


def cli(cwd: Path, e: dict[str, str], *args: str) -> tuple[int, str]:
    p = subprocess.run([str(py), "-m", "chantier", *args], cwd=cwd, env=e, capture_output=True, text=True, encoding="utf-8")
    return p.returncode, (p.stdout + p.stderr).rstrip("\n")


proj = scratch / "p-w"
proj.mkdir()
subprocess.run(["git", "init", "-q", str(proj)], check=True)
(proj / ".agents" / "changes").mkdir(parents=True)
(proj / "AGENTS.md").write_text("# scratch\n", encoding="utf-8")

# claim 3: a copy of the head's host files, driven by the real command through --skill
copy = scratch / "skill-copy"
shutil.copytree(head / "skills/chantier/references/hosts", copy / "references" / "hosts")
target = copy / "references" / "hosts" / "t3code.json"
shipped = target.read_text(encoding="utf-8")
data = json.loads(shipped)
index = next(i for i, r in enumerate(data["rows"]) if r["capability"] == "run-watcher")
say(f"run-watcher is row {index + 1} of t3code.json")
good = data["rows"][index]["ways"]
added = {"tool": "IsDaemon command", "means": ["A prepared way added by the Verifier."], "mark": "untested"}


def prepared(title: str, ways: object, tree: Path = head) -> None:
    d = json.loads(shipped)
    d["rows"][index]["ways"] = ways
    target.write_text(json.dumps(d, indent=2), encoding="utf-8")
    rc, text = cli(proj, env(tree, "t3code"), "--skill", str(copy), "host", "run-watcher")
    say(f"\n## {title}\n$ chantier --skill <scratch>/skill-copy host run-watcher\n{text}\nexit {rc}")


prepared("a way added as one JSON object between the two shipped ones", [good[0], added, good[1]])
prepared("bad way 2: no `means`", [good[0], {"tool": "x", "mark": "untested"}, good[1]])
prepared("bad way 3: no `tool`", [good[0], added, {"means": ["m"], "mark": "untested"}])
prepared("bad way 1: no `mark`", [{"tool": "x", "means": ["m"]}])
prepared("bad way 2: mark `tried`", [good[0], {**added, "mark": "tried"}])
prepared("bad way 2: not an object", [good[0], "Monitor"])
prepared("bad way 1: `means` a number", [{**added, "means": 3}])
prepared("`ways` an object, not a list", {"a": 1})
prepared("`ways` null", None)
prepared("probe beyond the spec: `means` a string, not a list", [{**added, "means": "abc"}])
d = json.loads(shipped)
d["rows"][index]["means"] = "ab"
target.write_text(json.dumps(d), encoding="utf-8")
rc, text = cli(proj, env(base, "t3code"), "--skill", str(copy), "host", "run-watcher")
say(f"\n## the same probe on a ROW's means, on the base code (existing behaviour)\n{text}\nexit {rc}")
target.write_text(shipped, encoding="utf-8")

# the steering briefs on T3 Code
for role in ("chief-of-staff",):
    for label, tree in (("base", base), ("head", head)):
        args = ["brief", role] + (["--epoch", "1", "--batch", "batch-01"] if role == "foreman" else [])
        rc, text = cli(proj, env(tree, "t3code"), *args)
        say(f"\n## {label}: chantier {' '.join(args)} (host t3code) exit {rc}")
        found = list((proj / ".git" / "chantier" / "briefs").rglob(f"*{role}*.md"))
        if rc or not found:
            say(text[-600:])
            continue
        body = found[0].read_text(encoding="utf-8").split("\n")
        at = next((i for i, ln in enumerate(body) if ln.startswith("run-watcher:")), None)
        if at is None:
            say("no run-watcher row in the brief")
        else:
            say("\n".join(body[at : at + (18 if label == "head" else 5)]))

# the restart lines of the refusals and of the Foreman's ends, in-process
CODE = r"""
from chantier import __version__
from chantier.clients.tui.link import KEY, Refusal, Refused
from chantier.core.repo import Repo
from chantier.hub import autostart, watch as W
from chantier.hub.watch_reads import Rules
from chantier.hub.watch_lines import Ended, NO_TRANSCRIPT

class B:
    def recorded(self, *_): return None
for stream in (True, False):
    w = W.Watch(Repo.find(), 7, __version__, Rules(stream=stream), B())
    w.entry = {"pid": 4321, "host": "127.0.0.1", "port": 1}
    print(f"-- stream={stream}")
    for item in (Refusal("no", KEY), Refusal("too old", "protocol"), Refused("events", 403, "nope")):
        try:
            w._take(item, 0.0)
        except Ended as e:
            print(e.line)
    w.stray, w.pid, w.unlinked_since = 99, 4321, -100.0
    w.feed = type("F", (), {"drain": lambda s: [], "close": lambda s: None})()
    w.checked_at = 0.0
    try:
        w._link(0.0)
    except Ended as e:
        print(e.line)
    print(NO_TRANSCRIPT.format(**w._texts()))
    w.foreman = "batch-01"
    for reason in (W.IDLE, W.EVENTS):
        print(w.lines(reason)[-1])
    print(w.tell(0.0)[-1] if stream else "(plain: no tell)")
"""
for label, tree in (("base", base), ("head", head)):
    for host in ("t3code", "claude"):
        p = subprocess.run([str(py), "-c", CODE], cwd=proj, env=env(tree, host, T3CODE_THREAD_ID="v-1", CLAUDE_CODE_SESSION_ID="v-1"), capture_output=True, text=True, encoding="utf-8")
        text = (p.stdout + p.stderr).replace(f'uvx --from "{tree.as_posix()}" chantier --skill "{(tree / "skills/chantier").as_posix()}"', "$C")
        say(f"\n## in-process, {label}, host {host}: refusal, stray, no-transcript and Foreman lines\n{text.rstrip()}\nexit {p.returncode}")

(out / "ways-briefs-lines.log").write_text("\n".join(LOG) + "\n", encoding="utf-8", newline="\n")
