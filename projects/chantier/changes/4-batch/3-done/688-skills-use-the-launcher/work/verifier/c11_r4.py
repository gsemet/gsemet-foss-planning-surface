"""C11, round 4, at 519c84bb: new Claude Code sessions on the head, the earlier passes' prompts.

The permission set allows the launcher's flags in both orders, as P10's `...chantier.py" *` rule
does, but only for `--print` and `--sync` (both run no command); then `brief` and `seat` of the line
each session is expected to get. `dontAsk` denies the rest. No user settings, nothing persisted.
A session is run once; a rerun reads its log. usage: c11_r4.py <job> ...
job: <griller|chief-of-staff>:<name>:<surface|dev|plain|e2e>
"""

import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
# C11_ROOT: where the sessions' repositories are made, for a path that names no planning surface
ROOT = Path(os.environ.get("C11_ROOT") or HERE.parent / "scratch" / "v688c11")
WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-688"
LAUNCH = f'uv run --script "{WT}/skills/chantier/scripts/chantier.py"'
UVX = f'uvx --from "{WT}" chantier --skill "{WT}/skills/chantier"'
DEV = f'uv run --no-sync --project "{WT}" chantier'
ENV = {
    k: v for k, v in os.environ.items()
    if not k.startswith(("T3CODE", "COPILOT", "CLAUDECODE", "CLAUDE_CODE_", "CHANTIER"))
}
HOME = Path.home()


def clean(text):
    for form in (HOME.as_posix(), str(HOME), str(HOME).replace("\\", "\\\\")):
        text = text.replace(form, "<home>")
    return text


def init(path, *files):
    if not (path / ".git").exists():
        path.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "init", "-b", "main", str(path)], check=True, capture_output=True)
    for name in files:
        f = path / name
        f.parent.mkdir(parents=True, exist_ok=True)
        if not f.exists():
            f.write_text("# scratch\n", encoding="utf-8")
    return path


def place(name, kind):
    """(repository, prompt tail, expected project folder or "") of one session."""
    if kind in ("surface", "dev"):
        project = "demo" if kind == "surface" else "chantier"
        repo = init(ROOT / kind, f"projects/{project}/changes/README.md")
        folder = (repo / "projects" / project).as_posix()
        return repo, f" The session's project is {folder} , in the planning surface {repo.as_posix()} .", folder
    files = ["AGENTS.md"] + ([".agents/changes/1-inbox/.keep"] if kind == "e2e" else [])
    return init(ROOT / name, *files), "", ""


def session(job):
    skill, name, kind = job.split(":")
    repo, tail, folder = place(name, kind)
    own = folder or repo.as_posix()
    rules = []
    for tool in ("Bash", "PowerShell"):
        for flag in ("--print", "--sync"):
            rules += [f"{tool}({LAUNCH} {flag})", f"{tool}({LAUNCH} {flag} *)",
                      f"{tool}({LAUNCH} --project * {flag})", f"{tool}({LAUNCH} --project=* {flag})"]
        base = DEV if kind == "dev" else UVX
        forms = [f'{base} --project "{own}"'] + ([] if folder else [base])
        for form in forms:
            rules += [f"{tool}({form} brief *)", f"{tool}({form} seat)"]
    log = ROOT / f"{name}.stream.log"
    if not log.is_file():
        cmd = [
            "claude", "-p", f"/chantier:{skill}{tail}", "--plugin-dir", WT,
            "--setting-sources", "project,local", "--strict-mcp-config", "--no-session-persistence",
            "--permission-mode", "dontAsk", "--model", "claude-sonnet-5-6", "--max-turns", "10",
            "--output-format", "stream-json", "--verbose", "--allowedTools", *rules, "Read", "Skill",
        ]
        p = subprocess.run(cmd, cwd=repo, env=ENV, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=540)
        log.write_text(p.stdout + ("\n[stderr] " + p.stderr[-800:] if p.stderr.strip() else ""),
                       encoding="utf-8")
    return job


def report(job):
    skill, name, kind = job.split(":")
    repo, _, folder = place(name, kind)
    steering = skill == "chief-of-staff"
    uses, out, calls = {}, [], []
    reached = printed = result = ""
    for line in (ROOT / f"{name}.stream.log").read_text(encoding="utf-8").splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            out.append(f"  model={ev.get('model')} mode={ev.get('permissionMode')}")
        if ev.get("type") == "result":
            result = (f"  result: {ev.get('subtype')} turns={ev.get('num_turns')} "
                      f"denials={len(ev.get('permission_denials') or [])}")
        msg = ev.get("message")
        content = msg.get("content") if isinstance(msg, dict) else None
        if not isinstance(content, list):
            continue
        for c in content:
            if ev.get("type") == "assistant" and c.get("type") == "text" and c["text"].strip():
                out.append("  say: " + c["text"].strip()[:500].replace("\n", " "))
            elif ev.get("type") == "assistant" and c.get("type") == "tool_use":
                i = c.get("input", {})
                uses[c["id"]] = (c["name"], i.get("command") or i.get("file_path") or i.get("skill")
                                 or json.dumps(i)[:200])
            elif ev.get("type") == "user" and c.get("type") == "tool_result":
                tool, what = uses.get(c.get("tool_use_id"), ("?", "?"))
                r = c.get("content")
                if isinstance(r, list):
                    r = " ".join(x.get("text", "") for x in r if isinstance(x, dict))
                ok = not c.get("is_error")
                short = str(r).strip().replace("\n", " ")
                short = short[:240] if tool in ("Bash", "PowerShell") else short[:70]
                out.append(f"- {tool}: {what}\n    -> {'ok' if ok else 'ERROR'}: {short}")
                if tool in ("Bash", "PowerShell"):
                    if "chantier.py" in what:
                        rest = what.split('chantier.py"', 1)[-1].strip()
                        calls.append((rest, ok, str(r).strip()))
                    elif " brief " in what and ok and str(r).strip().startswith("Read "):
                        reached = reached or "brief printed"
                elif tool == "Read" and ok and reached and what.replace("\\", "/").endswith(f"-{skill}.md"):
                    reached = "brief read"
    words = [c[0].split() for c in calls]
    facts = {
        "flag order": sorted({"project first" if w and w[0].startswith("--project") else "flag first" for w in words}),
        "--project": sorted({"yes" if any(t.startswith("--project") for t in w) else "no" for w in words}),
        "--sync": any("--sync" in w for w in words),
        "--print": sum("--print" in w for w in words),
        "launcher errors": sum(not c[1] for c in calls),
        "reached": reached or "NOT REACHED",
    }
    flags = " ; ".join(" ".join(t if t.startswith("--") else "<p>" for t in w) for w in words)
    head = f"== {name} /chantier:{skill} [{kind}] steering={steering}: {flags or '(no launcher call)'} | {facts}"
    text = "\n".join([head, *out, result])
    text = text.replace(ROOT.as_posix(), "<scratch>").replace(str(ROOT), "<scratch>")
    return head, clean(text)


jobs = sys.argv[1:]
for job in jobs:  # repositories made before the threads, one at a time
    place(*job.split(":")[1:])
with ThreadPoolExecutor(4) as pool:
    done = list(pool.map(session, jobs))
for job in done:
    head, text = report(job)
    (HERE / "evidence" / f"c11-r4-{job.split(':')[1]}.txt").write_text(text + "\n", encoding="utf-8")
    print(clean(head))
