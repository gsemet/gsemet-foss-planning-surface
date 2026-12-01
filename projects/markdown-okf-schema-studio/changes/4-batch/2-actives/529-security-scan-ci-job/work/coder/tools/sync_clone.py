"""Copy the uncommitted changes of the worktree into the throwaway clone and commit them there.

Usage: python sync_clone.py <worktree> <clone> <message>. The clone has no remote: nothing is pushed.
"""

import shutil
import subprocess
import sys
from pathlib import Path


def git(root: Path, *arguments: str) -> str:
    return subprocess.run(["git", "-C", str(root), *arguments], check=True, capture_output=True, encoding="utf-8").stdout


def main() -> None:
    source, clone, message = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    assert (clone / ".git").is_dir() and not git(clone, "remote").strip(), "not the throwaway clone"
    names = [name for name in git(source, "ls-files", "-z", "-m", "-o", "--exclude-standard").split("\0") if name]
    for name in names:
        target = clone / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / name, target)
    git(clone, "add", "-A")
    git(clone, "commit", "--quiet", "--allow-empty", "-m", message,
        "-m", "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>")
    print(f"copied {len(names)} files; head {git(clone, 'rev-parse', '--short', 'HEAD').strip()}")
    print("status:", git(clone, "status", "--porcelain").strip() or "clean")


if __name__ == "__main__":
    main()
