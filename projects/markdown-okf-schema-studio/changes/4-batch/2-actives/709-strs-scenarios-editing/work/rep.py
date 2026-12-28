"""Exact text replacements in worktree files, keeping each file's line endings.

Usage: python -I rep.py <worktree>  (reads from stdin a Python file defining
EDITS = [(path, old, new), ...]; `old` must occur exactly once).
Shortcuts: MARK(path, anchor, *ids) adds `// @tests_req` lines above the line holding
`anchor` (which must occur once); ids look like "004#S4".
"""
import pathlib
import sys

worktree = pathlib.Path(sys.argv[1])
EDITS: list = []


def MARK(path: str, anchor: str, *ids: str) -> None:
    EDITS.append((path, anchor, ids))


exec(sys.stdin.buffer.read().decode("utf-8"), {"EDITS": EDITS, "MARK": MARK})

texts: dict = {}
crlf: dict = {}
failed = 0
for path, old, new in EDITS:
    if path not in texts:
        raw = (worktree / path).read_bytes().decode("utf-8")
        crlf[path] = "\r\n" in raw
        texts[path] = raw.replace("\r\n", "\n")
    text = texts[path]
    if text.count(old) != 1:
        print(f"NOT APPLIED {path}: {old[:90]!r} occurs {text.count(old)} times")
        failed += 1
        continue
    if isinstance(new, tuple):
        at = text.rfind("\n", 0, text.index(old)) + 1
        indent = text[at:len(text[:at]) + len(text[at:]) - len(text[at:].lstrip(" "))]
        lines = "".join(f"{indent}// @tests_req SwRS-MDOKFSTUDIO-EDIT-{i}\n" for i in new)
        texts[path] = text[:at] + lines + text[at:]
    else:
        texts[path] = text.replace(old, new)
for path, text in texts.items():
    if crlf[path]:
        text = text.replace("\n", "\r\n")
    (worktree / path).write_bytes(text.encode("utf-8"))
    print(path, text.count("\n"), "lines")
sys.exit(1 if failed else 0)
