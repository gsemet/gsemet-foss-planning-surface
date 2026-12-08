"""The Verifier's comparison: `just test-changed <base> --list` against the study's rule.

    python -B compare.py <clone> <base>

Derives the changed paths from git by its own commands (working tree against the merge base, plus
untracked files), gives them to `selected(..., "imports")` of CR-580's 02-analyse.py, and compares.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

CR = Path(__file__).resolve().parents[2]
STUDY = CR.parent / "580-cr-dev-speed" / "experiments" / "02-analyse.py"


def run(cwd: Path, *args: str) -> str:
    done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        sys.exit(f"{' '.join(args)}: exit {done.returncode}\n{done.stdout}{done.stderr}")
    return done.stdout


def main() -> int:
    clone, base = Path(sys.argv[1]).resolve(), sys.argv[2]
    spec = importlib.util.spec_from_file_location("study", STUDY)
    study = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(study)

    since = run(clone, "git", "merge-base", base, "HEAD").strip()
    paths = run(clone, "git", "diff", "--name-only", "--no-renames", since).splitlines()
    paths += run(clone, "git", "ls-files", "--others", "--exclude-standard").splitlines()
    wanted = study.selected(study.test_files(clone), paths, "imports")

    said = run(clone, "just", "test-changed", base, "--list").splitlines()
    head = next(i for i, line in enumerate(said) if line.startswith("base "))
    got = {"tests/" + p.rsplit("/", 1)[1] for p in said[head + 1 :] if p.endswith(".py")}

    print("changed paths:", ", ".join(sorted(set(paths))) or "(none)")
    print("script:", said[head])
    print(f"study: {len(wanted)} files; script --list: {len(got)} files")
    print("only in script:", sorted(got - wanted))
    print("only in study:", sorted(wanted - got))
    print("EQUAL" if got == wanted else "DIFFERENT")
    for name in sorted(got):
        print("  ", name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
