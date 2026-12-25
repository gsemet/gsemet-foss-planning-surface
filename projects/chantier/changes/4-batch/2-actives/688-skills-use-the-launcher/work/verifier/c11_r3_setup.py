"""Make the throwaway planning surface with one project, `demo`, that c11_session.py expects."""

import subprocess
from pathlib import Path

repo = Path(__file__).resolve().parent.parent / "scratch" / "v688" / "surface"
changes = repo / "projects" / "demo" / "changes"
changes.mkdir(parents=True, exist_ok=True)
(changes / "README.md").write_text("# demo\n", encoding="utf-8")
subprocess.run(["git", "init", "-b", "main", str(repo)], check=True, capture_output=True)
print("ok")
