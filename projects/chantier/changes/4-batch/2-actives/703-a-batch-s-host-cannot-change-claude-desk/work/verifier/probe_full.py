"""Verifier probe for CR-703: the real CLI on scratch projects, at the base and at the head.

usage: probe_full.py one <src> <repo> <host> <own> <args...>     one command as that session
       probe_full.py flow <src> <scratch> <out> <head|base>      the whole flow

`<src>` is the `src` folder of the package run (base or head). Every id is made up. HOME, the
config home, the transcript folder and T3 Code's store are empty scratch folders."""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

CONFIG = """hosts:
  claude:
    roles:
      coder:
        agent: claude-coder
    timing:
      steering_wake: 40m
  t3code:
    roles:
      coder:
        agent: t3-coder
    timing:
      steering_wake: 20m
"""
OFFERED = ["--offered", "claudeAgent/claude-sonnet-5-6"]


def env_for(root: Path, src: Path, host: str, own: str) -> dict[str, str]:
    drop = ("CHANTIER", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "VIRTUAL_ENV", "PYTHON")
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(drop)}
    env.update(
        HOME=str(root / "home"),
        USERPROFILE=str(root / "home"),
        CHANTIER_CONFIG_HOME=str(root / "cfg"),
        CHANTIER_CLAUDE_PROJECTS=str(root / "tr"),
        CHANTIER_T3CODE_DATA=str(root / "t3"),
        PYTHONUTF8="1",
        PYTHONPATH=str(src),
    )
    env.update(
        {
            "claude": {
                "CLAUDE_CODE_ENTRYPOINT": "claude-desktop",
                "CLAUDE_CODE_SESSION_ID": own,
            },
            "t3code": {"T3CODE_THREAD_ID": own, "CLAUDE_CODE_ENTRYPOINT": "t3-code"},
            "copilot": {"COPILOT_CLI": "1", "COPILOT_AGENT_SESSION_ID": own},
        }[host]
    )
    return env


