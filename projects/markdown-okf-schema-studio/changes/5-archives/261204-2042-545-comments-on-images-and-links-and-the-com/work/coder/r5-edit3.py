# Repairs the line-break pattern that r5-edit2.py wrote as literal line breaks.
import io
import re

path = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/src/core/comments/inFilePlacement.ts"
text = io.open(path, "r", encoding="utf-8", newline="").read()
eol = "\r\n" if "\r\n" in text.split("split(/")[0] else "\n"
text, count = re.subn(r"split\(/[\r\n|]+/u\)", lambda match: r"split(/\r\n|\r|\n/u)", text)
assert count == 1, count
print("eol", repr(eol), "bare CR left", len(re.findall("\r(?!\n)", text)))
io.open(path, "w", encoding="utf-8", newline="").write(text)
