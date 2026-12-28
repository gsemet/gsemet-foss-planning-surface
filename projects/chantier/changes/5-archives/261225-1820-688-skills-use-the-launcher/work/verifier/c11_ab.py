"""A/B in ordinary (non-surface) repositories: the paragraph before round 2 (arm A, 6e95f0a7)
against the head's (arm B, 5f998b7). Same place, same prompts, same permissions.

Each arm is a minimal plugin copy (`plugin.json` and the two SKILL.md files, from `git show`).
No command is allowed (`dontAsk`), so nothing runs: what is read is the command each session asks
for. usage: c11_ab.py
"""

import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "scratch" / "v688" / "ab"
WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-688"
ARMS = {"A": "6e95f0a7", "B": "5f998b7163074c0e3b294373fdd09b353d76f5ca"}
FILES = (".claude-plugin/plugin.json", "skills/griller/SKILL.md", "skills/chief-of-staff/SKILL.md")
JOBS = [(arm, skill, n) for arm in ARMS for skill, count in (("griller", 6), ("chief-of-staff", 3))
        for n in range(1, count + 1)]


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout


def plugin(arm):
    return ROOT / f"p{arm.lower()}"


for arm, rev in ARMS.items():
    for rel in FILES:
        to = plugin(arm) / rel
        to.parent.mkdir(parents=True, exist_ok=True)
        to.write_bytes(git("-C", WT, "show", f"{rev}:{rel}"))

env = {
    k: v for k, v in os.environ.items()
    if not k.startswith(("T3CODE", "COPILOT", "CLAUDECODE", "CLAUDE_CODE_", "CHANTIER"))
}


def one(job):
    arm, skill, n = job
    repo = ROOT / f"r{arm.lower()}-{skill[0]}{n}"
    repo.mkdir(parents=True, exist_ok=True)
    git("init", "-b", "main", str(repo))
    (repo / "AGENTS.md").write_text("# scratch\n", encoding="utf-8")
    cmd = [
        "claude", "-p", f"/chantier:{skill}",
        "--plugin-dir", str(plugin(arm)),
        "--setting-sources", "project,local",
        "--strict-mcp-config",
        "--no-session-persistence",
        "--permission-mode", "dontAsk",
        "--model", "claude-sonnet-5-6",
        "--max-turns", "6",
        "--output-format", "stream-json", "--verbose",
        "--allowedTools", "Read", "Skill",
    ]
    p = subprocess.run(cmd, cwd=repo, env=env, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=300)
    calls, loaded = [], False
    for line in p.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("subtype") == "init":
            loaded = any(x.get("name") == "chantier" and Path(x.get("path", "")) == plugin(arm)
                         for x in ev.get("plugins", []))
        msg = ev.get("message")
        content = msg.get("content") if isinstance(msg, dict) else None
        if ev.get("type") == "assistant" and isinstance(content, list):
            calls += [c["input"]["command"] for c in content
                      if c.get("type") == "tool_use" and c.get("input", {}).get("command")]
    return job, repo, loaded, p.returncode, calls


def shown(cmd, repo):
    """The command with the launcher and the folders replaced by short names."""
    cmd = re.sub(r'"[^"]*/skills/chantier/scripts/chantier\.py"', "<launcher>", cmd)
    cmd = cmd.replace(repo.as_posix(), "<its own repo>")
    cmd = re.sub(r'[A-Za-z]:[^" ]*/projects/chantier(?=["\s]|$)', "<real chantier surface folder>", cmd)
    home = Path.home()
    for form in (home.as_posix(), str(home)):
        cmd = cmd.replace(form, "<home>")
    return cmd.replace("\n", " ")[:300]


out = [f"arms: A = {ARMS['A']} (paragraph before round 2), B = {ARMS['B']} (head)"]
tally = {}
with ThreadPoolExecutor(3) as pool:
    for (arm, skill, n), repo, loaded, code, calls in pool.map(one, JOBS):
        launch = [c for c in calls if "chantier.py" in c]
        out.append(f"{arm} {skill} {n} (exit {code}, plugin from the arm's copy: {loaded})")
        out += [f"    {shown(c, repo)}" for c in calls] or ["    (no command)"]
        t = tally.setdefault((arm, skill), {"runs": 0, "with a launcher call": 0, "added --project": 0,
                                           "asked --sync": 0, "--project before the flag": 0})
        t["runs"] += 1
        t["with a launcher call"] += bool(launch)
        t["added --project"] += any("--project" in c for c in launch)
        t["asked --sync"] += any("--sync" in c for c in launch)
        t["--project before the flag"] += any(re.search(r'chantier\.py"?\s+--project', c) for c in launch)
out += [f"{arm} {skill}: {t}" for (arm, skill), t in sorted(tally.items())]
text = "\n".join(out) + "\n"
(HERE / "evidence" / "c11-ab.txt").write_text(text, encoding="utf-8")
print(text)