def command(src: Path, repo: Path, host: str, own: str, args: list[str]) -> tuple[int, str]:
    done = subprocess.run(
        [sys.executable, "-m", "chantier", *args],
        cwd=repo,
        env=env_for(repo.parent, src, host, own),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return done.returncode, (done.stdout + done.stderr).rstrip("\n")


class Flow:
    def __init__(self, src: Path, root: Path) -> None:
        self.src, self.root, self.lines = src, root, []

    def say(self, text: str = "") -> None:
        self.lines.append(text)

    def run(self, repo: Path, host: str, own: str, *args: str, show: bool = True) -> str:
        code, out = command(self.src, repo, host, own, list(args))
        if show:
            self.say(f"[{repo.name} | {host} session {own}] $ chantier {' '.join(args)}  (exit {code})")
            self.say(out)
        elif code:
            raise SystemExit(f"{repo.name} {args}: exit {code}\n{out}")
        return out

    def record(self, repo: Path) -> dict:
        return json.loads((repo / ".agents/changes/4-batch/batch.json").read_text("utf-8"))

    def digest(self, repo: Path) -> str:
        data = (repo / ".agents/changes/4-batch/batch.json").read_bytes()
        return hashlib.sha256(data).hexdigest()[:16]

    def shown(self, repo: Path) -> None:
        d = self.record(repo)
        team = d.get("playbook")
        keep = {
            "host": d.get("host"),
            "foreman_epoch": d.get("foreman_epoch"),
            "foreman_transcript": d.get("foreman_transcript"),
            "steering_wake_s": (d.get("timing") or {}).get("general", {}).get("steering_wake", {}).get("value"),
            "coder_agent": team["roles"].get("coder", {}).get("agent") if team else None,
            "claims": [[c["transcript"], c.get("host")] for c in d.get("foreman_claims", [])],
        }
        events = (repo / ".agents/changes/4-batch/events.jsonl").read_text("utf-8").splitlines()
        hosts = [e for e in map(json.loads, events) if e.get("kind") == "host"]
        keep["host_events"] = [{k: e.get(k) for k in ("host", "old", "epoch")} for e in hosts]
        self.say(f"batch.json: {json.dumps(keep)}")

    def brief(self, repo: Path, host: str, own: str, epoch: int, *more: str) -> None:
        out = self.run(repo, host, own, "brief", "foreman", "--epoch", str(epoch), *more)
        path = re.search(r"^Read (.+) whole, first\.$", out, re.M)
        if not path:
            return
        text = Path(path.group(1)).read_text("utf-8")
        picked = [
            ln
            for ln in text.splitlines()
            if ln.startswith(("=== host rows:", "team: coder ", "timing: "))
        ]
        self.say("  brief file: " + "\n  brief file: ".join(picked))

    def project(self, name: str, config: str, chief: tuple[str, str], *open_more: str) -> Path:
        repo = self.root / name
        repo.mkdir(parents=True)
        who = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
        subprocess.run(["git", "init", "--quiet", "-b", "main", str(repo)], check=True)
        (repo / "README.md").write_text("probe\n", "utf-8")
        (repo / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n", "utf-8")
        (repo / "chantier.yaml").write_text(config, "utf-8")
        for args in (
            ["add", "."],
            ["commit", "--quiet", "-m", "init"],
            ["remote", "add", "origin", "git@gitlab.example.com:acme/probe.git"],
        ):
            subprocess.run(["git", "-C", str(repo), *who, *args], check=True, capture_output=True)
        filed = self.run(repo, *chief, "file", "A", show=False)
        folder = repo / filed.splitlines()[0].removeprefix("filed ").split(";")[0]
        (folder / "03-change-spec.md").write_text("# A\n\nDo it.\n", "utf-8")
        self.run(repo, *chief, "open", str(folder), "--default-branch", "main", *open_more, show=False)
        return repo

    def claim(self, repo: Path, host: str, own: str, epoch: int) -> None:
        self.run(repo, host, own, "foreman", "set", "s-typed", "--epoch", str(epoch), show=False)
        self.run(repo, host, own, "foreman", "transcript", own, "--epoch", str(epoch), show=False)


def moving(f: Flow, name: str, old: str, new: str) -> None:
    """A batch opened and claimed on `old`, then started and claimed from a session of `new`."""
    chief, first, second = f"made-up-{old}-chief", f"made-up-{old}-foreman", f"made-up-{new}-foreman"
    repo = f.project(name, CONFIG, (old, chief))
    f.claim(repo, old, first, 1)
    f.say(f"=== {name}: a {old} batch, resumed from {new}")
    f.shown(repo)
    offered = OFFERED if new == "t3code" else []
    f.say("--- before the claim")
    before = f.digest(repo)
    f.run(repo, new, second, "host", "start-foreman")
    f.run(repo, new, second, "host", "start-driver")
    f.brief(repo, new, second, 2, *offered)
    f.say(f"batch.json sha256 before {before} after {f.digest(repo)}")
    f.run(repo, "copilot", "made-up-copilot-other", "host", "start-foreman")
    f.brief(repo, "copilot", "made-up-copilot-other", 2)
    f.say(f"batch.json sha256 before {before} after {f.digest(repo)}")
    f.say("--- the claim")
    f.run(repo, new, second, "foreman", "set", "s-typed", "--epoch", "2")
    f.shown(repo)
    f.run(repo, new, second, "host", "start-driver")
    f.brief(repo, new, second, 2, *offered)
    typed = "made-up-claude-native" if new == "t3code" else second
    f.run(repo, new, second, "foreman", "transcript", typed, "--epoch", "2")
    f.shown(repo)
    f.run(repo, new, second, "status")
    f.run(repo, old, chief, "status")


def direct(f: Flow) -> None:
    """A direct batch: a session of the other host gets the batch's host, and its Chief of Staff's
    own claim from the other host does not move it."""
    repo = f.project("d", CONFIG, ("claude", "made-up-chief"), "--direct")
    f.say("=== d: a direct claude batch")
    before = f.digest(repo)
    f.run(repo, "t3code", "made-up-other-thread", "host", "start-foreman")
    f.brief(repo, "t3code", "made-up-other-thread", 1)
    f.say(f"batch.json sha256 before {before} after {f.digest(repo)}")
    f.run(repo, "t3code", "made-up-chief", "foreman", "set", "s-typed", "--epoch", "1")
    f.shown(repo)


def broken(f: Flow) -> None:
    """A move with a configuration that cannot be read."""
    repo = f.project("b", CONFIG, ("claude", "made-up-chief"))
    (repo / "chantier.yaml").write_text("hosts: [\n", "utf-8")
    f.say("=== b: a claude batch, its chantier.yaml broken after open, claimed from t3code")
    f.shown(repo)
    f.run(repo, "t3code", "made-up-t3code-foreman", "foreman", "set", "s-typed", "--epoch", "1")
    f.shown(repo)


def main() -> None:
    mode, src = sys.argv[1], Path(sys.argv[2]).resolve()
    if mode == "one":
        repo = Path(sys.argv[3]).resolve()
        code, out = command(src, repo, sys.argv[4], sys.argv[5], sys.argv[6:])
        print(out)
        raise SystemExit(code)
    root, report = Path(sys.argv[3]).resolve(), Path(sys.argv[4]).resolve()
    for name in ("home", "cfg", "tr", "t3"):
        (root / name).mkdir(parents=True, exist_ok=True)
    f = Flow(src, root)
    moving(f, "m", "claude", "t3code")
    if sys.argv[5] == "head":
        moving(f, "r", "t3code", "claude")
        direct(f)
        broken(f)
    text = "\n".join(f.lines) + "\n"
    # no home path or user name in the kept text
    for path, word in ((root, "<scratch>"), (src, "<src>"), (Path(sys.executable).parents[2], "<checkout>")):
        for form in (str(path), path.as_posix(), str(path).replace("\\", "\\\\")):
            text = re.sub(re.escape(form), word, text, flags=re.I)
    text = re.sub(r"(start in the background: ).*?( watch --after \d+)", r"\1<CLI>\2", text)
    report.write_text(text, "utf-8")
    print(f"written {report.name}: {len(f.lines)} entries")


if __name__ == "__main__":
    main()
