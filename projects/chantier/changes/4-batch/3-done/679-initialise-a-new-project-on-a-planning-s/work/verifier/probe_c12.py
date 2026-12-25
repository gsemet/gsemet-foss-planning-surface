"""C12 (and C2, C14) by the real flow at the head: a throwaway surface, a public GitHub remote and
the real `gh`. Arguments: the worktree, the scratch folder, the evidence file."""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

worktree, scratch, output = (Path(a).resolve() for a in sys.argv[1:4])
CLI = str(worktree / ".venv" / "Scripts" / "chantier.exe")
URL = "https://github.com/octocat/Hello-World"


def mask(text: str) -> str:
    home = str(Path.home())
    for form, to in (
        (str(scratch), "<scratch>"),
        (scratch.as_posix(), "<scratch>"),
        (home, "<home>"),
        (home.replace("\\", "/"), "<home>"),
    ):
        text = text.replace(form, to)
    return text.replace(Path.home().name, "<user>")


def run(*args: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CHANTIER", "CLAUDE"))}
    env["CHANTIER_CONFIG_HOME"] = str(scratch / "config")
    env["PYTHONUTF8"] = "1"
    return subprocess.run(
        list(args), cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8",
        errors="replace", timeout=300, check=False,
    )


def tree(root: Path) -> dict[str, str]:
    return {
        p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        if p.is_file()
        else ""
        for p in sorted(root.rglob("*"))
        if ".git" not in p.relative_to(root).parts
    }


def block(title: str, p: subprocess.CompletedProcess[str], only: str = "") -> str:
    text = (p.stdout + p.stderr).strip()
    if only:
        text = "\n".join(x for x in text.splitlines() if x.startswith(only))
    return f"## {title} (exit {p.returncode})\n\n```text\n{text}\n```\n"


if scratch.exists():
    shutil.rmtree(scratch, onexc=lambda f, p, e: (os.chmod(p, stat.S_IWRITE), f(p)))
root = scratch / "s"
root.mkdir(parents=True)
run("git", "init", "--quiet", "-b", "main", str(root), cwd=scratch)
project = root / "projects" / "Hello-World"
head = run("git", "-C", str(worktree), "rev-parse", "HEAD", cwd=scratch).stdout.strip()

parts = [
    "# CR-679 C12: real run\n",
    f"Head `{head}`. Real CLI of the worktree, real `gh`, public GitHub remote; `<scratch>` is a "
    "temporary surface, never the owner's.\n",
]
first = run(CLI, "--project", str(project), "init", "--remote", URL, cwd=scratch)
parts.append(block(f"init --remote {URL}", first))
parts.append(block("preflight, the missing-clone line, before the clone", run(
    CLI, "--project", str(project), "preflight", cwd=scratch), only="P8"))
clone = re.search(r'git clone (\S+) "([^"]+)"', first.stdout)
assert clone, "no printed clone command"
cloned = run("git", "clone", clone[1], clone[2], cwd=scratch)
parts.append(block("the printed git clone, as printed", cloned))
before = tree(root)
second = run(CLI, "--project", str(project), "init", cwd=scratch)
parts.append(block("init again", second))
parts.append(f"Second run changed no byte of the surface: {tree(root) == before}\n")
parts.append(block("validate", run(CLI, "--project", str(project), "validate", cwd=scratch)))
parts.append(block("playbook", run(CLI, "--project", str(project), "playbook", cwd=scratch)))
found = run(
    str(worktree / ".venv" / "Scripts" / "python.exe"), "-c",
    "import sys; from chantier.core.repo import Repo; r = Repo.find(project=sys.argv[1], "
    "readonly=True); print('clone', r.clone.as_posix()); print('worktrees', "
    "r.worktrees_root.as_posix() if hasattr(r, 'worktrees_root') else r.worktrees.as_posix()); "
    "print('archive_in_pr', r.archive_in_pr)", str(project), cwd=scratch,
)
parts.append(block("Repo.find on the project", found))
md = (project / "project.md").read_text("utf-8").strip()
yml = (project / "checkout.yml").read_text("utf-8").strip()
parts.append(f"## project.md\n\n```markdown\n{md}\n```\n\n## checkout.yml\n\n```yaml\n{yml}\n```\n")
text = mask("\n".join(parts))
output.write_text(text, "utf-8", newline="\n")
print(text)
