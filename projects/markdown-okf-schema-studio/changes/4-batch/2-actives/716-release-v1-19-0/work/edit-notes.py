"""Apply the CR-716 verification fixes to the 1.19.0 release notes. Usage: <release-notes.md>."""

import sys
from pathlib import Path

path = Path(sys.argv[1])
text = path.read_bytes().decode("utf-8")
nl = "\r\n" if "\r\n" in text else "\n"
para = nl * 2


def sub(old: str, new: str) -> None:
    global text
    assert text.count(old) == 1, old
    text = text.replace(old, new)


def after(line: str, *more: str, gap: str = nl) -> None:
    sub(line, line + "".join(gap + item for item in more))


sub("one component highlighted and the Comment button beside it", "one component highlighted and the Comment button over it")
sub(
    "Changed: code lines over 3,000 characters now show as plain text.",
    "Changed: code lines over 3,000 characters show as plain text (1,000 in Markdown, Haml, `HAML` heredocs; 20,000 in JSON).",
)
after(
    "Changed: export HTML pages again, so that older exports get the new protection.",
    "Changed: a copied local image now pastes as its alternative text.",
    "Changed: in edit mode, a click on an external link now only edits its block.",
    gap=para,
)
after(
    "Known issue: some context tag layouts still show source; put blank lines around the content.",
    "Known issue: a comment is refused when a `% text` line directly follows its block; add a blank line.",
    gap=para,
)
sub(
    "- **Find and replace**: Replace now shows the next match and keeps the one you moved to.",
    "- Fixed: **Replace** now shows the next match and keeps the one you moved to.",
)
sub(
    "- **Comments**: a comment or reply is no longer lost when the document changes while you write it.",
    "- Fixed: a **comment** or reply is no longer lost when the document changes while you write it.",
)
sub(
    "- **Undo**: one Undo now takes back a whole typing session in a block, beside a text editor.",
    "- Fixed: one **Undo** now takes back a whole typing session in a block, beside a text editor.",
)
after(
    "- Fixed: a palette or slash menu sample now lands after the list, quote or table holding the caret.",
    "- Fixed: inserting a sample no longer takes the label of a block directly under a list, quote, table or footnote.",
)
sub(
    "- Mermaid 13 shows a source over 50,000 characters as an error, with line and column.",
    "- Mermaid 13 shows a source over 50,000 characters as an error." + nl
    + "- Mermaid error messages now give the line and the column.",
)
sub(
    "- After each keystroke on a long document, only the changed part is searched again (19 ms to 11 ms, Node).",
    "- After each keystroke, only the changed part is searched again (page preparation 19 ms to 11 ms, Node)." + nl
    + "- The time from keystroke to preview as a whole does not measurably change.",
)
sub(
    "- Long runs of `[` or `[^` render in 0.2 s, were 5 to 25 s (Node).",
    "- A long line of `[^`, or of `[`, renders in 0.2 s, was 5.0 s or 10.8 s (Node).",
)
sub(
    "- Thousands of labels no longer hold the preview (7.9 s to 7 ms for anchor ids).",
    "- Giving anchor icons their ids for 8,000 labels takes 7 ms, was 7.9 s (step timed alone).",
)
sub(
    "- These figures come from one machine each, in Node, Chromium or a VS Code window, not from this release.",
    "- Each figure comes from one machine, in Node, Chromium or a VS Code window." + nl
    + "- They were measured on each change's code in December 2026, not on 1.19.0." + nl
    + "- Most are medians; runs and load differ, with 3 runs on a loaded machine for comment threads.",
)
path.write_bytes(text.encode("utf-8"))
