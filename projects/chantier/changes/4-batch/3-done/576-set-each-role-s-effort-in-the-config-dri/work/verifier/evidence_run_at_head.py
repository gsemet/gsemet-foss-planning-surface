"""Save `playbook`'s output from the base and from the head on a throwaway project.

Usage: python evidence_run.py <worktree> <out file>
"""

import io
import os
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

HEAD = "# test configuration\n"
CASES = {
    "claude": [
        ("no effort set", None),
        ("coder effort low", "coder:\n  effort: low\n"),
        ("cr-driver effort default (taken back)", "cr-driver:\n  effort: default\n"),
        ("effort not in the list", "coder:\n  effort: huge\n"),
        ("control: an unknown model, same file", "coder:\n  model: nope\n"),
    ],
    "copilot": [("an effort on Copilot", "coder:\n  effort: low\n")],
}


def config(host: str, roles: str) -> str:
    body = "".join(f"      {line}\n" for line in roles.splitlines())
    return f"hosts:\n  {host}:\n    roles:\n{body}"


def run(source: Path, project: Path, home: Path, host: str) -> list[str]:
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CHANTIER", "CLAUDE"))}
    env |= {
        "PYTHONPATH": str(source / "skills/chantier/scripts/cli/src"),
        "CHANTIER_CONFIG_HOME": str(home),
        "CHANTIER_HOST": host,
        "PYTHONUTF8": "1",
    }
    argv = [sys.executable, "-m", "chantier", "--project", str(project), "playbook"]
    done = subprocess.run(
        [*argv, "--host", host],
        env=env,
        cwd=project,
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    text = done.stdout + done.stderr
    text = re.sub(r"in the project .*?[.]$", "in the project <project>.", text, flags=re.M)
    return [f"exit {done.returncode}", *text.rstrip().splitlines()]


def main() -> None:
    worktree, out = Path(sys.argv[1]), Path(sys.argv[2])
    lines: list[str] = []
    with tempfile.TemporaryDirectory(dir=Path(sys.argv[3]).resolve()) as tmp:
        root = Path(tmp).resolve()
        base, home, project = root / "base", root / "home", root / "project"
        for folder in (base, home, project):
            folder.mkdir()
        archive = subprocess.run(
            ["git", "-C", str(worktree), "archive", "1e2d4754", "skills", "config", "agents",
             "com.github.copilot", ".claude-plugin", "pyproject.toml"],
            capture_output=True,
            check=True,
        )
        with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as tar:
            tar.extractall(base, filter="data")
        subprocess.run(["git", "init", "-q", str(project)], check=True)
        (project / "AGENTS.md").write_text("# test\n", encoding="utf-8")
        for host, cases in CASES.items():
            for title, roles in cases:
                own = project / "chantier.yaml"
                own.unlink(missing_ok=True)
                if roles:
                    own.write_text(HEAD + config(host, roles), encoding="utf-8")
                for name, source in (("base", base), ("head", worktree)):
                    if roles and name == "base" and "control" not in title:
                        continue
                    lines += [f"## {host}: {title} ({name})", *run(source, project, home, host), ""]
    out.write_text("\n".join(lines), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
