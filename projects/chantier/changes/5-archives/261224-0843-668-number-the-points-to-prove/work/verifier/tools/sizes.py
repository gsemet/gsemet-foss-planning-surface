"""Read-only byte count of the references folders: sizes.py <tree>

Same count as test_help_topics.py (CRLF as LF), without running the test."""

import sys
from pathlib import Path

skill = Path(sys.argv[1]) / "skills" / "chantier"
for folder in ("references/topics", "references"):
    total = sum(
        len(p.read_bytes().replace(b"\r\n", b"\n"))
        for p in (skill / folder).rglob("*")
        if p.is_file()
    )
    print(f"{folder}: {total:,}")
