"""C6/C7: real `preflight` through the launcher, scratch repositories, scratch HOME."""

import json
import os
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent / "scratch" / "v688"
WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-688"
LAUNCHER = f"{WT}/skills/chantier/scripts/chantier.py"
RULE = f'uv run --script "{LAUNCHER}" *'
USERHOME = str(Path.home())
TOOLS = ("Bash", "PowerShell")


def sh(cmd, cwd, env=None):
    return subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")


def clean(text):
    for form in (USERHOME.replace("\\", "/"), USERHOME):
        text = text.replace(form, "<home>")
    return text


chan = SCRATCH / "chan"
if not chan.is_dir():
    chan.mkdir()
    sh(["git", "init", "-b", "main", str(chan)], SCRATCH)
    (chan / ".claude-plugin").mkdir()
    (chan / ".claude-plugin" / "plugin.json").write_text('{"name": "chantier"}\n', encoding="utf-8")

filled = json.loads(
    sh(["uv", "run", "--no-sync", "--project", WT, "python", "-I", str(HERE / "p10_rules.py"), "filled"], SCRATCH).stdout
)
print("filled_allow:", len(filled), "rules; launcher rules in it:", sum("chantier.py" in r for r in filled))
both = [f"{t}({RULE})" for t in TOOLS]
removed = 'uv run --script "C:/gone/plugin/skills/chantier/scripts/chantier.py" *'
other = SCRATCH / "other-copy"
other.mkdir(exist_ok=True)
existing = f'uv run --script "{other.as_posix()}/skills/chantier/scripts/chantier.py" *'
without = [r for r in filled if "chantier.py" not in r]
cases = {
    "no-rule": None,
    "filled": filled,
    "broad": without + [f"{t}(uv run --script * *)" for t in TOOLS],
    "removed-folder": filled + [f"{t}({removed})" for t in TOOLS],
    "other-existing-folder": filled + [f"{t}({existing})" for t in TOOLS],
}
log = []
for mode, cwd in (("plugin", SCRATCH / "plain"), ("dev", chan)):
    launch = sh(["uv", "run", "--script", LAUNCHER, "--print"], cwd).stdout.strip()
    print(f"\n== {mode}: --print -> {launch}")
    for name, allow in cases.items():
        home = SCRATCH / f"home-{name}"
        (home / ".claude").mkdir(parents=True, exist_ok=True)
        settings = home / ".claude" / "settings.json"
        if allow is None:
            settings.unlink(missing_ok=True)
        else:
            settings.write_text(json.dumps({"permissions": {"allow": allow}}), encoding="utf-8")
        before = settings.read_bytes() if settings.exists() else None
        env = {k: v for k, v in os.environ.items() if not k.startswith(("T3CODE", "COPILOT"))}
        env.update(HOME=str(home), USERPROFILE=str(home), CLAUDECODE="1", CLAUDE_CODE_ENTRYPOINT="claude-desktop")
        (cwd / "AGENTS.md").write_text("# scratch\n", encoding="utf-8")
        p = sh(["uv", "run", "--script", LAUNCHER, "preflight"], cwd, env)
        after = settings.read_bytes() if settings.exists() else None
        lines = [ln for ln in p.stdout.splitlines() if ln.startswith("P10")]
        p10 = lines[0] if lines else ""
        log.append(f"== {mode} / {name} (exit {p.returncode})\n{p10}\n")
        print(f"-- {name}: exit {p.returncode}; settings unchanged={before == after}; P10 lines={len(lines)}")
        print("   starts:", clean(p10[:60]))
        if not p10:
            print(clean(p.stdout[-800:]), clean(p.stderr[-800:]))
            continue
        print("   names both launcher rules (to add or replacing):", [r in p10 for r in both])
        if name == "broad":
            for t in TOOLS:
                print(f"   {t}(uv run --script * *) replaced by launcher rule:", f"replaced by {t}({RULE})" in p10)
            print("   'no chantier command needs it' in line:", "no chantier command needs it" in p10)
        tail = p10.split("stale chantier rules, remove them by hand:")
        stale = tail[1] if len(tail) > 1 else ""
        stale = stale.split("; renamed")[0]
        if name in ("removed-folder", "other-existing-folder"):
            print("   stale part:", clean(stale)[:420] if stale else "(none)")
        elif stale:
            print("   unexpected stale part:", clean(stale)[:300])
(HERE / "evidence" / "p10-lines.txt").write_text(clean("\n".join(log)), encoding="utf-8")
