"""Round 8: name the three limits in SwRS-MDOKFSTUDIO-REVIEW-226. python r8-edit-req.py <worktree>"""
import sys
from pathlib import Path

path = Path(sys.argv[1]) / "requirements/tiers/swrs/review-annotations/SwRS-MDOKFSTUDIO-REVIEW-226.md"
text = path.read_bytes().decode("utf-8")


def swap(old: str, new: str) -> None:
    global text
    assert text.count(old) == 1, old
    text = text.replace(old, new)


swap("| An end in a later paragraph or heading of a footnote or definition list indented",
     "| An end in a later paragraph, heading or table of a footnote or definition list indented")
swap("a note, an alert, a loose list or a `list-table` cell (`  - <img",
     "a note or an alert with more content after it, a loose list or a `list-table` cell (`  - <img")
swap("or in a footnote definition that holds the tag alone (the rows above) |\n",
     "or in a footnote definition that holds the tag alone (the rows above), nor where it ends a "
     "directive or an alert (the next row) |\n"
     "| An end on an `<img>` tag that makes an HTML block of its own and is the last content of a "
     "directive (such as a note, a warning, a titled admonition, a dropdown, a tab item or a card's "
     "header or body) or of a GitHub alert, with nothing after it that the page shows (blank lines, "
     "`%` comments, link or footnote definitions) | A marker element there would be the container's "
     "last child and add space under the image: a block marker goes after the whole top-level block, "
     "and the highlight takes in what that block holds after the start (known limit) |\n")
swap("| An end on a literal backslash the page shows at the end of a line, and any end in a `list-table`",
     "| An end on a literal backslash the page shows at the end of a line, any end in a paragraph, "
     "heading or list item whose last line ends in one (`words here\`), and any end in a `list-table`")
path.write_bytes(text.encode("utf-8"))

log = Path(sys.argv[1]) / "requirements/tiers/log.md"
lines = log.read_bytes().decode("utf-8")
print(lines[:1500])
