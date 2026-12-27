"""Reproduce the known gaps the PR description states and no earlier proof covers.

Usage: vdesc_probe.py <worktree> <empty scratch folder>
"""

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from probe_lib2 import CORE, EXPORT, V, build, commit, run, say, write  # noqa: E402


def fresh(name):
    project = V / name
    project.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(project)], check=True)
    run(project, "init", "requirements", show=False)
    build(project)
    return project


MOVE = ("move", f"{CORE}-001", "--scope", "export", "--path", "requirements")

say("=== outside: source folder given as an absolute path outside the project")
project = fresh("outside")
away = V / "away-src"
write(away / "away.py", f"# @implements_req {CORE}-001\n")
config = project / "requirements/config.yml"
config.write_text(
    config.read_text(encoding="utf-8").replace("source_dirs: [src]", f"source_dirs: [src, '{away.as_posix()}']"),
    encoding="utf-8",
)
commit(project)
code, out, err = run(project, *MOVE, "--yes")
say(f"marker after the move: {(away / 'away.py').read_text(encoding='utf-8').strip()}")
say(f"output mentions the folder or the file: {'away' in out + err}")

say("=== case: case-insensitive markers.id_pattern, ID written in lower case")
project = fresh("case")
config = project / "requirements/config.yml"
text, count = re.subn(r"(?m)^(\s*id_pattern: )'(\[A-Za-z\].*)'$", r"\1'(?i)\2'", config.read_text(encoding="utf-8"))
say(f"id_pattern lines made case-insensitive: {count}")
config.write_text(text, encoding="utf-8")
lower = f"{CORE}-001".lower()
write(project / "src/lower.py", f"# @implements_req {lower}\n")
write(project / "docs/lower.md", f"See {lower}.\n")
commit(project)
code, out, err = run(project, *MOVE, "--yes")
say(f"lower-case marker after the move: {(project / 'src/lower.py').read_text(encoding='utf-8').strip()}")
say(f"lower-case files listed: {'lower.py' in out or 'lower.md' in out}")

say("=== empty: an empty scopes: key")
project = fresh("empty")
config = project / "requirements/config.yml"
text = config.read_text(encoding="utf-8")
config.write_text(text[: text.index("scopes:\n")] + "scopes:\n", encoding="utf-8")
code, out, err = run(project, *MOVE, show=False)
say(f"$ okfreq {' '.join(MOVE)}   -> exit {code}")
say("\n".join(err.rstrip().splitlines()[-4:]) or out)
say(f"'unknown scope' in output: {'unknown scope' in out + err}")
