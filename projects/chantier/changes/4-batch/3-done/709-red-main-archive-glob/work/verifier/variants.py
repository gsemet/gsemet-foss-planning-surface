"""Write check-only variants of the test into the exported tree (never the worktree)."""

from pathlib import Path

tests = Path(__file__).resolve().parent.parent / "scratch" / "vt" / "skills/chantier/scripts/cli/tests"
source = (tests / "test_open_empty_batch.py").read_text("utf-8")

NEW = """    (first,) = (changes(repo) / "5-archives").glob("*-101-*")
    (second,) = (changes(repo) / "5-archives").glob("*-102-*")
    archived = [first, second]
"""
OLD = """    archived = [next((changes(repo) / "5-archives").glob(f"*{n}-*")) for n in ("101", "102")]
"""
PIN = 'clock.fix("2026-12-31T11:02:00Z")'


def variant(name: str, old: str, new: str) -> None:
    assert source.count(old) == 1, (name, old)
    (tests / f"test_v_{name}.py").write_text(source.replace(old, new), "utf-8", newline="\n")


variant("old1102", NEW, OLD)
variant("new1101", PIN, PIN.replace("11:02", "11:01"))
variant("new1530", PIN, PIN.replace("11:02", "15:30"))
print("3 variants written")
