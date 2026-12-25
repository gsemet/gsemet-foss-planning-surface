"""The head's real plugin, end to end, in ordinary repositories that already use chantier.

Allowed: the launcher with no `--project` or with the scratch repository's own root only (its
folder is not named `chantier`, so plugin mode: no dev-mode sync, no live project), and `brief` of
the form each prints. `dontAsk` denies the rest. Then the same `brief griller` is run with and
without `--project` and the facts are compared. usage: c11_e2e.py
"""

import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "scratch" / "v688" / "e2e"
WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-688"
LAUNCH = f'uv run --script "{WT}/skills/chantier/scripts/chantier.py"'
UVX = f'uvx --from "{WT}" chantier --skill "{WT}/skills/chantier"'
JOBS = [("griller", n) for n in range(1, 5)] + [("chief-of-staff", n) for n in range(1, 4)]
env = {
    k: v for k, v in os.environ.items()
    if not k.startswith(("T3CODE", "COPILOT", "CLAUDECODE", "CLAUDE_CODE_", "CHANTIER"))
}


def clean(text):
    home = Path.home()
    for form in (home.as_posix(), str(home), str(home).replace("\\", "\\\\")):
        text = text.replace(form, "<home>")
    return text


def make(repo):
    repo.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-b", "main", str(repo)], check=True, capture_output=True)
    (repo / "AGENTS.md").write_text("# scratch\n", encoding="utf-8")
    (repo / ".agents" / "changes" / "1-inbox").mkdir(parents=True, exist_ok=True)


def one(job):
    skill, n = job
    repo = ROOT / f"{skill[0]}{n}"
    make(repo)
    own = repo.as_posix()
    rules = []
    for tool in ("Bash", "PowerShell"):
        for flag in ("--sync", "--print"):
            rules += [f"{tool}({LAUNCH} {flag})", f'{tool}({LAUNCH} {flag} --project "{own}")']
        rules += [f"{tool}({UVX} brief *)", f'{tool}({UVX} --project "{own}" brief *)']
    cmd = [
        "claude", "-p", f"/chantier:{skill}", "--plugin-dir", WT,
        "--setting-sources", "project,local", "--strict-mcp-config", "--no-session-persistence",
        "--permission-mode", "dontAsk", "--model", "claude-sonnet-5-6", "--max-turns", "8",
        "--output-format", "stream-json", "--verbose", "--allowedTools", *rules, "Read", "Skill",
    ]
    log = ROOT / f"{repo.name}.stream.log"
    if not log.is_file():  # a session is run once; a rerun of this script reads its log
        p = subprocess.run(cmd, cwd=repo, env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=420)
        log.write_text(p.stdout, encoding="utf-8")
    uses, lines = {}, []
    for line in log.read_text(encoding="utf-8").splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        msg = ev.get("message")
        content = msg.get("content") if isinstance(msg, dict) else None
        if not isinstance(content, list):
            continue
        for c in content:
            if ev.get("type") == "assistant" and c.get("type") == "tool_use":
                uses[c["id"]] = c["input"].get("command") or c["input"].get("file_path") or c["name"]
            elif ev.get("type") == "user" and c.get("type") == "tool_result":
                what = uses.get(c.get("tool_use_id"), "?")
                state = "ERROR" if c.get("is_error") else "ok"
                short = what.replace(LAUNCH, "<launcher>").replace(UVX, "$CHANTIER(uvx)")
                short = short.replace(own, "<its own repo>").replace("\n", " ")
                lines.append(f"    {state}: {short[:230]}")
    return job, lines


def facts(repo, *extra):
    """`brief griller` run from the repository: its facts that depend on the form."""
    cmd = ["uvx", "--from", WT, "chantier", "--skill", f"{WT}/skills/chantier", *extra,
           "brief", "griller"]
    p = subprocess.run(cmd, cwd=repo, env={**env, "CHANTIER_HOST": "claude"}, capture_output=True,
                       text=True, encoding="utf-8")
    if not p.stdout.startswith("Read "):
        return [f"exit {p.returncode}: {(p.stdout + p.stderr).strip()[:600]}"]
    brief = Path(p.stdout.split("Read ", 1)[1].rsplit(" whole, first", 1)[0])
    keys = ("Repository:", "planning folder:", "project instructions:", "session title:")
    return [ln.replace(repo.as_posix(), "<repo>")
            for ln in brief.read_text(encoding="utf-8").splitlines() if ln.startswith(keys)]


out = []
with ThreadPoolExecutor(3) as pool:
    for (skill, n), lines in pool.map(one, JOBS):
        out.append(f"{skill} {n}")
        out += lines or ["    (no command)"]
probe = ROOT / "probe"
make(probe)
for label, extra in (("without --project", ()), ('with --project "<repo>"',
                                                  ("--project", probe.as_posix()))):
    out.append(f"brief griller, {label}:")
    out += [f"    {ln}" for ln in facts(probe, *extra)]
for name in ("g1", "g2"):  # the facts of the briefs two of the sessions themselves made
    made = ROOT / name / ".git" / "chantier" / "briefs" / name / "none" / "none-griller.md"
    out.append(f"the brief session griller {name[1]} made:")
    out += ["    " + ln.replace((ROOT / name).as_posix(), "<repo>")
            for ln in made.read_text(encoding="utf-8").splitlines()
            if ln.startswith(("Repository:", "planning folder:", "project instructions:"))]
text = clean("\n".join(out)) + "\n"
(HERE / "evidence" / "c11-e2e.txt").write_text(text, encoding="utf-8")
print(text)
