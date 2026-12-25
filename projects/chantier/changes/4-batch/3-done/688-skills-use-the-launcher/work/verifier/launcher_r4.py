"""Round 4, at 519c84bb: the real launcher, both orders of its flag and `--project`, plugin and
dev mode (C3, C4 too), a command's own flag, and `--project` with no planning surface.

Writes only under work/scratch/v688r4 (its own git repositories). The dev mode's `--sync` runs on
the worktree's own `.venv` (the launcher's plugin root), never the main checkout's.
"""

import os
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "scratch" / "v688r4"
WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-688"
LAUNCHER = f"{WT}/skills/chantier/scripts/chantier.py"
LINE = f'uv run --script "{LAUNCHER}"'
ENV = {
    k: v for k, v in os.environ.items()
    if not k.startswith(("T3CODE", "COPILOT", "CLAUDECODE", "CLAUDE_CODE_", "CHANTIER"))
}
ENV["CHANTIER_HOST"] = "claude"
HOME = str(Path.home())
OUT = []


def clean(text):
    for form in (HOME.replace("\\", "/"), HOME.replace("\\", "\\\\"), HOME):
        text = text.replace(form, "<home>")
    return text.replace(ROOT.as_posix().replace(HOME.replace("\\", "/"), "<home>"), "<scratch>")


def say(text=""):
    OUT.append(clean(text))


def init(path, *files):
    if not (path / ".git").exists():
        path.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "init", "-b", "main", str(path)], check=True, capture_output=True)
    for name in files:
        f = path / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("# scratch\n", encoding="utf-8")
    return path


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=300, shell=isinstance(cmd, str))


def run(args, cwd, show=True):
    p = sh(["uv", "run", "--script", LAUNCHER, *args], cwd)
    text = (p.stdout.strip() or p.stderr.strip()).replace("\n", " | ")
    if show:
        say(f"  {' '.join(args)} -> exit {p.returncode}: {text[-300:]}")
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def venv_stamp():
    venv = Path(WT) / ".venv"
    files = [p for p in venv.rglob("*") if p.is_file() and p.suffix != ".pyc"]
    return len(files), max(p.stat().st_mtime_ns for p in files)


plain = init(ROOT / "plain", "AGENTS.md")
surface = init(ROOT / "surface", "projects/demo/changes/README.md")
dev = init(ROOT / "surfdev", "projects/chantier/changes/README.md")
demo = (surface / "projects" / "demo").as_posix()
chan = (dev / "projects" / "chantier").as_posix()


def orders(flag, folder):
    return [
        [flag, "--project", folder],
        ["--project", folder, flag],
        [f"--project={folder}", flag],
        [flag, f"--project={folder}"],
        ["--profile", "local", "--project", folder, flag],
        ["--project", folder, "--profile", "local", flag],
    ]


for title, folder, cwd in (("plugin mode, planning surface", demo, plain),
                           ("dev mode, planning surface", chan, Path(WT))):
    say(f"== {title}: --project {folder}")
    before = venv_stamp()
    for flag in ("--print", "--sync"):
        results = {run(a, cwd)[:2] for a in orders(flag, folder)}
        say(f"  {flag}: distinct (exit, stdout) over the six orders: {len(results)}")
    say(f"  worktree .venv (files, newest mtime) unchanged by these calls: {before == venv_stamp()}")

say("== no surface, no --project (cwd plain repository)")
run(["--print"], plain)
run(["--sync"], plain)

say("== a command's own flag, or an option's value, reaches the CLI (no line printed, no sync)")
for args in (
    ["--project", demo, "status", "--print"],
    ["--project", demo, "status", "--sync"],
    ["status", "--print"],
    ["--profile", "--print", "--project", demo, "status"],
    ["--version", "--sync"],
):
    run(args, plain)

say("== --project added with no surface: both orders, then the printed line run as is")
own = plain.as_posix()
printed = set()
for args in (["--print", "--project", own], ["--project", own, "--print"]):
    printed.add(run(args, plain)[1])
run(["--project", own, "--sync"], plain)
say(f"  distinct printed lines: {len(printed)}")
line = printed.pop()
for tail in ("seat", "brief griller"):
    p = sh(f"{line} {tail}", plain)
    say(f"  <printed line> {tail} -> exit {p.returncode}: {(p.stdout.strip() or p.stderr.strip()).replace(chr(10), ' | ')[:260]}")


def cli_fact(printed_line, cwd, label):
    for tail in ("seat", "brief griller"):
        p = sh(f"{printed_line} {tail}", cwd)
        say(f"  <printed line> {tail} -> exit {p.returncode}: {(p.stdout.strip() or p.stderr.strip()).replace(chr(10), ' | ')[:260]}")
    if p.returncode:
        return
    brief = Path(p.stdout.split("Read ", 1)[1].rsplit(" whole, first", 1)[0])
    facts = [ln for ln in brief.read_text(encoding="utf-8").splitlines() if ln.startswith("CLI ($CHANTIER): ")]
    for f in facts:
        say(f"  {label} brief: {f}")
        say(f"  brief's CLI fact == printed line + ' <command>', character for character: {f == f'CLI ($CHANTIER): {printed_line} <command>'}")


say("== C3 (dev mode): printed line against the brief's cli: fact")
line = run(["--print", "--project", chan], Path(WT))[1]
cli_fact(line, plain, "dev")
say("== C4 (plugin mode): printed line against the brief's cli: fact, --sync")
run(["--sync"], plain)
line = run(["--print"], plain)[1]
cli_fact(line, plain, "plugin")

p = sh(["git", "-C", WT, "status", "--porcelain"], plain)
say(f"== worktree git status --porcelain: {p.stdout.strip() or '(empty)'}")

text = "\n".join(OUT) + "\n"
(HERE / "evidence" / "launcher-r4.txt").write_text(text, encoding="utf-8")
print(text)
