"""Verifier's harness for CR-548: drives the worktree's CLI on throwaway scratch projects.

Every chantier call runs `uv run --no-sync --project <worktree> chantier <args>` with the scratch
repository as its working folder (no --project, no CHANTIER_ROOT): never the live planning folder.
Prints each command, its exit code and its output; the log goes beside this file."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

WT = Path(r"C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-548")
CRF = Path(__file__).resolve().parents[2]
SCR = CRF / "work" / "scratch" / "w"
OUT: list[str] = []


def say(line: str) -> None:
    OUT.append(line)
    print(line, flush=True)


def sh(*args, cwd):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


class W:
    def __init__(self, name: str):
        self.root = SCR / name
        self.work = self.root / "p"
        env = {**os.environ}
        for v in ("CHANTIER_ROOT", "CHANTIER_BATCH", "CHANTIER_PLUGIN_ROOT", "COPILOT_AGENT_SESSION_ID",
                  "T3CODE_THREAD_ID"):
            env.pop(v, None)
        env.update({"CHANTIER_CLAUDE_PROJECTS": str(self.root / "cp"), "CHANTIER_HOST": "claude",
                    "CLAUDE_CODE_ENTRYPOINT": "claude-desktop", "CLAUDE_CODE_SESSION_ID": "uuid-chief",
                    "CHANTIER_CONFIG_HOME": str(self.root / "cfg"),
                    "FAKE_GH_STATE": str(self.root / "gh.json")})
        bin_ = self.root / "bin"
        env["PATH"] = f"{bin_}{os.pathsep}{env['PATH']}"
        self.env = env

    def build(self) -> None:
        self.root.mkdir(parents=True)
        o = self.root / "o.git"
        sh("git", "init", "--quiet", "--bare", "-b", "main", str(o), cwd=self.root)
        sh("git", "init", "--quiet", "-b", "main", str(self.work), cwd=self.root)
        sh("git", "config", "user.name", "verifier", cwd=self.work)
        sh("git", "config", "user.email", "verifier@example.com", cwd=self.work)
        (self.work / "app.py").write_text("X = 1\n")
        (self.work / "AGENTS.md").write_text("# Rules\n\nDefault branch: `main`. Merge by rebase.\n")
        sh("git", "add", ".", cwd=self.work)
        sh("git", "commit", "--quiet", "-m", "init", cwd=self.work)
        sh("git", "remote", "add", "origin", str(o), cwd=self.work)
        sh("git", "push", "--quiet", "-u", "origin", "main", cwd=self.work)
        b = self.root / "bin"
        b.mkdir()
        (b / "gh.cmd").write_text(f'@"{sys.executable}" "{WT / "scenario" / "fake_gh.py"}" %*\r\n')
        (self.root / "gh.json").write_text(json.dumps({"next_pr": 40}))

    def c(self, *args, env=None):
        cmd = ["uv", "run", "--no-sync", "--project", str(WT), "chantier", *map(str, args)]
        p = subprocess.run(cmd, cwd=self.work, env={**self.env, **(env or {})}, capture_output=True,
                           text=True, encoding="utf-8")
        say(f"$ chantier {' '.join(map(str, args))}  -> exit {p.returncode}")
        out = p.stdout.rstrip().splitlines()
        for ln in out:
            say(f"  {ln}")
        for ln in p.stderr.rstrip().splitlines():
            say(f"  stderr: {ln}")
        return p.returncode, out

    def yaml(self, text: str) -> None:
        (self.work / "chantier.yaml").write_text(text, encoding="utf-8")
        say(f"# chantier.yaml := {text!r}")

    def prepare(self, title: str) -> Path:
        _, out = self.c("file", title)
        inbox = self.work / out[0].removeprefix("filed ").split(";", 1)[0]
        (inbox / "01-intent.md").write_text(f"# {title}\n\nRequest.\n")
        (inbox / "02-answers.md").write_text("# Decisions\n\nNo open questions.\n")
        (inbox / "03-change-spec.md").write_text(f"# {title}\n\nImplement {title}.\n")
        _, out = self.c("triage", inbox, "--priority", "P1")
        return self.work / out[0].removeprefix("triaged ").rsplit(" (", 1)[0]

    def batch(self):
        return json.loads((self.work / ".agents" / "changes" / "4-batch" / "batch.json").read_text())

    def transcript(self, uuid: str, agent: str, tokens: int) -> None:
        slug = "".join(ch if ch.isalnum() else "-" for ch in str(self.work.resolve()))
        chief = self.root / "cp" / slug / f"{uuid}.jsonl"
        sub = chief.with_suffix("") / "subagents"
        sub.mkdir(parents=True, exist_ok=True)
        chief.write_text("{}\n", encoding="utf-8")
        call = json.dumps({"type": "assistant", "message": {"id": f"c-{agent}-{tokens}",
                           "model": "claude-sonnet-5-5", "usage": {
                               "input_tokens": 10, "output_tokens": 5, "cache_read_input_tokens": tokens - 10,
                               "cache_creation": {"ephemeral_5m_input_tokens": 0,
                                                  "ephemeral_1h_input_tokens": 0}}}})
        (sub / f"agent-{agent}.jsonl").write_text(call + "\n", encoding="utf-8")
        say(f"# transcript of agent {agent}: one call, {tokens} input tokens")


def main() -> None:
    if SCR.exists():
        shutil.rmtree(SCR, onexc=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
    say(f"# worktree HEAD {sh('git', 'rev-parse', 'HEAD', cwd=WT)}")

    say("\n## 1. settings")
    w = W("a")
    w.build()
    w.c("playbook", "--context")
    w.yaml("context:\n  maximum: 200000\n")
    w.c("playbook", "--context")
    w.yaml("context:\n  autocompact: 0\n")
    w.c("playbook", "--context")
    w.yaml("context:\n  autocompact: many\n")
    w.c("playbook", "--context")
    w.yaml("context:\n  autocompact: 250000\n")
    w.c("playbook", "--context")
    w.yaml("context:\n  autocompact: 50000\n  maximum: 60000\n")
    w.c("playbook", "--context")
    w.yaml("hosts:\n  claude:\n    roles:\n      cr-driver:\n        agent: my-driver\n"
           "context:\n  autocompact: 250000\n")
    w.c("playbook", "--context")
    w.yaml("context:\n  maximum: 200000\n")
    w.c("playbook")

    say("\n## 2. open with W1, take, record")
    one = w.prepare("Long context one")
    two = w.prepare("Long context two")
    _, out = w.c("open", one, two, "--slots", 3, "--default-branch", "main")
    name = out[0].split()[1]
    w.env["CHANTIER_BATCH"] = name
    w.c("playbook", "--batch", name)
    w.c("foreman", "set", "uuid-ctx", "--epoch", 1)
    w.c("foreman", "transcript", "uuid-ctx", "--epoch", 1)
    a, b = (c["id"] for c in w.batch()["crs"])
    w.c("take", a, "--epoch", 1)
    w.c("agents", "set", a, f"agent-{a}", "--epoch", 1)
    say(f"# record of {a}: context_limits = {w.batch()['crs'][0].get('context_limits')}")
    w.transcript("uuid-ctx", f"agent-{a}", 4240)
    w.c("note", a, "below the maximum")
    w.transcript("uuid-ctx", f"agent-{a}", 250000)
    w.c("note", a, "past the maximum")
    w.c("phase", a, "review", "inspector")
    w.c("phase", a, "gate", "scenario")
    w.c("phase", a, "coder")
    w.yaml("context:\n  autocompact: 250000\n")
    say("# a changed setting: the first CR keeps the limits of its take")
    w.c("note", a, "after the setting changed")
    w.c("take", b, "--epoch", 1)
    w.c("agents", "set", b, f"agent-{b}", "--epoch", 1)
    say(f"# record of {b}: context_limits = {w.batch()['crs'][1].get('context_limits')}")
    w.transcript("uuid-ctx", f"agent-{b}", 5000)
    w.c("note", b, "window differs")
    # an entry taken before this version (no context_limits): the line reads the current settings
    path = w.work / ".agents" / "changes" / "4-batch" / "batch.json"
    d = json.loads(path.read_text())
    d["crs"][1].pop("context_limits", None)
    path.write_text(json.dumps(d, indent=2))
    say(f"# removed context_limits from {b} in the scratch batch.json (an entry taken before this version)")
    w.c("note", b, "no recorded limits")
    lease_b = None
    w.c("agents", "set", a, "-", "--epoch", 1)  # not needed; keep going
    w.c("order", "budget", "--note", "10")
    _, out = w.c("order", "qa", "--note", "qa past the maximum")
    m = re.search(r"order (O-\d+): qa ", out[0] if out else "")
    oid = m[1] if m else "O-?"
    w.yaml("context:\n  maximum: 4000\n")
    w.c("agents", "set", oid, "agent-qa", "--epoch", 1)
    w.transcript("uuid-ctx", "agent-qa", 4240)
    w.c("lease", oid, "renew", "--lease", 1)
    w.c("lease", b, "renew", "--lease", 1)

    say("\n## 3. a release alone: phase release")
    r = W("r")
    r.build()
    rel = r.prepare("Release v1.1.0")
    _, out = r.c("open", rel, "--release", 1, "--slots", 1, "--default-branch", "main")
    r.env["CHANTIER_BATCH"] = out[0].split()[1]
    r.c("foreman", "set", "uuid-rel", "--epoch", 1)
    r.c("foreman", "transcript", "uuid-rel", "--epoch", 1)
    cid = r.batch()["crs"][0]["id"]
    say(f"# {cid} kind {r.batch()['crs'][0].get('kind')}")
    r.c("order", "confirm", cid, "--note", "v1.1.0")
    r.c("take", cid, "--epoch", 1)
    r.c("agents", "set", cid, f"agent-{cid}", "--epoch", 1)
    r.transcript("uuid-rel", f"agent-{cid}", 7000)
    r.c("phase", cid, "release", "tag v1.1.0")
    r.c("phase", cid, "review", "inspector")


if __name__ == "__main__":
    try:
        main()
    finally:
        (Path(__file__).with_name("harness.log")).write_text("\n".join(OUT) + "\n", encoding="utf-8")
