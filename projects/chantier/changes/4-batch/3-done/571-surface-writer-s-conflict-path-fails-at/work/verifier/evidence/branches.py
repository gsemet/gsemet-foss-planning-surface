import sys
from pathlib import Path

src = Path(sys.argv[1]).read_text(encoding="utf-8")
here = Path(__file__).resolve().parent


def make(name: str, old: str, new: str) -> None:
    assert src.count(old) == 1, old
    (here / name).write_text(src.replace(old, new), encoding="utf-8")


make("nostop.py", '["git", "rebase", "origin/main"], cwd=w.surface', '["git", "rebase", "HEAD"], cwd=w.surface')
make("nocontinue.py", '            w.sh("git", "add", rel, cwd=w.surface)\n            resolved =', '            resolved =')
