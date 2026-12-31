"""Byte delta of the plain rename on each card. Read only. Usage: python -I delta.py <worktree>"""

import re
import sys
from pathlib import Path

RULES = (
    (r"Chief([\s>#*]+)of\1Staff|Chief of Staff", "Site Manager"),
    (r"chief-of-staff", "site-manager"),
    (r"\bCoS\b", "SM"),
    (r"message-chief", "message-site-manager"),
    (r"(refused-push|refused-rebase|release|stack-changes)-chief", r"\1-site-manager"),
    (r"\b[Tt]he Chief\b", "the Site Manager"),
)

refs = Path(sys.argv[1]) / "skills" / "chantier" / "references"
for path in sorted(refs.glob("*.md")):
    old = path.read_text(encoding="utf-8")
    new = old
    for pattern, repl in RULES:
        new = re.sub(pattern, repl, new)
    delta = len(new.encode()) - len(old.encode())
    if new != old:
        print(f"{delta:+5d} {path.name} ({len(old.encode())} bytes)")
