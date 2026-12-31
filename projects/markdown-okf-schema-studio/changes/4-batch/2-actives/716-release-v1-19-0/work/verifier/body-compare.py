"""Compare the rendered parts of the posted body with the committed files. Usage: <body> <release-folder>."""

import re
import sys
from pathlib import Path

body = Path(sys.argv[1]).read_text(encoding="utf-8").replace("\r\n", "\n")
folder = Path(sys.argv[2])
for heading, name, nxt in (
    ("# 📰 Release notes (rendered)", "release-notes.md", "# 🐦 Announcement thread (rendered)"),
    ("# 🐦 Announcement thread (rendered)", "tweet.md", "🤖 Generated with"),
):
    part = body.split(heading, 1)[1].split(nxt, 1)[0].strip()
    part = re.sub(r"\n---\s*$", "", part).strip()
    shas = set(re.findall(r"/media/gsemet/markdown-okf-schema-studio/([0-9a-f]{40})/", part))
    part = re.sub(r"https://media\.githubusercontent\.com/media/gsemet/markdown-okf-schema-studio/[0-9a-f]{40}/docs/releases-notes/2026-12-31-v1\.19\.0/", "", part)
    part = re.sub(r"Image: !\[([^\]]+)\]\(\1\)", r"Image: \1", part)
    want = (folder / name).read_text(encoding="utf-8").replace("\r\n", "\n").strip()
    print(name, "equal" if part == want else "DIFFERENT", "image links at", sorted(shas))
