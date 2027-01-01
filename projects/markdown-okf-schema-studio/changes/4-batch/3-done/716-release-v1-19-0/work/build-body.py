"""Write the release PR body from the committed drafts. Usage: <worktree> <work folder> <head sha>."""

import re
import sys
from pathlib import Path

worktree, work, head = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
folder = "docs/releases-notes/2026-12-31-v1.19.0"
base = f"https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/{head}/{folder}"


def rewrite(name: str) -> str:
    text = (worktree / folder / name).read_text(encoding="utf-8")
    text = re.sub(r'(\]\(|src=")([^/":)]+\.(?:png|jpe?g|gif))', lambda m: f"{m[1]}{base}/{m[2]}", text)
    return re.sub(r"(?m)^Image: ([^ /]+\.(?:png|jpe?g|gif))$", lambda m: f"Image: ![{m[1]}]({base}/{m[1]})", text)


sections = (work / "body-sections.md").read_text(encoding="utf-8")
sections = sections.replace("- [ ] Local gates: `just check`, then", "- [ ] Local gates: `just check` passed on the tree before the two wording fixes; `just release-notes-check` passed on the head; then")
body = (
    sections
    + "\n---\n\n# 📰 Release notes (rendered)\n\n" + rewrite("release-notes.md")
    + "\n---\n\n# 🐦 Announcement thread (rendered)\n\nA draft that the owner posts.\n\n" + rewrite("tweet.md")
    + "\n---\n\n🤖 Generated with [Claude Code](https://claude.com/claude-code)\n"
)
(work / "pr-body.md").write_text(body, encoding="utf-8", newline="\n")
