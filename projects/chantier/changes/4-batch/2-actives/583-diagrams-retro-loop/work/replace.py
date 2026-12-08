"""Apply exact, one-match replacements to the docs files; write nothing if any one fails.

Used by the edit_*.py scripts of this folder: each gives DOCS and a list of (file, old, new).
"""

from __future__ import annotations

from pathlib import Path

DOCS = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-34-CR-583/docs")


def apply(edits: list[tuple[str, str, str]]) -> None:
    texts: dict[str, str] = {}
    errors: list[str] = []
    for name, old, new in edits:
        if name not in texts:
            texts[name] = (DOCS / name).read_bytes().decode("utf-8")
        text = texts[name]
        eol = "\r\n" if "\r\n" in text else "\n"
        old_e, new_e = old.replace("\n", eol), new.replace("\n", eol)
        count = text.count(old_e)
        if count != 1:
            errors.append(f"{name}: {count} matches for {old[:80]!r}")
            continue
        texts[name] = text.replace(old_e, new_e)
    if errors:
        raise SystemExit("\n".join(errors))
    for name, text in texts.items():
        (DOCS / name).write_bytes(text.encode("utf-8"))
        print("wrote", name)
