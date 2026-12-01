"""The base CLI reads records the head wrote (a copy of two head probe projects); needs the
probe dirs `hA` (flow.py head second_release) and `hD` (flow.py head acted)."""
import os, re, shutil, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = "<worktree>/.venv/Scripts/python.exe"
BASE = HERE / "base"
out = ["base CLI b600ec4f on a copy of records written by the head CLI 00b7fed"]
for case, what in (("hA", "two releases in one batch"), ("hD", "an abandoned release")):
    dest = HERE / "k" / f"old-{case}"
    shutil.rmtree(dest, ignore_errors=True)
    shutil.copytree(HERE / case / "proj" / ".agents", dest / ".agents")
    shutil.copy(HERE / case / "proj" / "AGENTS.md", dest / "AGENTS.md")
    subprocess.run(["git", "init", "--quiet", "--initial-branch=main", str(dest)], check=True)
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(("CHANTIER", "CLAUDE", "UV_"))}
    env.update(CHANTIER_HOST="claude", CLAUDE_CODE_SESSION_ID="uuid-chief", CHANTIER_CLAUDE_PROJECTS=str(HERE / case / "claude-projects"), PYTHONPATH=str(BASE / "skills/chantier/scripts/cli/src"), CHANTIER_SKILL_DIR=str(BASE / "skills/chantier"),
               CHANTIER_CONFIG_HOME=str(HERE / "k" / "old-config"), PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    out += ["", f"== {case}: {what} =="]
    for side, root in (("base", BASE), ("head", Path("<worktree>"))):
      env.update(PYTHONPATH=str(root / "skills/chantier/scripts/cli/src"), CHANTIER_SKILL_DIR=str(root / "skills/chantier"))
      out.append(f"-- {side} CLI")
      for args in (("status",), ("next", "--epoch", "1")) + ((("close",),) if case == "hD" else ()):
        p = subprocess.run([PY, "-m", "chantier", *args], env=env, cwd=dest,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        out.append(f"$ chantier {' '.join(args)}  -> exit {p.returncode}")
        out += [f"  {l}" for l in (p.stdout + p.stderr).splitlines() if not l.strip().startswith(("another session", "watch:"))]
text = chr(10).join(out).replace(chr(92) * 2, "/").replace(chr(92), "/")
for path, word in (((HERE / "k").as_posix(), "<copy>"), (BASE.as_posix(), "<scratch>/base"), (HERE.as_posix(), "<scratch>"),
                   ("<worktree>", "<worktree>"), (Path.home().as_posix(), "<home>")):
    text = re.sub(re.escape(path), word, text, flags=re.IGNORECASE)
text = re.sub(re.escape(Path.home().name), "<user>", text, flags=re.IGNORECASE)
(HERE.parents[1] / "verifier/evidence/old-build-reads-head.log").write_text(text + chr(10), encoding="utf-8", newline=chr(10))
print(text)
