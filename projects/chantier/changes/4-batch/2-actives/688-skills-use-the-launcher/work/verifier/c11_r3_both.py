"""C11: a new Claude Code session on the head, plugin mode, in a throwaway repository.

usage: c11_session.py <skill> <name> [brief]
Permissions: the two exact launcher calls (and, with `brief`, `$CHANTIER brief ...`), Read, Skill;
`dontAsk` denies the rest. No user settings are loaded, nothing is persisted.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
skill, name = sys.argv[1], sys.argv[2]
repo = HERE.parent / "scratch" / "v688" / name
if not repo.is_dir():
    repo.mkdir(parents=True)
    subprocess.run(["git", "init", "-b", "main", str(repo)], check=True, capture_output=True)
    (repo / "AGENTS.md").write_text("# scratch\n", encoding="utf-8")
WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-688"
LAUNCH = f'uv run --script "{WT}/skills/chantier/scripts/chantier.py"'
surface = "surface" in sys.argv[3:]
prompt = f"/chantier:{skill}"
tails = [""]
if surface:  # a throwaway planning surface with one project, `demo` (made beforehand)
    repo = HERE.parent / "scratch" / "v688" / "surface"
    demo = (repo / "projects" / "demo").as_posix()
    prompt += f" The session's project is {demo} , in the planning surface {repo.as_posix()} ."
    tails = [f' --project "{demo}"']
rules = [f"{t}({LAUNCH} {flag}{tail})" for t in ("Bash", "PowerShell") for flag in ("--sync", "--print") for tail in tails]
if surface:  # also the order the sessions wrote, so the launcher itself answers it (plugin mode)
    rules += [f"{t}({LAUNCH}{tail} {flag})" for t in ("Bash", "PowerShell") for flag in ("--sync", "--print") for tail in tails]
if "brief" in sys.argv[3:]:
    rules += [
        f'{t}(uvx --from "{WT}" chantier --skill "{WT}/skills/chantier"{tail} brief *)'
        for t in ("Bash", "PowerShell") for tail in tails
    ]
cmd = [
    "claude", "-p", prompt,
    "--plugin-dir", WT,
    "--setting-sources", "project,local",
    "--strict-mcp-config",
    "--no-session-persistence",
    "--permission-mode", "dontAsk",
    "--model", "claude-sonnet-5-6",
    "--max-turns", "10",
    "--output-format", "stream-json", "--verbose",
    "--allowedTools", *rules, "Read", "Skill",
]
env = {
    k: v for k, v in os.environ.items()
    if not k.startswith(("T3CODE", "COPILOT", "CLAUDECODE", "CLAUDE_CODE_", "CHANTIER"))
}
p = subprocess.run(cmd, cwd=repo, env=env, capture_output=True, text=True, encoding="utf-8",
                   errors="replace", timeout=570)
(HERE.parent / "scratch" / "v688" / f"{name}.stream.log").write_text(p.stdout, encoding="utf-8")
home = str(Path.home())


def clean(text):
    for form in (home.replace("\\", "/"), home, home.replace("\\", "\\\\")):
        text = text.replace(form, "<home>")
    return text


out = [f"== /chantier:{skill} (exit {p.returncode}), allowed: {len(rules)} command rules, Read, Skill"]
uses = {}
for line in p.stdout.splitlines():
    try:
        ev = json.loads(line)
    except ValueError:
        continue
    if ev.get("type") == "system" and ev.get("subtype") == "init":
        plugins = [(x.get("name"), x.get("path")) for x in ev.get("plugins", [])]
        out.append(f"model={ev.get('model')} mode={ev.get('permissionMode')} plugins={plugins}")
    msg = ev.get("message")
    content = msg.get("content") if isinstance(msg, dict) else None
    if ev.get("type") == "assistant" and isinstance(content, list):
        for c in content:
            if c.get("type") == "tool_use":
                i = c.get("input", {})
                what = i.get("command") or i.get("file_path") or i.get("skill") or json.dumps(i)[:200]
                uses[c["id"]] = f"{c['name']}: {what}"
            elif c.get("type") == "text" and c.get("text", "").strip():
                out.append("  say: " + c["text"].strip()[:500].replace("\n", " "))
    if ev.get("type") == "user" and isinstance(content, list):
        for c in content:
            if isinstance(c, dict) and c.get("type") == "tool_result":
                r = c.get("content")
                if isinstance(r, list):
                    r = " ".join(x.get("text", "") for x in r if isinstance(x, dict))
                label = uses.get(c.get("tool_use_id"), "?")
                state = "ERROR" if c.get("is_error") else "ok"
                first = str(r).strip().replace("\n", " ")
                first = first[:220] if label.startswith(("Bash", "PowerShell")) else first[:80]
                out.append(f"- {label}\n    -> {state}: {first}")
    if ev.get("type") == "result":
        out.append(f"result: {ev.get('subtype')} turns={ev.get('num_turns')} denials={len(ev.get('permission_denials') or [])}")
if p.stderr.strip():
    out.append("[stderr] " + p.stderr.strip()[-600:])
text = clean("\n".join(out)) + "\n"
(HERE / "evidence" / f"c11-{name}.txt").write_text(text, encoding="utf-8")
print(text)
